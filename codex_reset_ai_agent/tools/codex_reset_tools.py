from services.codex_reset_service import CodexResetService

crs = CodexResetService()

def timeline():
    print(f"Calling timeline tool")
    return crs.timeline()

def forecast():
    print(f"calling forecast tool")
    return crs.forecast()

def effortEvidence():
    print(f"Calling effortEvidence tool")
    return crs.effortEvidence()

def statusHistory():
    print(f"Calling statusHistory tool")
    return crs.statusHistory()

def feed():
    print(f"Calling feed tool")
    return crs.feed()

def juice():
    print(f"Calling juice tool")
    return crs.feed()

def usageReference():
    print(f"Calling usageReference tool")
    return crs.usageReference()

def pray():
    print(f"Calling pray tool")
    return crs.pray()

def getTools():
    tools = []
    tools.append(pray)
    tools.append(feed)
    tools.append(timeline)
    tools.append(juice)
    tools.append(forecast)
    tools.append(usageReference)
    tools.append(effortEvidence)
    tools.append(statusHistory)
    return list(set(tools))