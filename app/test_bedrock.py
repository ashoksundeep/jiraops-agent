from app.services.bedrock_client import BedrockClient


def main():

    print("=" * 60)
    print("JIRAOPS - AI INCIDENT INVESTIGATION")
    print("=" * 60)

    incident = """
    Incident ID: KAN-4

    Application: Production application server

    Issue: HTTP 503 Service Unavailable errors.

    Environment: Production

    Business Impact:
    Users are unable to access the application.

    Task:
    Analyze this incident and provide:

    1. Incident classification
    2. Severity assessment
    3. Possible root causes
    4. Investigation steps
    5. Recommended remediation
    6. Information still required

    Important:
    Do not claim that a root cause has been confirmed.
    Clearly distinguish hypotheses from verified facts.
    Return a structured and professional response.
    """

    print("\nSending incident to Amazon Bedrock...\n")

    agent = BedrockClient()

    result = agent.generate_response(incident)

    print("=" * 60)
    print("AI INVESTIGATION REPORT")
    print("=" * 60)

    print(result)


if __name__ == "__main__":
    main()

