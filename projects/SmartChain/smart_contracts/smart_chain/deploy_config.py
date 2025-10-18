# smart_contracts/smart_chain/deploy_config.py
"""
This deployment script configures how your tutoring platform smart contract
is deployed to the Algorand network using AlgoKit.
"""

from algokit_utils import AlgorandClient
from algokit_utils.accounts import get_localnet_default_account
from algokit_utils.deploy import AppDeployParams, DeploymentMode
from smart_contracts.smart_chain.contract import approval, clear


def deploy(client: AlgorandClient):
    """
    Deploys the tutoring platform smart contract.

    - Uses the approval() and clear() programs defined in contract.py
    - Prints the deployed app ID and address
    - Runs automatically when you call: algokit project deploy
    """

    # The creator account (the one deploying the contract)
    creator = get_localnet_default_account(client)

    print("Deploying TutoringPlatform smart contract...")

    # Define how the app should be deployed
    app_spec = AppDeployParams(
        approval_program=approval(),
        clear_program=clear(),
        version=8,
        updatable=True,
        deletable=True,
        deploy_time_params=None,
        mode=DeploymentMode.CREATE,
    )

    # Deploy the app
    app = client.deploy_app(app_spec, sender=creator)

    print(f"✅ TutoringPlatform deployed successfully!")
    print(f"   App ID: {app.app_id}")
    print(f"   App Address: {app.app_address}")

    return app
