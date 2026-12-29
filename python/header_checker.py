import requests

def check_security_headers(url):
    try:
        r = requests.get(url, timeout=5)
        r.raise_for_status()
        result_content_type_options = r.headers.get("X-Content-Type-Options")
        result_frame_options = r.headers.get("X-Frame-Options")
        result_strict_transport_security = r.headers.get("Strict-Transport-Security")
        result_content_security_policy = r.headers.get("Content-Security-Policy")

        # X-Content-Type-Options Header

        if result_content_type_options is None:
            result_content_type_options = "MISSING"
        elif result_content_type_options.strip().upper() == "NOSNIFF":
            result_content_type_options = "OK"
        else:
            result_content_type_options = "WEAK"

        # X-Frame-Options Header

        if result_frame_options is None:
            result_frame_options = "MISSING"
        elif result_frame_options.strip().upper() in ["DENY", "SAMEORIGIN"]:
            result_frame_options = "OK"
        else:
            result_frame_options = "WEAK"

        # Strict-Transport-Security

        if result_strict_transport_security is None:
            result_strict_transport_security = "MISSING"
        elif "max-age" in result_strict_transport_security.lower():
            result_strict_transport_security = "OK"
        else:
            result_strict_transport_security = "WEAK"

        # Content-Security-Policy Header

        if result_content_security_policy is None:
            result_content_security_policy = "MISSING"
        elif "unsafe-inline" in result_content_security_policy.lower() or "*" in result_content_security_policy:
            result_content_security_policy = "WEAK"
        else:
            result_content_security_policy = "OK"

        result = {
        "X-Content-Type-Options": result_content_type_options,
        "X-Frame-Options": result_frame_options,
        "Strict-Transport-Security": result_strict_transport_security,
        "Content-Security-Policy": result_content_security_policy
        }
        return result

    except requests.exceptions.Timeout:
        return {"error": "Timeout"}
    except requests.exceptions.ConnectionError:
        return {"error": "ConnectionError"}
    except requests.exceptions.HTTPError:
        return {"error": "HTTPError"}

print(check_security_headers("https://example.com"))
"""
print(check_security_headers("https://httpbin.org/response-headers?X-Content-Type-Options=nosniff"))
print(check_security_headers("https://httpbin.org/response-headers?X-Content-Type-Options=invalid"))
"""