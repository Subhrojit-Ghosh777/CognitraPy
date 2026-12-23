
import json


class CognitraChecker:

    def __init__(self):
        self.information = {}

    # Add information
    def add(self, topic, fact):
        if not isinstance(topic, str) or not topic.strip():
            raise ValueError("Topic must be a non-empty string.")

        if not isinstance(fact, str) or not fact.strip():
            raise ValueError("Fact must be a non-empty string.")

        topic = topic.strip()
        fact = fact.strip()

        if topic not in self.information:
            self.information[topic] = []

        if fact in self.information[topic]:
            return f"Already recorded: {topic}"

        if self.information[topic]:
            self.information[topic].append(fact)
            return f"Potential conflict detected for: {topic}"

        self.information[topic].append(fact)
        return f"Information saved: {topic}"

    # Show all information
    def show(self):
        return self.information

    # Remove a topic
    def remove(self, topic):
        if topic in self.information:
            del self.information[topic]
            return f"Information removed: {topic}"

        return f"Topic not found: {topic}"

    # Search for a topic
    def search(self, topic):
        if topic in self.information:
            return self.information[topic]

        return f"No information found for: {topic}"

    # Count topics
    def count(self):
        return len(self.information)

    # Clear all information
    def clear(self):
        self.information.clear()
        return "All information cleared."

    # Check whether a topic exists
    def exists(self, topic):
        return topic in self.information

    # Get all topic names
    def topics(self):
        return list(self.information.keys())

    # Count all stored facts
    def total_facts(self):
        return sum(
            len(facts) for facts in self.information.values()
        )

    # Get all facts in one list
    def get_all_facts(self):
        return [
            fact
            for facts in self.information.values()
            for fact in facts
        ]

    # Update an existing fact
    def update_fact(self, topic, old_fact, new_fact):
        if topic not in self.information:
            return f"Topic not found: {topic}"

        if old_fact not in self.information[topic]:
            return f"Fact not found: {old_fact}"

        if not isinstance(new_fact, str) or not new_fact.strip():
            raise ValueError("New fact must be a non-empty string.")

        new_fact = new_fact.strip()

        if new_fact in self.information[topic]:
            return f"Fact already exists: {new_fact}"

        index = self.information[topic].index(old_fact)
        self.information[topic][index] = new_fact

        return f"Fact updated for: {topic}"

    # Get potential conflicts for a topic
    def get_conflicts(self, topic):
        if topic not in self.information:
            return f"Topic not found: {topic}"

        if len(self.information[topic]) < 2:
            return []

        return self.information[topic].copy()

    # Export information as JSON
    def export_json(self, file_path=None):
        data = json.dumps(
            self.information,
            indent=4,
            ensure_ascii=False
        )

        if file_path is not None:
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(data)

        return data

    # Import information from JSON
    def import_json(self, json_data, merge=False):
        try:
            imported_data = json.loads(json_data)
        except (TypeError, json.JSONDecodeError) as error:
            raise ValueError("Invalid JSON data.") from error

        if not isinstance(imported_data, dict):
            raise ValueError("JSON must contain a dictionary of topics.")

        validated_data = {}

        for topic, facts in imported_data.items():
            if not isinstance(topic, str) or not topic.strip():
                raise ValueError("Invalid topic in imported data.")

            if not isinstance(facts, list):
                raise ValueError(
                    f"Facts for '{topic}' must be stored as a list."
                )

            if not all(
                isinstance(fact, str) and fact.strip()
                for fact in facts
            ):
                raise ValueError(
                    f"Invalid fact found under topic '{topic}'."
                )

            validated_data[topic.strip()] = list(
                dict.fromkeys(fact.strip() for fact in facts)
            )

        if merge:
            for topic, facts in validated_data.items():
                if topic not in self.information:
                    self.information[topic] = []

                for fact in facts:
                    if fact not in self.information[topic]:
                        self.information[topic].append(fact)
        else:
            self.information = validated_data

        return "Information imported successfully."
