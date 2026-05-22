from urllib.parse import urlparse
import httpx


async def check_dns(domain_list: list):
    if not domain_list:
        return []

    dns_results = []

    try:
        async with httpx.AsyncClient() as client:
            for domain in domain_list:
                try:
                    domain_cleaned = (
                        urlparse(domain).netloc if "://" in domain else domain
                    )

                    if not domain_cleaned:
                        continue

                    response = await client.get(
                        "https://security.cloudflare-dns.com/dns-query",
                        params={"name": domain_cleaned, "type": "A"},
                        headers={"Accept": "application/dns-json"},
                    )

                    if response.status_code != 200:
                        return {
                            "error": f"DNS API error for {domain_cleaned}: {response.status_code}"
                        }

                    data = response.json()
                    dns_status = data.get("Status")

                    answer_list = data.get("Answer", [])
                    if answer_list:
                        primera_ip = answer_list[0].get("data")
                        if primera_ip == "0.0.0.0":
                            dns_results.append(domain_cleaned)
                            continue  

                    if dns_status == 3:
                        dns_results.append(domain_cleaned)

                except Exception as e:
                    return {"error": f"An unexpected error occurred: {str(e)}"}

    except Exception as e:
        return {
            "error": f"An unexpected error occurred while creating HTTP client: {str(e)}"
        }

    return dns_results