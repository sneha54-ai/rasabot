from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet

class ActionSubmitClaimForm(Action):
    def name(self):
        return "action_submit_claim_form"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain):
        policy_number = tracker.get_slot("policy_number")
        product = tracker.get_slot("product")

        dispatcher.utter_message(
            text=f" Your claim for product '{product}' with policy number '{policy_number}' has been registered."
        )
        return [SlotSet("policy_number", None), SlotSet("product", None)]


class ActionSubmitDownloadPolicyForm(Action):
    def name(self):
        return "action_submit_download_policy_form"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain):
        policy_number = tracker.get_slot("policy_number")

        dispatcher.utter_message(
            text=f" Your policy with number '{policy_number}' is now ready for download."
        )
        return [SlotSet("policy_number", None)]
