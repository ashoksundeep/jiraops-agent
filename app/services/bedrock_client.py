import boto3

from botocore.exceptions import ClientError, NoCredentialsError
from app.config import Settings


class BedrockClient:

    def __init__(self):

        Settings.validate()

        self.client = boto3.client(
            "bedrock-runtime",
            region_name=Settings.AWS_REGION
        )

        self.model_id = Settings.BEDROCK_MODEL_ID

    def generate_response(self, prompt):

        try:

            response = self.client.converse(
                modelId=self.model_id,

                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"text": prompt}
                        ]
                    }
                ],

                inferenceConfig={
                    "maxTokens": 800,
                    "temperature": 0.2
                }
            )

            return response["output"]["message"]["content"][0]["text"]

        except NoCredentialsError:
            raise RuntimeError(
                "AWS credentials not available to Boto3."
            )

        except ClientError as error:
            raise RuntimeError(
                f"Bedrock invocation failed: {error}"
            ) from error
