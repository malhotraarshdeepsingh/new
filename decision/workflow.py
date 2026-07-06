from .requirements import WORKFLOW_REQUIREMENTS


class WorkflowChecker:

    def evaluate(

        self,

        workflow,

        documents,

    ):

        uploaded = {

            document["document_type"]

            for document in documents

        }

        workflow_rules = WORKFLOW_REQUIREMENTS[workflow]

        missing_categories = []

        accepted_documents = []

        for category, options in workflow_rules.items():

            found = False

            selected = None

            for document in options:

                if document in uploaded:

                    found = True

                    selected = document

                    break

            if found:

                accepted_documents.append(

                    selected

                )

            else:

                missing_categories.append(

                    {

                        "category": category,

                        "accepted_documents": options,

                    }

                )

        return {

            "passed": len(missing_categories) == 0,

            "accepted_documents": accepted_documents,

            "missing_categories": missing_categories,

        }