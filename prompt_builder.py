def build_prompt(events, style_instruction):
    intro = f"{style_instruction}\n\nGenerate immersive football commentary for the following match events.\n\n"

    lines = []
    for event in events:
        line = f"{event['time']} - {event['team']} - {event['player']} - {event['action']}"
        lines.append(line)

    body = "\n".join(lines)

    ending = "\n\nMake it flow like real match commentary, exciting and continuous."

    return intro + body + ending
