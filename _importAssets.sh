orchestrate tools import -k openapi -f adk/tools/predictHipJoint.openApi.json

orchestrate knowledge-bases import -f adk/knowledge/patientInfo.yaml
orchestrate knowledge-bases import -f adk/knowledge/lagerstandInfo.yaml

orchestrate agents import -f adk/agents/patient_agent.yaml
orchestrate agents import -f adk/agents/predict_agent.yaml
orchestrate agents import -f adk/agents/lager_agent.yaml

orchestrate agents import -f adk/agents/coordinator_agent.yaml
