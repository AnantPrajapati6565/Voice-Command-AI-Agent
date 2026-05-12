# core/intent_parser.py
import re



# INTENTS = {
#     "hello":          [r"(?:hello|hi|hey)(?: jarvis)?",
#                        r"(?:good morning|good evening|good afternoon)"],

#     "screenshot":     [r"(?:take|capture|save) (?:a )?screenshot(?: (?:named|called) (.+))?",
#                        r"screenshot(?: (.+))?"],


#     "reminder":   [r"remind me (?:in )?(.+)",
#                r"set (?:a )?(?:reminder|alarm)(?: for (.+))?",
#                r"reminder (.+)",
#                r"alarm (?:in )?(.+)"],
    
#     "whatsapp":   [r"(?:send|write) (?:a )?(?:whatsapp )?message to (.+?) saying (.+)",
#                r"message (.+?) saying (.+)",
#                r"whatsapp (.+?) saying (.+)",
#                r"message (.+?) (.+)",
#                r"(?:text|msg) (.+?) (.+)"],

#     "open_file":      [r"open (?:the )?(?:file|folder|document) (.+)",
#                        r"show (?:me )?(?:the )?folder (.+)"],

#     "list_files":     [r"list (?:all )?files(?: in (.+))?",
#                        r"show (?:all )?files(?: in (.+))?",
#                        r"what files are in (.+)"],

#     "delete_file":    [r"delete (?:the )?(?:file|folder) (.+)",
#                        r"remove (?:the )?file (.+)"],

#     "create_file":    [r"create (?:a )?(?:new )?file (?:named |called )?(.+)",
#                        r"make (?:a )?new file (?:called )?(.+)"],

#     "launch_app":     [r"(?:open|launch|start|run) (.+)",
#                        r"can you open (.+) for me"],

#     "kill_process":   [r"(?:kill|stop|close|end) (?:the )?(?:app |process )?(.+)",
#                        r"terminate (.+)"],

#     "system_cpu":     [r"(?:what(?:'s| is) (?:my |the )?cpu|cpu usage|cpu uses|processor usage)"],
#     "system_ram":     [r"(?:what(?:'s| is) (?:my |the )?(?:ram|memory)|memory usage|ram usage)"],
#     "system_disk":    [r"(?:what(?:'s| is) (?:my |the )?(?:disk|disc|storage)|disk space|disc space)"],
#     "system_battery": [r"(?:what(?:'s| is) (?:my |the )?battery|battery level|battery status)"],
#     "system_time":    [r"(?:what time is it|current time|what(?:'s| is) (?:the )?time)"],
#     "system_date":    [r"(?:what(?:'s| is) (?:the )?date|today(?:'s)? date|what day is it)"],

#     "set_volume":     [r"set volume to (\d+)",
#                        r"volume (\d+) percent"],

#     "shutdown":       [r"(?:shutdown|shut down|power off|turn off)(?: (?:the )?(?:system|computer|pc))?"],
#     "restart":        [r"(?:restart|reboot)(?: (?:the )?(?:system|computer|pc))?"],
# }

INTENTS = {

    "screenshot":     [r"(?:take|capture|save) (?:a )?screenshot(?: (?:named|called) (.+))?",
                       r"screenshot(?: (.+))?"],

    "reminder":       [r"remind me (?:in )?(.+)",
                       r"set (?:a )?(?:reminder|alarm)(?: for (.+))?",
                       r"reminder (.+)",
                       r"alarm (?:in )?(.+)"],

    "whatsapp":       [r"(?:send|write) (?:a )?(?:whatsapp )?message to (.+?) saying (.+)",
                       r"message to (.+?) saying (.+)",
                       r"whatsapp (.+?) saying (.+)",
                       r"(?:send|msg|text) (?:to )?(\w+) (.+)",
                       r"message (\w+) (.+)"],

    "open_file":      [r"open (?:the )?(?:file|folder|document) (.+)",
                       r"show (?:me )?(?:the )?folder (.+)"],

    "list_files":     [r"list (?:all )?files(?: in (.+))?",
                       r"show (?:all )?files(?: in (.+))?",
                       r"what files are in (.+)"],

    "delete_file":    [r"delete (?:the )?(?:file|folder) (.+)",
                       r"remove (?:the )?file (.+)"],

    "create_file":    [r"create (?:a )?(?:new )?file (?:named |called )?(.+)",
                       r"make (?:a )?new file (?:called )?(.+)"],

    "launch_app":     [r"(?:open|launch|start|run) (.+)",
                       r"can you open (.+) for me"],

    "kill_process":   [r"(?:kill|stop|close|end) (?:the )?(?:app |process )?(.+)",
                       r"terminate (.+)"],

    "system_cpu":     [r"(?:what(?:'s| is) (?:my |the )?cpu|cpu usage|cpu uses|processor)"],
    "system_ram":     [r"(?:what(?:'s| is) (?:my |the )?(?:ram|memory)|memory usage|ram usage)"],
    "system_disk":    [r"(?:what(?:'s| is) (?:my |the )?(?:disk|disc|storage)|disk space|disc space)"],
    "system_battery": [r"(?:what(?:'s| is) (?:my |the )?battery|battery level|battery status)"],
    "system_time":    [r"(?:what time is it|current time|what(?:'s| is) (?:the )?time)"],
    "system_date":    [r"(?:what(?:'s| is) (?:the )?date|today(?:'s)? date|what day is it)"],

    "set_volume":     [r"set volume to (\d+)",
                       r"volume (\d+) percent"],

    "shutdown":       [r"(?:shutdown|shut down|power off|turn off)(?: (?:the )?(?:system|computer|pc))?"],
    "restart":        [r"(?:restart|reboot)(?: (?:the )?(?:system|computer|pc))?"],

    "hello":          [r"^(?:hello|hi|hey)$",
                       r"^(?:good morning|good evening|good afternoon)$"],
}

def parse_intent(text: str) -> dict:
    if not text:
        return {"intent": "unknown", "groups": ()}

    text = text.lower().strip()

    for intent_name, patterns in INTENTS.items():
        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                return {
                    "intent":  intent_name,
                    "groups":  match.groups()
                }

    return {"intent": "unknown", "groups": ()}




    # Jarvis message mum hello