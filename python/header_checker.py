import requests

def check_security_headers(url):
    """
    This function checks 4 security header - X-Content-Type-Options, X-Frame-Options, Strict-Transport-Security and Content-Security-Policy. Then, it returns whether the headers checked are OK, MISSING, WEAK or if an error happened in checking them.

    The limitation here is that raise_for_status() is called first, so 4xx/5xx responses return {"error": "HTTPError"} and headers on error pages are not inspected.
    """
    try:
        r = requests.get(url, timeout=5)
        r.raise_for_status()
        raw_xcto = r.headers.get("X-Content-Type-Options")
        raw_xfo = r.headers.get("X-Frame-Options")
        raw_hsts = r.headers.get("Strict-Transport-Security")
        raw_csp = r.headers.get("Content-Security-Policy")

        # X-Content-Type-Options Header

        if raw_xcto is None:
            xcto_verdict = "MISSING"
        elif raw_xcto.strip().upper() == "NOSNIFF":
            xcto_verdict = "OK"
        else:
            xcto_verdict = "WEAK"

        # X-Frame-Options Header

        if raw_xfo is None:
            xfo_verdict = "MISSING"
        elif raw_xfo.strip().upper() in ["DENY", "SAMEORIGIN"]:
            xfo_verdict = "OK"
        else:
            xfo_verdict = "WEAK"

        # Strict-Transport-Security

        if raw_hsts is None:
            hsts_verdict = "MISSING"
        else:
            split_result_strict_transport_security = raw_hsts.split(";")
            
            hsts_ok = False
            for part in split_result_strict_transport_security:
                part = part.strip()
                if part.lower().startswith("max-age="):
                    value_text = part.split("=", 1)[1]
                    try:
                        if int(value_text) > 0:
                            hsts_ok = True
                    except ValueError:
                        pass
            hsts_verdict = "OK" if hsts_ok else "WEAK"

        # Content-Security-Policy Header

        if raw_csp is None:
            csp_verdict = "MISSING"
        else:
            split_result_content_security_policy = raw_csp.split(";")

            csp_ok = True
            for part in split_result_content_security_policy:
                for token in part.split():
                    token = token.lower().strip("'\"")
                    if token in ["*", "unsafe-inline", "unsafe-eval"]:
                        csp_ok = False
            csp_verdict = "OK" if csp_ok else "WEAK"


        result = {
        "X-Content-Type-Options": xcto_verdict,
        "X-Frame-Options": xfo_verdict,
        "Strict-Transport-Security": hsts_verdict,
        "Content-Security-Policy": csp_verdict
        }
        return result

    except requests.exceptions.Timeout:
        return {"error": "Timeout"}
    except requests.exceptions.ConnectionError:
        return {"error": "ConnectionError"}
    except requests.exceptions.HTTPError:
        return {"error": "HTTPError"}
    except requests.exceptions.MissingSchema:
        return {"error": "MissingSchema"}


if __name__ == "__main__":
    print(check_security_headers("http://127.0.0.1:8080/good"))
    print(check_security_headers("http://127.0.0.1:8080/weak"))
    print(check_security_headers("http://127.0.0.1:8080/mixed"))
    print(check_security_headers("http://127.0.0.1:8080/missing"))
    print(check_security_headers("example.com"))