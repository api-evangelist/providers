---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 1
  name: AWS Step Functions Agentic Access
  operation_count: 43
  slug: aws-step-functions-agentic-access
  summary_line: 43 operations · 32 acting · 1 human-in-the-loop
api_count: 9
apis:
- baseURL: https://states.{region}.amazonaws.com
  baseurl_source: declared
  description: Create, describe, update, delete, and list state machines
  name: AWS Step Functions State Machines API
  slug: aws-step-functions-state-machines-api
- baseURL: https://states.{region}.amazonaws.com
  baseurl_source: declared
  description: The AWS Step Functions API from AWS Step Functions — 26 operation(s) for aws step functions.
  name: AWS Step Functions AWS Step Functions API
  phrasing_intents:
  - id: post#CreateActivity
    intent: Create a Step Functions activity
    question: How do I register a task that workers poll for?
  - id: post#DeleteActivity
    intent: Delete an activity
    question: How do I remove an activity I no longer need?
  - id: post#DescribeActivity
    intent: Describe an activity
    question: What role and encryption does an activity use?
  - id: post#ListActivities
    intent: List activities
    question: Which activities have I registered?
  - id: post#CreateStateMachine
    intent: Create a state machine
    question: How do I define a state machine from a JSON definition?
  - id: post#DeleteStateMachine
    intent: Delete a state machine
    question: How do I delete a state machine?
  - id: post#DescribeStateMachine
    intent: Describe a state machine
    question: What role and logging does a state machine use?
  - id: post#DescribeStateMachineForExecution
    intent: Describe the state machine of an execution
    question: Which state machine ran a particular execution?
  phrasing_ops: 26
  slug: aws-step-functions-aws-step-functions-api
- baseURL: https://states.{region}.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Step Functions #X Amz Target=AWSStepFunctions.CreateStat… API from AWS Step Functions — 1 operation(s) for aws step functions #x amz target=awsstepfunctions.createstat….'
  name: 'AWS Step Functions AWS Step Functions #X Amz Target=AWSStepFunctions.CreateStat… API'
  phrasing_intents:
  - id: post#CreateStateMachineAlias
    intent: Create an alias for a state machine
    question: How do I point an alias at a version of my state machine?
  phrasing_ops: 1
  slug: aws-step-functions-aws-step-functions-x-amz-target-awsstepfunctions-createstat-api
- baseURL: https://states.{region}.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Step Functions #X Amz Target=AWSStepFunctions.DeleteStat… API from AWS Step Functions — 2 operation(s) for aws step functions #x amz target=awsstepfunctions.deletestat….'
  name: 'AWS Step Functions AWS Step Functions #X Amz Target=AWSStepFunctions.DeleteStat… API'
  phrasing_intents:
  - id: post#DeleteStateMachineAlias
    intent: Delete a state machine alias
    question: How do I stop a state machine alias from starting new executions?
  - id: post#DeleteStateMachineVersion
    intent: Delete a state machine version
    question: How do I remove an old version of a state machine?
  phrasing_ops: 2
  slug: aws-step-functions-aws-step-functions-x-amz-target-awsstepfunctions-deletestat-api
- baseURL: https://states.{region}.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Step Functions #X Amz Target=AWSStepFunctions.DescribeSt… API from AWS Step Functions — 1 operation(s) for aws step functions #x amz target=awsstepfunctions.describest….'
  name: 'AWS Step Functions AWS Step Functions #X Amz Target=AWSStepFunctions.DescribeSt… API'
  phrasing_intents:
  - id: post#DescribeStateMachineAlias
    intent: Describe a state machine alias
    question: What version and alias does a state machine alias point to?
  phrasing_ops: 1
  slug: aws-step-functions-aws-step-functions-x-amz-target-awsstepfunctions-describest-api
- baseURL: https://states.{region}.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Step Functions #X Amz Target=AWSStepFunctions.ListStateM… API from AWS Step Functions — 2 operation(s) for aws step functions #x amz target=awsstepfunctions.liststatem….'
  name: 'AWS Step Functions AWS Step Functions #X Amz Target=AWSStepFunctions.ListStateM… API'
  phrasing_intents:
  - id: post#ListStateMachineVersions
    intent: List versions of a state machine
    question: What versions exist for my Step Functions state machine?
  - id: post#ListStateMachineAliases
    intent: List aliases for a state machine
    question: Which aliases point to my state machine?
  phrasing_ops: 2
  slug: aws-step-functions-aws-step-functions-x-amz-target-awsstepfunctions-liststatem-api
- baseURL: https://states.{region}.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Step Functions #X Amz Target=AWSStepFunctions.PublishSta… API from AWS Step Functions — 1 operation(s) for aws step functions #x amz target=awsstepfunctions.publishsta….'
  name: 'AWS Step Functions AWS Step Functions #X Amz Target=AWSStepFunctions.PublishSta… API'
  phrasing_intents:
  - id: post#PublishStateMachineVersion
    intent: Publish a state machine version
    question: How do I create a version of a Step Functions state machine?
  phrasing_ops: 1
  slug: aws-step-functions-aws-step-functions-x-amz-target-awsstepfunctions-publishsta-api
- baseURL: https://states.{region}.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Step Functions #X Amz Target=AWSStepFunctions.UpdateStat… API from AWS Step Functions — 1 operation(s) for aws step functions #x amz target=awsstepfunctions.updatestat….'
  name: 'AWS Step Functions AWS Step Functions #X Amz Target=AWSStepFunctions.UpdateStat… API'
  phrasing_intents:
  - id: post#UpdateStateMachineAlias
    intent: Update a state machine alias
    question: How do I change the description of a state machine alias?
  phrasing_ops: 1
  slug: aws-step-functions-aws-step-functions-x-amz-target-awsstepfunctions-updatestat-api
- baseURL: https://states.{region}.amazonaws.com
  baseurl_source: declared
  description: The Step Functions Operations API from AWS Step Functions — 3 operation(s) for step functions operations.
  name: AWS Step Functions Step Functions Operations API
  phrasing_intents:
  - id: RedriveExecution
    intent: Redrive a failed execution
    question: How do I restart a Standard workflow execution that failed or timed out?
  - id: TestState
    intent: Test a single state's input and output
    question: Can I test one state's input and output processing without creating a state machine?
  - id: ValidateStateMachineDefinition
    intent: Validate a state machine definition
    question: How do I check a state machine definition for syntax errors before deploying it?
  phrasing_ops: 3
  slug: aws-step-functions-operations-api
artifact_total: 648
collections:
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-createactivity-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateStateMachine API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-createstatemachine-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.DeleteActivity API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-deleteactivity-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.DeleteStateMachine API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-deletestatemachine-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.DescribeActivity API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-describeactivity-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.DescribeExecution API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-describeexecution-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.DescribeMapRun API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-describemaprun-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.DescribeStateMachine API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-describestatemachine-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.DescribeStateMachineForExecution API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-describestatemachineforexecution-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.GetActivityTask API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-getactivitytask-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.GetExecutionHistory API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-getexecutionhistory-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.ListActivities API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-listactivities-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.ListExecutions API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-listexecutions-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.ListMapRuns API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-listmapruns-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.ListStateMachines API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-liststatemachines-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.ListTagsForResource API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-listtagsforresource-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.SendTaskFailure API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-sendtaskfailure-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.SendTaskHeartbeat API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-sendtaskheartbeat-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.SendTaskSuccess API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-sendtasksuccess-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.StartExecution API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-startexecution-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.StartSyncExecution API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-startsyncexecution-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.StopExecution API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-stopexecution-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.TagResource API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-tagresource-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.UntagResource API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-untagresource-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.UpdateMapRun API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-updatemaprun-api
- collection_type: postman
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.UpdateStateMachine API'
  slug: postman-aws-step-functions-x-amz-target-awsstepfunctions-updatestatemachine-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-createactivity-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateStateMachine API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-createstatemachine-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.DeleteActivity API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-deleteactivity-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.DeleteStateMachine API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-deletestatemachine-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.DescribeActivity API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-describeactivity-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.DescribeExecution API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-describeexecution-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.DescribeMapRun API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-describemaprun-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.DescribeStateMachine API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-describestatemachine-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.DescribeStateMachineForExecution API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-describestatemachineforexecution-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.GetActivityTask API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-getactivitytask-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.GetExecutionHistory API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-getexecutionhistory-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.ListActivities API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-listactivities-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.ListExecutions API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-listexecutions-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.ListMapRuns API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-listmapruns-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.ListStateMachines API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-liststatemachines-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.ListTagsForResource API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-listtagsforresource-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.SendTaskFailure API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-sendtaskfailure-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.SendTaskHeartbeat API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-sendtaskheartbeat-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.SendTaskSuccess API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-sendtasksuccess-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.StartExecution API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-startexecution-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.StartSyncExecution API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-startsyncexecution-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.StopExecution API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-stopexecution-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.TagResource API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-tagresource-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.UntagResource API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-untagresource-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.UpdateMapRun API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-updatemaprun-api
- collection_type: open
  name: 'AWS Step Functions #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.CreateActivity #X Amz Target=AWSStepFunctions.UpdateStateMachine API'
  slug: open-aws-step-functions-x-amz-target-awsstepfunctions-updatestatemachine-api
- collection_type: open
  name: AWS Step Functions
  slug: open-aws-step-functions
common:
- group: other
  href: https://artifacts.apis.io/aws-step-functions/overlays/aws-step-functions-aws-step-functions-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aws-step-functions-aws-step-functions-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/aws-step-functions/llms/aws-step-functions-apireference-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aws-step-functions-apireference-llms.txt
- group: auth
  href: https://artifacts.apis.io/aws-step-functions/well-known/aws-step-functions-builder-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aws-step-functions-builder-security.txt
- group: build
  href: https://artifacts.apis.io/aws-step-functions/integrations/aws-step-functions-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aws-step-functions-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/aws-step-functions/rules/aws-step-functions-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/aws-step-functions-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/aws-step-functions/rules/aws-step-functions-rules.yml
  title: ''
  type: Spectral
  url: rules/aws-step-functions-rules.yml
- group: design
  href: https://artifacts.apis.io/aws-step-functions/rules/aws-step-functions-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/aws-step-functions-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/aws-step-functions/json-ld/aws-step-functions-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-step-functions-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-step-functions/vocabulary/aws-step-functions-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aws-step-functions-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aws-step-functions/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aws-step-functions/data-model/aws-step-functions-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aws-step-functions-data-model.yml
- group: build
  href: https://artifacts.apis.io/aws-step-functions/cli/aws-step-functions-cli.yml
  title: ''
  type: CLI
  url: cli/aws-step-functions-cli.yml
- group: operate
  href: https://artifacts.apis.io/aws-step-functions/changelog/aws-step-functions-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aws-step-functions-changelog.yml
- group: design
  href: https://artifacts.apis.io/aws-step-functions/conventions/aws-step-functions-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aws-step-functions-conventions.yml
- group: design
  href: https://artifacts.apis.io/aws-step-functions/conventions/aws-step-functions-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aws-step-functions-conventions.yml
- group: start
  href: https://artifacts.apis.io/aws-step-functions/sandbox/aws-step-functions-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/aws-step-functions-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/aws-step-functions/lifecycle/aws-step-functions-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aws-step-functions-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aws-step-functions/errors/aws-step-functions-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/aws-step-functions-error-codes.yml
- group: design
  href: https://artifacts.apis.io/aws-step-functions/errors/aws-step-functions-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aws-step-functions-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aws-step-functions/conformance/aws-step-functions-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aws-step-functions-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aws-step-functions/llms/aws-step-functions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aws-step-functions-llms.txt
- group: build
  href: https://artifacts.apis.io/aws-step-functions/mcp/aws-step-functions-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/aws-step-functions-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aws-step-functions/mcp/aws-step-functions-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aws-step-functions-mcp.yml
- group: auth
  href: https://artifacts.apis.io/aws-step-functions/well-known/aws-step-functions-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aws-step-functions-security.txt
- group: agent
  href: https://artifacts.apis.io/aws-step-functions/well-known/aws-step-functions-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aws-step-functions-well-known.yml
- group: other
  href: https://artifacts.apis.io/aws-step-functions/hosts/aws-step-functions-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aws-step-functions-hosts.yml
- group: other
  href: https://artifacts.apis.io/aws-step-functions/vendors/aws-step-functions-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aws-step-functions-vendors.yml
- group: build
  href: https://artifacts.apis.io/aws-step-functions/packages/aws-step-functions-packages.yml
  title: ''
  type: SDKs
  url: packages/aws-step-functions-packages.yml
- group: build
  href: https://artifacts.apis.io/aws-step-functions/packages/aws-step-functions-packages.yml
  title: ''
  type: Packages
  url: packages/aws-step-functions-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: start
  title: ''
  type: Sandbox
  url: https://console.aws.amazon.com/console/home/?nc2=h_si&src=header-signin
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/new/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://builder.aws.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://aws.amazon.com/step-functions/getting-started/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/step-functions/latest/apireference/Welcome.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.aws.amazon.com/step-functions/latest/dg/document-history.html
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/step-functions/faqs/
- group: start
  title: ''
  type: Login
  url: https://console.aws.amazon.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: commercial
  href: https://artifacts.apis.io/aws-step-functions/plans/aws-step-functions-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aws-step-functions-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aws-step-functions/rate-limits/aws-step-functions-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aws-step-functions-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aws-step-functions/finops/aws-step-functions-finops.yml
  title: AWS Step Functions Business Capability Map
  type: FinOps
  url: finops/aws-step-functions-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/aws-step-functions/overview
- group: agent
  href: https://artifacts.apis.io/aws-step-functions/agentic-access/aws-step-functions-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aws-step-functions-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aws-step-functions/security/aws-step-functions-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aws-step-functions-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aws-step-functions/security/aws-step-functions-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aws-step-functions-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aws-step-functions/security/aws-step-functions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aws-step-functions-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aws-step-functions/authentication/aws-step-functions-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aws-step-functions-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/step-functions/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/step-functions/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/step-functions/pricing/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/compute/category/application-services/aws-step-functions/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: design
  href: https://artifacts.apis.io/aws-step-functions/rules/aws-step-functions-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/aws-step-functions-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/aws-step-functions/vocabulary/aws-step-functions-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/aws-step-functions-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/aws-step-functions/terms/aws-step-functions-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aws-step-functions-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aws-step-functions/privacy/aws-step-functions-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aws-step-functions-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aws-step-functions/compliance/aws-step-functions-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aws-step-functions-compliance.yml
- group: other
  href: https://artifacts.apis.io/aws-step-functions/eligibility/aws-step-functions-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aws-step-functions-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aws-step-functions/ai-preferences/aws-step-functions-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aws-step-functions-ai-preferences.yml
created: '2026-03-27'
description: AWS Step Functions is a serverless workflow orchestration service from Amazon Web Services that lets developers coordinate AWS Lambda functions, microservices and other AWS services as state machines defined in the Amazon States Language. It offers Standard and Express workflows, a visual Workflow Studio, built-in error handling, retries, parallel and Map states, and callback patterns, and is managed through the Step Functions JSON API at regional states endpoints.
examples:
- key_count: 3
  name: Step Functions Activitydoesnotexist Example
  slug: step-functions-activitydoesnotexist-example
- key_count: 3
  name: Step Functions Activityfailedeventdetails Example
  slug: step-functions-activityfailedeventdetails-example
- key_count: 3
  name: Step Functions Activitylimitexceeded Example
  slug: step-functions-activitylimitexceeded-example
- key_count: 3
  name: Step Functions Activitylist Example
  slug: step-functions-activitylist-example
- key_count: 3
  name: Step Functions Activitylistitem Example
  slug: step-functions-activitylistitem-example
- key_count: 3
  name: Step Functions Activityscheduledeventdetails Example
  slug: step-functions-activityscheduledeventdetails-example
- key_count: 3
  name: Step Functions Activityschedulefailedeventdetails Example
  slug: step-functions-activityschedulefailedeventdetails-example
- key_count: 3
  name: Step Functions Activitystartedeventdetails Example
  slug: step-functions-activitystartedeventdetails-example
- key_count: 3
  name: Step Functions Activitysucceededeventdetails Example
  slug: step-functions-activitysucceededeventdetails-example
- key_count: 3
  name: Step Functions Activitytimedouteventdetails Example
  slug: step-functions-activitytimedouteventdetails-example
- key_count: 3
  name: Step Functions Activityworkerlimitexceeded Example
  slug: step-functions-activityworkerlimitexceeded-example
- key_count: 3
  name: Step Functions Arn Example
  slug: step-functions-arn-example
- key_count: 3
  name: Step Functions Billedduration Example
  slug: step-functions-billedduration-example
- key_count: 3
  name: Step Functions Billedmemoryused Example
  slug: step-functions-billedmemoryused-example
- key_count: 3
  name: Step Functions Billingdetails Example
  slug: step-functions-billingdetails-example
- key_count: 3
  name: Step Functions Cloudwatcheventsexecutiondatadetails Example
  slug: step-functions-cloudwatcheventsexecutiondatadetails-example
- key_count: 3
  name: Step Functions Cloudwatchlogsloggroup Example
  slug: step-functions-cloudwatchlogsloggroup-example
- key_count: 3
  name: Step Functions Connectorparameters Example
  slug: step-functions-connectorparameters-example
- key_count: 3
  name: Step Functions Createactivityinput Example
  slug: step-functions-createactivityinput-example
- key_count: 3
  name: Step Functions Createactivityoutput Example
  slug: step-functions-createactivityoutput-example
- key_count: 3
  name: Step Functions Createstatemachineinput Example
  slug: step-functions-createstatemachineinput-example
- key_count: 3
  name: Step Functions Createstatemachineoutput Example
  slug: step-functions-createstatemachineoutput-example
- key_count: 3
  name: Step Functions Definition Example
  slug: step-functions-definition-example
- key_count: 3
  name: Step Functions Deleteactivityinput Example
  slug: step-functions-deleteactivityinput-example
- key_count: 3
  name: Step Functions Deleteactivityoutput Example
  slug: step-functions-deleteactivityoutput-example
- key_count: 3
  name: Step Functions Deletestatemachineinput Example
  slug: step-functions-deletestatemachineinput-example
- key_count: 3
  name: Step Functions Deletestatemachineoutput Example
  slug: step-functions-deletestatemachineoutput-example
- key_count: 3
  name: Step Functions Describeactivityinput Example
  slug: step-functions-describeactivityinput-example
- key_count: 3
  name: Step Functions Describeactivityoutput Example
  slug: step-functions-describeactivityoutput-example
- key_count: 3
  name: Step Functions Describeexecutioninput Example
  slug: step-functions-describeexecutioninput-example
- key_count: 3
  name: Step Functions Describeexecutionoutput Example
  slug: step-functions-describeexecutionoutput-example
- key_count: 3
  name: Step Functions Describemapruninput Example
  slug: step-functions-describemapruninput-example
- key_count: 3
  name: Step Functions Describemaprunoutput Example
  slug: step-functions-describemaprunoutput-example
- key_count: 3
  name: Step Functions Describestatemachineforexecutioninput Example
  slug: step-functions-describestatemachineforexecutioninput-example
- key_count: 3
  name: Step Functions Describestatemachineforexecutionoutput Example
  slug: step-functions-describestatemachineforexecutionoutput-example
- key_count: 3
  name: Step Functions Describestatemachineinput Example
  slug: step-functions-describestatemachineinput-example
- key_count: 3
  name: Step Functions Describestatemachineoutput Example
  slug: step-functions-describestatemachineoutput-example
- key_count: 3
  name: Step Functions Enabled Example
  slug: step-functions-enabled-example
- key_count: 3
  name: Step Functions Eventid Example
  slug: step-functions-eventid-example
- key_count: 3
  name: Step Functions Executionabortedeventdetails Example
  slug: step-functions-executionabortedeventdetails-example
- key_count: 3
  name: Step Functions Executionalreadyexists Example
  slug: step-functions-executionalreadyexists-example
- key_count: 3
  name: Step Functions Executiondoesnotexist Example
  slug: step-functions-executiondoesnotexist-example
- key_count: 3
  name: Step Functions Executionfailedeventdetails Example
  slug: step-functions-executionfailedeventdetails-example
- key_count: 3
  name: Step Functions Executionlimitexceeded Example
  slug: step-functions-executionlimitexceeded-example
- key_count: 3
  name: Step Functions Executionlist Example
  slug: step-functions-executionlist-example
- key_count: 3
  name: Step Functions Executionlistitem Example
  slug: step-functions-executionlistitem-example
- key_count: 3
  name: Step Functions Executionstartedeventdetails Example
  slug: step-functions-executionstartedeventdetails-example
- key_count: 3
  name: Step Functions Executionstatus Example
  slug: step-functions-executionstatus-example
- key_count: 3
  name: Step Functions Executionsucceededeventdetails Example
  slug: step-functions-executionsucceededeventdetails-example
- key_count: 3
  name: Step Functions Executiontimedouteventdetails Example
  slug: step-functions-executiontimedouteventdetails-example
- key_count: 3
  name: Step Functions Getactivitytaskinput Example
  slug: step-functions-getactivitytaskinput-example
- key_count: 3
  name: Step Functions Getactivitytaskoutput Example
  slug: step-functions-getactivitytaskoutput-example
- key_count: 3
  name: Step Functions Getexecutionhistoryinput Example
  slug: step-functions-getexecutionhistoryinput-example
- key_count: 3
  name: Step Functions Getexecutionhistoryoutput Example
  slug: step-functions-getexecutionhistoryoutput-example
- key_count: 3
  name: Step Functions Historyevent Example
  slug: step-functions-historyevent-example
- key_count: 3
  name: Step Functions Historyeventexecutiondatadetails Example
  slug: step-functions-historyeventexecutiondatadetails-example
- key_count: 3
  name: Step Functions Historyeventlist Example
  slug: step-functions-historyeventlist-example
- key_count: 3
  name: Step Functions Historyeventtype Example
  slug: step-functions-historyeventtype-example
- key_count: 3
  name: Step Functions Identity Example
  slug: step-functions-identity-example
- key_count: 3
  name: Step Functions Includeddetails Example
  slug: step-functions-includeddetails-example
- key_count: 3
  name: Step Functions Includeexecutiondata Example
  slug: step-functions-includeexecutiondata-example
- key_count: 3
  name: Step Functions Includeexecutiondatagetexecutionhistory Example
  slug: step-functions-includeexecutiondatagetexecutionhistory-example
- key_count: 3
  name: Step Functions Invalidarn Example
  slug: step-functions-invalidarn-example
- key_count: 3
  name: Step Functions Invaliddefinition Example
  slug: step-functions-invaliddefinition-example
- key_count: 3
  name: Step Functions Invalidexecutioninput Example
  slug: step-functions-invalidexecutioninput-example
- key_count: 3
  name: Step Functions Invalidloggingconfiguration Example
  slug: step-functions-invalidloggingconfiguration-example
- key_count: 3
  name: Step Functions Invalidname Example
  slug: step-functions-invalidname-example
- key_count: 3
  name: Step Functions Invalidoutput Example
  slug: step-functions-invalidoutput-example
- key_count: 3
  name: Step Functions Invalidtoken Example
  slug: step-functions-invalidtoken-example
- key_count: 3
  name: Step Functions Invalidtracingconfiguration Example
  slug: step-functions-invalidtracingconfiguration-example
- key_count: 3
  name: Step Functions Lambdafunctionfailedeventdetails Example
  slug: step-functions-lambdafunctionfailedeventdetails-example
- key_count: 3
  name: Step Functions Lambdafunctionscheduledeventdetails Example
  slug: step-functions-lambdafunctionscheduledeventdetails-example
- key_count: 3
  name: Step Functions Lambdafunctionschedulefailedeventdetails Example
  slug: step-functions-lambdafunctionschedulefailedeventdetails-example
- key_count: 3
  name: Step Functions Lambdafunctionstartfailedeventdetails Example
  slug: step-functions-lambdafunctionstartfailedeventdetails-example
- key_count: 3
  name: Step Functions Lambdafunctionsucceededeventdetails Example
  slug: step-functions-lambdafunctionsucceededeventdetails-example
- key_count: 3
  name: Step Functions Lambdafunctiontimedouteventdetails Example
  slug: step-functions-lambdafunctiontimedouteventdetails-example
- key_count: 3
  name: Step Functions Listactivitiesinput Example
  slug: step-functions-listactivitiesinput-example
- key_count: 3
  name: Step Functions Listactivitiesoutput Example
  slug: step-functions-listactivitiesoutput-example
- key_count: 3
  name: Step Functions Listexecutionsinput Example
  slug: step-functions-listexecutionsinput-example
- key_count: 3
  name: Step Functions Listexecutionsoutput Example
  slug: step-functions-listexecutionsoutput-example
- key_count: 3
  name: Step Functions Listexecutionspagetoken Example
  slug: step-functions-listexecutionspagetoken-example
- key_count: 3
  name: Step Functions Listmaprunsinput Example
  slug: step-functions-listmaprunsinput-example
- key_count: 3
  name: Step Functions Listmaprunsoutput Example
  slug: step-functions-listmaprunsoutput-example
- key_count: 3
  name: Step Functions Liststatemachinesinput Example
  slug: step-functions-liststatemachinesinput-example
- key_count: 3
  name: Step Functions Liststatemachinesoutput Example
  slug: step-functions-liststatemachinesoutput-example
- key_count: 3
  name: Step Functions Listtagsforresourceinput Example
  slug: step-functions-listtagsforresourceinput-example
- key_count: 3
  name: Step Functions Listtagsforresourceoutput Example
  slug: step-functions-listtagsforresourceoutput-example
- key_count: 3
  name: Step Functions Logdestination Example
  slug: step-functions-logdestination-example
- key_count: 3
  name: Step Functions Logdestinationlist Example
  slug: step-functions-logdestinationlist-example
- key_count: 3
  name: Step Functions Loggingconfiguration Example
  slug: step-functions-loggingconfiguration-example
- key_count: 3
  name: Step Functions Loglevel Example
  slug: step-functions-loglevel-example
- key_count: 3
  name: Step Functions Longarn Example
  slug: step-functions-longarn-example
- key_count: 3
  name: Step Functions Mapiterationeventdetails Example
  slug: step-functions-mapiterationeventdetails-example
- key_count: 3
  name: Step Functions Maprunexecutioncounts Example
  slug: step-functions-maprunexecutioncounts-example
- key_count: 3
  name: Step Functions Maprunfailedeventdetails Example
  slug: step-functions-maprunfailedeventdetails-example
- key_count: 3
  name: Step Functions Maprunitemcounts Example
  slug: step-functions-maprunitemcounts-example
- key_count: 3
  name: Step Functions Maprunlabel Example
  slug: step-functions-maprunlabel-example
- key_count: 3
  name: Step Functions Maprunlist Example
  slug: step-functions-maprunlist-example
- key_count: 3
  name: Step Functions Maprunlistitem Example
  slug: step-functions-maprunlistitem-example
- key_count: 3
  name: Step Functions Maprunstartedeventdetails Example
  slug: step-functions-maprunstartedeventdetails-example
- key_count: 3
  name: Step Functions Maprunstatus Example
  slug: step-functions-maprunstatus-example
- key_count: 3
  name: Step Functions Mapstatestartedeventdetails Example
  slug: step-functions-mapstatestartedeventdetails-example
- key_count: 3
  name: Step Functions Maxconcurrency Example
  slug: step-functions-maxconcurrency-example
- key_count: 3
  name: Step Functions Missingrequiredparameter Example
  slug: step-functions-missingrequiredparameter-example
- key_count: 3
  name: Step Functions Name Example
  slug: step-functions-name-example
- key_count: 3
  name: Step Functions Pagesize Example
  slug: step-functions-pagesize-example
- key_count: 3
  name: Step Functions Pagetoken Example
  slug: step-functions-pagetoken-example
- key_count: 3
  name: Step Functions Resourcenotfound Example
  slug: step-functions-resourcenotfound-example
- key_count: 3
  name: Step Functions Reverseorder Example
  slug: step-functions-reverseorder-example
- key_count: 3
  name: Step Functions Sendtaskfailureinput Example
  slug: step-functions-sendtaskfailureinput-example
- key_count: 3
  name: Step Functions Sendtaskfailureoutput Example
  slug: step-functions-sendtaskfailureoutput-example
- key_count: 3
  name: Step Functions Sendtaskheartbeatinput Example
  slug: step-functions-sendtaskheartbeatinput-example
- key_count: 3
  name: Step Functions Sendtaskheartbeatoutput Example
  slug: step-functions-sendtaskheartbeatoutput-example
- key_count: 3
  name: Step Functions Sendtasksuccessinput Example
  slug: step-functions-sendtasksuccessinput-example
- key_count: 3
  name: Step Functions Sendtasksuccessoutput Example
  slug: step-functions-sendtasksuccessoutput-example
- key_count: 3
  name: Step Functions Sensitivecause Example
  slug: step-functions-sensitivecause-example
- key_count: 3
  name: Step Functions Sensitivedata Example
  slug: step-functions-sensitivedata-example
- key_count: 3
  name: Step Functions Sensitivedatajobinput Example
  slug: step-functions-sensitivedatajobinput-example
- key_count: 3
  name: Step Functions Sensitiveerror Example
  slug: step-functions-sensitiveerror-example
- key_count: 3
  name: Step Functions Startexecutioninput Example
  slug: step-functions-startexecutioninput-example
- key_count: 3
  name: Step Functions Startexecutionoutput Example
  slug: step-functions-startexecutionoutput-example
- key_count: 3
  name: Step Functions Startsyncexecutioninput Example
  slug: step-functions-startsyncexecutioninput-example
- key_count: 3
  name: Step Functions Startsyncexecutionoutput Example
  slug: step-functions-startsyncexecutionoutput-example
- key_count: 3
  name: Step Functions Stateenteredeventdetails Example
  slug: step-functions-stateenteredeventdetails-example
- key_count: 3
  name: Step Functions Stateexitedeventdetails Example
  slug: step-functions-stateexitedeventdetails-example
- key_count: 3
  name: Step Functions Statemachinealreadyexists Example
  slug: step-functions-statemachinealreadyexists-example
- key_count: 3
  name: Step Functions Statemachinedeleting Example
  slug: step-functions-statemachinedeleting-example
- key_count: 3
  name: Step Functions Statemachinedoesnotexist Example
  slug: step-functions-statemachinedoesnotexist-example
- key_count: 3
  name: Step Functions Statemachinelimitexceeded Example
  slug: step-functions-statemachinelimitexceeded-example
- key_count: 3
  name: Step Functions Statemachinelist Example
  slug: step-functions-statemachinelist-example
- key_count: 3
  name: Step Functions Statemachinelistitem Example
  slug: step-functions-statemachinelistitem-example
- key_count: 3
  name: Step Functions Statemachinestatus Example
  slug: step-functions-statemachinestatus-example
- key_count: 3
  name: Step Functions Statemachinetype Example
  slug: step-functions-statemachinetype-example
- key_count: 3
  name: Step Functions Statemachinetypenotsupported Example
  slug: step-functions-statemachinetypenotsupported-example
- key_count: 3
  name: Step Functions Stopexecutioninput Example
  slug: step-functions-stopexecutioninput-example
- key_count: 3
  name: Step Functions Stopexecutionoutput Example
  slug: step-functions-stopexecutionoutput-example
- key_count: 3
  name: Step Functions Syncexecutionstatus Example
  slug: step-functions-syncexecutionstatus-example
- key_count: 3
  name: Step Functions Tag Example
  slug: step-functions-tag-example
- key_count: 3
  name: Step Functions Tagkey Example
  slug: step-functions-tagkey-example
- key_count: 3
  name: Step Functions Tagkeylist Example
  slug: step-functions-tagkeylist-example
- key_count: 3
  name: Step Functions Taglist Example
  slug: step-functions-taglist-example
- key_count: 3
  name: Step Functions Tagresourceinput Example
  slug: step-functions-tagresourceinput-example
- key_count: 3
  name: Step Functions Tagresourceoutput Example
  slug: step-functions-tagresourceoutput-example
- key_count: 3
  name: Step Functions Tagvalue Example
  slug: step-functions-tagvalue-example
- key_count: 3
  name: Step Functions Taskcredentials Example
  slug: step-functions-taskcredentials-example
- key_count: 3
  name: Step Functions Taskdoesnotexist Example
  slug: step-functions-taskdoesnotexist-example
- key_count: 3
  name: Step Functions Taskfailedeventdetails Example
  slug: step-functions-taskfailedeventdetails-example
- key_count: 3
  name: Step Functions Taskscheduledeventdetails Example
  slug: step-functions-taskscheduledeventdetails-example
- key_count: 3
  name: Step Functions Taskstartedeventdetails Example
  slug: step-functions-taskstartedeventdetails-example
- key_count: 3
  name: Step Functions Taskstartfailedeventdetails Example
  slug: step-functions-taskstartfailedeventdetails-example
- key_count: 3
  name: Step Functions Tasksubmitfailedeventdetails Example
  slug: step-functions-tasksubmitfailedeventdetails-example
- key_count: 3
  name: Step Functions Tasksubmittedeventdetails Example
  slug: step-functions-tasksubmittedeventdetails-example
- key_count: 3
  name: Step Functions Tasksucceededeventdetails Example
  slug: step-functions-tasksucceededeventdetails-example
- key_count: 3
  name: Step Functions Tasktimedout Example
  slug: step-functions-tasktimedout-example
- key_count: 3
  name: Step Functions Tasktimedouteventdetails Example
  slug: step-functions-tasktimedouteventdetails-example
- key_count: 3
  name: Step Functions Tasktoken Example
  slug: step-functions-tasktoken-example
- key_count: 3
  name: Step Functions Timeoutinseconds Example
  slug: step-functions-timeoutinseconds-example
- key_count: 3
  name: Step Functions Timestamp Example
  slug: step-functions-timestamp-example
- key_count: 3
  name: Step Functions Toleratedfailurecount Example
  slug: step-functions-toleratedfailurecount-example
- key_count: 3
  name: Step Functions Toleratedfailurepercentage Example
  slug: step-functions-toleratedfailurepercentage-example
- key_count: 3
  name: Step Functions Toomanytags Example
  slug: step-functions-toomanytags-example
- key_count: 3
  name: Step Functions Traceheader Example
  slug: step-functions-traceheader-example
- key_count: 3
  name: Step Functions Tracingconfiguration Example
  slug: step-functions-tracingconfiguration-example
- key_count: 3
  name: Step Functions Truncated Example
  slug: step-functions-truncated-example
- key_count: 3
  name: Step Functions Unsignedinteger Example
  slug: step-functions-unsignedinteger-example
- key_count: 3
  name: Step Functions Unsignedlong Example
  slug: step-functions-unsignedlong-example
- key_count: 3
  name: Step Functions Untagresourceinput Example
  slug: step-functions-untagresourceinput-example
- key_count: 3
  name: Step Functions Untagresourceoutput Example
  slug: step-functions-untagresourceoutput-example
- key_count: 3
  name: Step Functions Updatemapruninput Example
  slug: step-functions-updatemapruninput-example
- key_count: 3
  name: Step Functions Updatemaprunoutput Example
  slug: step-functions-updatemaprunoutput-example
- key_count: 3
  name: Step Functions Updatestatemachineinput Example
  slug: step-functions-updatestatemachineinput-example
- key_count: 3
  name: Step Functions Updatestatemachineoutput Example
  slug: step-functions-updatestatemachineoutput-example
- key_count: 3
  name: Step Functions Validationexception Example
  slug: step-functions-validationexception-example
features:
- description: Design and visualize workflows using the Workflow Studio drag-and-drop interface.
  name: Visual Workflow Design
- description: Define workflows in a JSON-based structured language with built-in error handling and retry logic.
  name: Amazon States Language
- description: Natively integrate with over 220 AWS services without writing custom code.
  name: AWS Service Integrations
- description: Long-running, durable workflows with exactly-once task execution semantics.
  name: Standard Workflows
- description: High-volume, short-duration workflows optimized for cost with at-least-once execution.
  name: Express Workflows
- description: Built-in retry logic and catch blocks for graceful error handling and fallback paths.
  name: Error Handling
- description: Run parallel branches simultaneously within the same state machine execution.
  name: Parallel Execution
- description: Process arrays of items in parallel using the Map state for dynamic fan-out.
  name: Map State
- description: Pause workflows waiting for external events using task tokens.
  name: Wait for Callback
- description: Built-in tracing via AWS X-Ray for end-to-end visibility into workflow executions.
  name: X-Ray Integration
finops:
- has_sources: true
  method: derived
  name: AWS Step Functions Finops
  primary_unit: gb-hour
  service_category: ''
  slug: aws-step-functions-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aws-step-functions.png
integrations:
- description: Invoke Lambda functions as Task states in workflows.
  name: AWS Lambda
- description: Send and receive messages from SQS queues as part of workflows.
  name: Amazon SQS
- description: Read and write DynamoDB records directly from workflow states.
  name: Amazon DynamoDB
- description: Run ECS tasks and Fargate containers as workflow steps.
  name: Amazon ECS
- description: Orchestrate ML training, processing, and deployment workflows.
  name: Amazon SageMaker
- description: Trigger and monitor Glue ETL jobs from Step Functions workflows.
  name: AWS Glue
json_schemas:
- name: CreateStateMachineAliasInput
  property_count: 3
  slug: aws-step-functions-create-state-machine-alias-input
- name: CreateStateMachineAliasOutput
  property_count: 2
  slug: aws-step-functions-create-state-machine-alias-output
- name: CreateStateMachineInput
  property_count: 10
  slug: aws-step-functions-create-state-machine-input
- name: DeleteStateMachineAliasInput
  property_count: 1
  slug: aws-step-functions-delete-state-machine-alias-input
- name: DeleteStateMachineAliasOutput
  property_count: 0
  slug: aws-step-functions-delete-state-machine-alias-output
- name: DeleteStateMachineVersionInput
  property_count: 1
  slug: aws-step-functions-delete-state-machine-version-input
- name: DeleteStateMachineVersionOutput
  property_count: 0
  slug: aws-step-functions-delete-state-machine-version-output
- name: DescribeExecutionOutput
  property_count: 20
  slug: aws-step-functions-describe-execution-output
- name: DescribeStateMachineAliasInput
  property_count: 1
  slug: aws-step-functions-describe-state-machine-alias-input
- name: DescribeStateMachineAliasOutput
  property_count: 6
  slug: aws-step-functions-describe-state-machine-alias-output
- name: DescribeStateMachineForExecutionOutput
  property_count: 12
  slug: aws-step-functions-describe-state-machine-for-execution-output
- name: DescribeStateMachineInput
  property_count: 2
  slug: aws-step-functions-describe-state-machine-input
- name: DescribeStateMachineOutput
  property_count: 14
  slug: aws-step-functions-describe-state-machine-output
- name: ListExecutionsInput
  property_count: 6
  slug: aws-step-functions-list-executions-input
- name: ListStateMachineAliasesInput
  property_count: 3
  slug: aws-step-functions-list-state-machine-aliases-input
- name: ListStateMachineAliasesOutput
  property_count: 2
  slug: aws-step-functions-list-state-machine-aliases-output
- name: ListStateMachineVersionsInput
  property_count: 3
  slug: aws-step-functions-list-state-machine-versions-input
- name: ListStateMachineVersionsOutput
  property_count: 2
  slug: aws-step-functions-list-state-machine-versions-output
- name: ListStateMachinesInput
  property_count: 2
  slug: aws-step-functions-list-state-machines-input
- name: PublishStateMachineVersionInput
  property_count: 3
  slug: aws-step-functions-publish-state-machine-version-input
- name: PublishStateMachineVersionOutput
  property_count: 2
  slug: aws-step-functions-publish-state-machine-version-output
- name: RedriveExecutionInput
  property_count: 2
  slug: aws-step-functions-redrive-execution-input
- name: StartExecutionInput
  property_count: 4
  slug: aws-step-functions-start-execution-input
- name: StartSyncExecutionOutput
  property_count: 14
  slug: aws-step-functions-start-sync-execution-output
- name: TestStateInput
  property_count: 10
  slug: aws-step-functions-test-state-input
- name: TestStateOutput
  property_count: 6
  slug: aws-step-functions-test-state-output
- name: UpdateStateMachineAliasInput
  property_count: 3
  slug: aws-step-functions-update-state-machine-alias-input
- name: UpdateStateMachineAliasOutput
  property_count: 1
  slug: aws-step-functions-update-state-machine-alias-output
- name: UpdateStateMachineInput
  property_count: 8
  slug: aws-step-functions-update-state-machine-input
- name: ValidateStateMachineDefinitionInput
  property_count: 4
  slug: aws-step-functions-validate-state-machine-definition-input
- name: ValidateStateMachineDefinitionOutput
  property_count: 3
  slug: aws-step-functions-validate-state-machine-definition-output
- name: ActivityDoesNotExist
  property_count: 0
  slug: step-functions-activitydoesnotexist
- name: ActivityFailedEventDetails
  property_count: 2
  slug: step-functions-activityfailedeventdetails
- name: ActivityLimitExceeded
  property_count: 0
  slug: step-functions-activitylimitexceeded
- name: ActivityList
  property_count: 0
  slug: step-functions-activitylist
- name: ActivityListItem
  property_count: 3
  slug: step-functions-activitylistitem
- name: ActivityScheduledEventDetails
  property_count: 5
  slug: step-functions-activityscheduledeventdetails
- name: ActivityScheduleFailedEventDetails
  property_count: 2
  slug: step-functions-activityschedulefailedeventdetails
- name: ActivityStartedEventDetails
  property_count: 1
  slug: step-functions-activitystartedeventdetails
- name: ActivitySucceededEventDetails
  property_count: 2
  slug: step-functions-activitysucceededeventdetails
- name: ActivityTimedOutEventDetails
  property_count: 2
  slug: step-functions-activitytimedouteventdetails
- name: ActivityWorkerLimitExceeded
  property_count: 0
  slug: step-functions-activityworkerlimitexceeded
- name: Arn
  property_count: 0
  slug: step-functions-arn
- name: BilledDuration
  property_count: 0
  slug: step-functions-billedduration
- name: BilledMemoryUsed
  property_count: 0
  slug: step-functions-billedmemoryused
- name: BillingDetails
  property_count: 2
  slug: step-functions-billingdetails
- name: CloudWatchEventsExecutionDataDetails
  property_count: 1
  slug: step-functions-cloudwatcheventsexecutiondatadetails
- name: CloudWatchLogsLogGroup
  property_count: 1
  slug: step-functions-cloudwatchlogsloggroup
- name: ConnectorParameters
  property_count: 0
  slug: step-functions-connectorparameters
- name: CreateActivityInput
  property_count: 2
  slug: step-functions-createactivityinput
- name: CreateActivityOutput
  property_count: 2
  slug: step-functions-createactivityoutput
- name: CreateStateMachineInput
  property_count: 7
  slug: step-functions-createstatemachineinput
- name: CreateStateMachineOutput
  property_count: 2
  slug: step-functions-createstatemachineoutput
- name: Definition
  property_count: 0
  slug: step-functions-definition
- name: DeleteActivityInput
  property_count: 1
  slug: step-functions-deleteactivityinput
- name: DeleteActivityOutput
  property_count: 0
  slug: step-functions-deleteactivityoutput
- name: DeleteStateMachineInput
  property_count: 1
  slug: step-functions-deletestatemachineinput
- name: DeleteStateMachineOutput
  property_count: 0
  slug: step-functions-deletestatemachineoutput
- name: DescribeActivityInput
  property_count: 1
  slug: step-functions-describeactivityinput
- name: DescribeActivityOutput
  property_count: 3
  slug: step-functions-describeactivityoutput
- name: DescribeExecutionInput
  property_count: 1
  slug: step-functions-describeexecutioninput
- name: DescribeExecutionOutput
  property_count: 14
  slug: step-functions-describeexecutionoutput
- name: DescribeMapRunInput
  property_count: 1
  slug: step-functions-describemapruninput
- name: DescribeMapRunOutput
  property_count: 10
  slug: step-functions-describemaprunoutput
- name: DescribeStateMachineForExecutionInput
  property_count: 1
  slug: step-functions-describestatemachineforexecutioninput
- name: DescribeStateMachineForExecutionOutput
  property_count: 9
  slug: step-functions-describestatemachineforexecutionoutput
- name: DescribeStateMachineInput
  property_count: 1
  slug: step-functions-describestatemachineinput
- name: DescribeStateMachineOutput
  property_count: 10
  slug: step-functions-describestatemachineoutput
- name: Enabled
  property_count: 0
  slug: step-functions-enabled
- name: EventId
  property_count: 0
  slug: step-functions-eventid
- name: ExecutionAbortedEventDetails
  property_count: 2
  slug: step-functions-executionabortedeventdetails
- name: ExecutionAlreadyExists
  property_count: 0
  slug: step-functions-executionalreadyexists
- name: ExecutionDoesNotExist
  property_count: 0
  slug: step-functions-executiondoesnotexist
- name: ExecutionFailedEventDetails
  property_count: 2
  slug: step-functions-executionfailedeventdetails
- name: ExecutionLimitExceeded
  property_count: 0
  slug: step-functions-executionlimitexceeded
- name: ExecutionList
  property_count: 0
  slug: step-functions-executionlist
- name: ExecutionListItem
  property_count: 8
  slug: step-functions-executionlistitem
- name: ExecutionStartedEventDetails
  property_count: 3
  slug: step-functions-executionstartedeventdetails
- name: ExecutionStatus
  property_count: 0
  slug: step-functions-executionstatus
- name: ExecutionSucceededEventDetails
  property_count: 2
  slug: step-functions-executionsucceededeventdetails
- name: ExecutionTimedOutEventDetails
  property_count: 2
  slug: step-functions-executiontimedouteventdetails
- name: GetActivityTaskInput
  property_count: 2
  slug: step-functions-getactivitytaskinput
- name: GetActivityTaskOutput
  property_count: 2
  slug: step-functions-getactivitytaskoutput
- name: GetExecutionHistoryInput
  property_count: 5
  slug: step-functions-getexecutionhistoryinput
- name: GetExecutionHistoryOutput
  property_count: 2
  slug: step-functions-getexecutionhistoryoutput
- name: HistoryEvent
  property_count: 20
  slug: step-functions-historyevent
- name: HistoryEventExecutionDataDetails
  property_count: 1
  slug: step-functions-historyeventexecutiondatadetails
- name: HistoryEventList
  property_count: 0
  slug: step-functions-historyeventlist
- name: HistoryEventType
  property_count: 0
  slug: step-functions-historyeventtype
- name: Identity
  property_count: 0
  slug: step-functions-identity
- name: includedDetails
  property_count: 0
  slug: step-functions-includeddetails
- name: IncludeExecutionData
  property_count: 0
  slug: step-functions-includeexecutiondata
- name: IncludeExecutionDataGetExecutionHistory
  property_count: 0
  slug: step-functions-includeexecutiondatagetexecutionhistory
- name: InvalidArn
  property_count: 0
  slug: step-functions-invalidarn
- name: InvalidDefinition
  property_count: 0
  slug: step-functions-invaliddefinition
- name: InvalidExecutionInput
  property_count: 0
  slug: step-functions-invalidexecutioninput
- name: InvalidLoggingConfiguration
  property_count: 0
  slug: step-functions-invalidloggingconfiguration
- name: InvalidName
  property_count: 0
  slug: step-functions-invalidname
- name: InvalidOutput
  property_count: 0
  slug: step-functions-invalidoutput
- name: InvalidToken
  property_count: 0
  slug: step-functions-invalidtoken
- name: InvalidTracingConfiguration
  property_count: 0
  slug: step-functions-invalidtracingconfiguration
- name: LambdaFunctionFailedEventDetails
  property_count: 2
  slug: step-functions-lambdafunctionfailedeventdetails
- name: LambdaFunctionScheduledEventDetails
  property_count: 5
  slug: step-functions-lambdafunctionscheduledeventdetails
- name: LambdaFunctionScheduleFailedEventDetails
  property_count: 2
  slug: step-functions-lambdafunctionschedulefailedeventdetails
- name: LambdaFunctionStartFailedEventDetails
  property_count: 2
  slug: step-functions-lambdafunctionstartfailedeventdetails
- name: LambdaFunctionSucceededEventDetails
  property_count: 2
  slug: step-functions-lambdafunctionsucceededeventdetails
- name: LambdaFunctionTimedOutEventDetails
  property_count: 2
  slug: step-functions-lambdafunctiontimedouteventdetails
- name: ListActivitiesInput
  property_count: 2
  slug: step-functions-listactivitiesinput
- name: ListActivitiesOutput
  property_count: 2
  slug: step-functions-listactivitiesoutput
- name: ListExecutionsInput
  property_count: 5
  slug: step-functions-listexecutionsinput
- name: ListExecutionsOutput
  property_count: 2
  slug: step-functions-listexecutionsoutput
- name: ListExecutionsPageToken
  property_count: 0
  slug: step-functions-listexecutionspagetoken
- name: ListMapRunsInput
  property_count: 3
  slug: step-functions-listmaprunsinput
- name: ListMapRunsOutput
  property_count: 2
  slug: step-functions-listmaprunsoutput
- name: ListStateMachinesInput
  property_count: 2
  slug: step-functions-liststatemachinesinput
- name: ListStateMachinesOutput
  property_count: 2
  slug: step-functions-liststatemachinesoutput
- name: ListTagsForResourceInput
  property_count: 1
  slug: step-functions-listtagsforresourceinput
- name: ListTagsForResourceOutput
  property_count: 1
  slug: step-functions-listtagsforresourceoutput
- name: LogDestination
  property_count: 1
  slug: step-functions-logdestination
- name: LogDestinationList
  property_count: 0
  slug: step-functions-logdestinationlist
- name: LoggingConfiguration
  property_count: 3
  slug: step-functions-loggingconfiguration
- name: LogLevel
  property_count: 0
  slug: step-functions-loglevel
- name: LongArn
  property_count: 0
  slug: step-functions-longarn
- name: MapIterationEventDetails
  property_count: 2
  slug: step-functions-mapiterationeventdetails
- name: MapRunExecutionCounts
  property_count: 8
  slug: step-functions-maprunexecutioncounts
- name: MapRunFailedEventDetails
  property_count: 2
  slug: step-functions-maprunfailedeventdetails
- name: MapRunItemCounts
  property_count: 8
  slug: step-functions-maprunitemcounts
- name: MapRunLabel
  property_count: 0
  slug: step-functions-maprunlabel
- name: MapRunList
  property_count: 0
  slug: step-functions-maprunlist
- name: MapRunListItem
  property_count: 5
  slug: step-functions-maprunlistitem
- name: MapRunStartedEventDetails
  property_count: 1
  slug: step-functions-maprunstartedeventdetails
- name: MapRunStatus
  property_count: 0
  slug: step-functions-maprunstatus
- name: MapStateStartedEventDetails
  property_count: 1
  slug: step-functions-mapstatestartedeventdetails
- name: MaxConcurrency
  property_count: 0
  slug: step-functions-maxconcurrency
- name: MissingRequiredParameter
  property_count: 0
  slug: step-functions-missingrequiredparameter
- name: Name
  property_count: 0
  slug: step-functions-name
- name: PageSize
  property_count: 0
  slug: step-functions-pagesize
- name: PageToken
  property_count: 0
  slug: step-functions-pagetoken
- name: ResourceNotFound
  property_count: 0
  slug: step-functions-resourcenotfound
- name: ReverseOrder
  property_count: 0
  slug: step-functions-reverseorder
- name: SendTaskFailureInput
  property_count: 3
  slug: step-functions-sendtaskfailureinput
- name: SendTaskFailureOutput
  property_count: 0
  slug: step-functions-sendtaskfailureoutput
- name: SendTaskHeartbeatInput
  property_count: 1
  slug: step-functions-sendtaskheartbeatinput
- name: SendTaskHeartbeatOutput
  property_count: 0
  slug: step-functions-sendtaskheartbeatoutput
- name: SendTaskSuccessInput
  property_count: 2
  slug: step-functions-sendtasksuccessinput
- name: SendTaskSuccessOutput
  property_count: 0
  slug: step-functions-sendtasksuccessoutput
- name: SensitiveCause
  property_count: 0
  slug: step-functions-sensitivecause
- name: SensitiveData
  property_count: 0
  slug: step-functions-sensitivedata
- name: SensitiveDataJobInput
  property_count: 0
  slug: step-functions-sensitivedatajobinput
- name: SensitiveError
  property_count: 0
  slug: step-functions-sensitiveerror
- name: StartExecutionInput
  property_count: 4
  slug: step-functions-startexecutioninput
- name: StartExecutionOutput
  property_count: 2
  slug: step-functions-startexecutionoutput
- name: StartSyncExecutionInput
  property_count: 4
  slug: step-functions-startsyncexecutioninput
- name: StartSyncExecutionOutput
  property_count: 14
  slug: step-functions-startsyncexecutionoutput
- name: StateEnteredEventDetails
  property_count: 3
  slug: step-functions-stateenteredeventdetails
- name: StateExitedEventDetails
  property_count: 3
  slug: step-functions-stateexitedeventdetails
- name: StateMachineAlreadyExists
  property_count: 0
  slug: step-functions-statemachinealreadyexists
- name: StateMachineDeleting
  property_count: 0
  slug: step-functions-statemachinedeleting
- name: StateMachineDoesNotExist
  property_count: 0
  slug: step-functions-statemachinedoesnotexist
- name: StateMachineLimitExceeded
  property_count: 0
  slug: step-functions-statemachinelimitexceeded
- name: StateMachineList
  property_count: 0
  slug: step-functions-statemachinelist
- name: StateMachineListItem
  property_count: 4
  slug: step-functions-statemachinelistitem
- name: StateMachineStatus
  property_count: 0
  slug: step-functions-statemachinestatus
- name: StateMachineType
  property_count: 0
  slug: step-functions-statemachinetype
- name: StateMachineTypeNotSupported
  property_count: 0
  slug: step-functions-statemachinetypenotsupported
- name: StopExecutionInput
  property_count: 3
  slug: step-functions-stopexecutioninput
- name: StopExecutionOutput
  property_count: 1
  slug: step-functions-stopexecutionoutput
- name: SyncExecutionStatus
  property_count: 0
  slug: step-functions-syncexecutionstatus
- name: Tag
  property_count: 2
  slug: step-functions-tag
- name: TagKey
  property_count: 0
  slug: step-functions-tagkey
- name: TagKeyList
  property_count: 0
  slug: step-functions-tagkeylist
- name: TagList
  property_count: 0
  slug: step-functions-taglist
- name: TagResourceInput
  property_count: 2
  slug: step-functions-tagresourceinput
- name: TagResourceOutput
  property_count: 0
  slug: step-functions-tagresourceoutput
- name: TagValue
  property_count: 0
  slug: step-functions-tagvalue
- name: TaskCredentials
  property_count: 1
  slug: step-functions-taskcredentials
- name: TaskDoesNotExist
  property_count: 0
  slug: step-functions-taskdoesnotexist
- name: TaskFailedEventDetails
  property_count: 4
  slug: step-functions-taskfailedeventdetails
- name: TaskScheduledEventDetails
  property_count: 7
  slug: step-functions-taskscheduledeventdetails
- name: TaskStartedEventDetails
  property_count: 2
  slug: step-functions-taskstartedeventdetails
- name: TaskStartFailedEventDetails
  property_count: 4
  slug: step-functions-taskstartfailedeventdetails
- name: TaskSubmitFailedEventDetails
  property_count: 4
  slug: step-functions-tasksubmitfailedeventdetails
- name: TaskSubmittedEventDetails
  property_count: 4
  slug: step-functions-tasksubmittedeventdetails
- name: TaskSucceededEventDetails
  property_count: 4
  slug: step-functions-tasksucceededeventdetails
- name: TaskTimedOut
  property_count: 0
  slug: step-functions-tasktimedout
- name: TaskTimedOutEventDetails
  property_count: 4
  slug: step-functions-tasktimedouteventdetails
- name: TaskToken
  property_count: 0
  slug: step-functions-tasktoken
- name: TimeoutInSeconds
  property_count: 0
  slug: step-functions-timeoutinseconds
- name: Timestamp
  property_count: 0
  slug: step-functions-timestamp
- name: ToleratedFailureCount
  property_count: 0
  slug: step-functions-toleratedfailurecount
- name: ToleratedFailurePercentage
  property_count: 0
  slug: step-functions-toleratedfailurepercentage
- name: TooManyTags
  property_count: 0
  slug: step-functions-toomanytags
- name: TraceHeader
  property_count: 0
  slug: step-functions-traceheader
- name: TracingConfiguration
  property_count: 1
  slug: step-functions-tracingconfiguration
- name: truncated
  property_count: 0
  slug: step-functions-truncated
- name: UnsignedInteger
  property_count: 0
  slug: step-functions-unsignedinteger
- name: UnsignedLong
  property_count: 0
  slug: step-functions-unsignedlong
- name: UntagResourceInput
  property_count: 2
  slug: step-functions-untagresourceinput
- name: UntagResourceOutput
  property_count: 0
  slug: step-functions-untagresourceoutput
- name: UpdateMapRunInput
  property_count: 4
  slug: step-functions-updatemapruninput
- name: UpdateMapRunOutput
  property_count: 0
  slug: step-functions-updatemaprunoutput
- name: UpdateStateMachineInput
  property_count: 5
  slug: step-functions-updatestatemachineinput
- name: UpdateStateMachineOutput
  property_count: 1
  slug: step-functions-updatestatemachineoutput
- name: ValidationException
  property_count: 0
  slug: step-functions-validationexception
json_structures:
- name: Step Functions Activitydoesnotexist Structure
  property_count: 0
  slug: step-functions-activitydoesnotexist-structure
- name: Step Functions Activityfailedeventdetails Structure
  property_count: 0
  slug: step-functions-activityfailedeventdetails-structure
- name: Step Functions Activitylimitexceeded Structure
  property_count: 0
  slug: step-functions-activitylimitexceeded-structure
- name: Step Functions Activitylist Structure
  property_count: 0
  slug: step-functions-activitylist-structure
- name: Step Functions Activitylistitem Structure
  property_count: 0
  slug: step-functions-activitylistitem-structure
- name: Step Functions Activityscheduledeventdetails Structure
  property_count: 0
  slug: step-functions-activityscheduledeventdetails-structure
- name: Step Functions Activityschedulefailedeventdetails Structure
  property_count: 0
  slug: step-functions-activityschedulefailedeventdetails-structure
- name: Step Functions Activitystartedeventdetails Structure
  property_count: 0
  slug: step-functions-activitystartedeventdetails-structure
- name: Step Functions Activitysucceededeventdetails Structure
  property_count: 0
  slug: step-functions-activitysucceededeventdetails-structure
- name: Step Functions Activitytimedouteventdetails Structure
  property_count: 0
  slug: step-functions-activitytimedouteventdetails-structure
- name: Step Functions Activityworkerlimitexceeded Structure
  property_count: 0
  slug: step-functions-activityworkerlimitexceeded-structure
- name: Step Functions Arn Structure
  property_count: 0
  slug: step-functions-arn-structure
- name: Step Functions Billedduration Structure
  property_count: 0
  slug: step-functions-billedduration-structure
- name: Step Functions Billedmemoryused Structure
  property_count: 0
  slug: step-functions-billedmemoryused-structure
- name: Step Functions Billingdetails Structure
  property_count: 0
  slug: step-functions-billingdetails-structure
- name: Step Functions Cloudwatcheventsexecutiondatadetails Structure
  property_count: 0
  slug: step-functions-cloudwatcheventsexecutiondatadetails-structure
- name: Step Functions Cloudwatchlogsloggroup Structure
  property_count: 0
  slug: step-functions-cloudwatchlogsloggroup-structure
- name: Step Functions Connectorparameters Structure
  property_count: 0
  slug: step-functions-connectorparameters-structure
- name: Step Functions Createactivityinput Structure
  property_count: 0
  slug: step-functions-createactivityinput-structure
- name: Step Functions Createactivityoutput Structure
  property_count: 0
  slug: step-functions-createactivityoutput-structure
- name: Step Functions Createstatemachineinput Structure
  property_count: 0
  slug: step-functions-createstatemachineinput-structure
- name: Step Functions Createstatemachineoutput Structure
  property_count: 0
  slug: step-functions-createstatemachineoutput-structure
- name: Step Functions Definition Structure
  property_count: 0
  slug: step-functions-definition-structure
- name: Step Functions Deleteactivityinput Structure
  property_count: 0
  slug: step-functions-deleteactivityinput-structure
- name: Step Functions Deleteactivityoutput Structure
  property_count: 0
  slug: step-functions-deleteactivityoutput-structure
- name: Step Functions Deletestatemachineinput Structure
  property_count: 0
  slug: step-functions-deletestatemachineinput-structure
- name: Step Functions Deletestatemachineoutput Structure
  property_count: 0
  slug: step-functions-deletestatemachineoutput-structure
- name: Step Functions Describeactivityinput Structure
  property_count: 0
  slug: step-functions-describeactivityinput-structure
- name: Step Functions Describeactivityoutput Structure
  property_count: 0
  slug: step-functions-describeactivityoutput-structure
- name: Step Functions Describeexecutioninput Structure
  property_count: 0
  slug: step-functions-describeexecutioninput-structure
- name: Step Functions Describeexecutionoutput Structure
  property_count: 0
  slug: step-functions-describeexecutionoutput-structure
- name: Step Functions Describemapruninput Structure
  property_count: 0
  slug: step-functions-describemapruninput-structure
- name: Step Functions Describemaprunoutput Structure
  property_count: 0
  slug: step-functions-describemaprunoutput-structure
- name: Step Functions Describestatemachineforexecutioninput Structure
  property_count: 0
  slug: step-functions-describestatemachineforexecutioninput-structure
- name: Step Functions Describestatemachineforexecutionoutput Structure
  property_count: 0
  slug: step-functions-describestatemachineforexecutionoutput-structure
- name: Step Functions Describestatemachineinput Structure
  property_count: 0
  slug: step-functions-describestatemachineinput-structure
- name: Step Functions Describestatemachineoutput Structure
  property_count: 0
  slug: step-functions-describestatemachineoutput-structure
- name: Step Functions Enabled Structure
  property_count: 0
  slug: step-functions-enabled-structure
- name: Step Functions Eventid Structure
  property_count: 0
  slug: step-functions-eventid-structure
- name: Step Functions Executionabortedeventdetails Structure
  property_count: 0
  slug: step-functions-executionabortedeventdetails-structure
- name: Step Functions Executionalreadyexists Structure
  property_count: 0
  slug: step-functions-executionalreadyexists-structure
- name: Step Functions Executiondoesnotexist Structure
  property_count: 0
  slug: step-functions-executiondoesnotexist-structure
- name: Step Functions Executionfailedeventdetails Structure
  property_count: 0
  slug: step-functions-executionfailedeventdetails-structure
- name: Step Functions Executionlimitexceeded Structure
  property_count: 0
  slug: step-functions-executionlimitexceeded-structure
- name: Step Functions Executionlist Structure
  property_count: 0
  slug: step-functions-executionlist-structure
- name: Step Functions Executionlistitem Structure
  property_count: 0
  slug: step-functions-executionlistitem-structure
- name: Step Functions Executionstartedeventdetails Structure
  property_count: 0
  slug: step-functions-executionstartedeventdetails-structure
- name: Step Functions Executionstatus Structure
  property_count: 0
  slug: step-functions-executionstatus-structure
- name: Step Functions Executionsucceededeventdetails Structure
  property_count: 0
  slug: step-functions-executionsucceededeventdetails-structure
- name: Step Functions Executiontimedouteventdetails Structure
  property_count: 0
  slug: step-functions-executiontimedouteventdetails-structure
- name: Step Functions Getactivitytaskinput Structure
  property_count: 0
  slug: step-functions-getactivitytaskinput-structure
- name: Step Functions Getactivitytaskoutput Structure
  property_count: 0
  slug: step-functions-getactivitytaskoutput-structure
- name: Step Functions Getexecutionhistoryinput Structure
  property_count: 0
  slug: step-functions-getexecutionhistoryinput-structure
- name: Step Functions Getexecutionhistoryoutput Structure
  property_count: 0
  slug: step-functions-getexecutionhistoryoutput-structure
- name: Step Functions Historyevent Structure
  property_count: 0
  slug: step-functions-historyevent-structure
- name: Step Functions Historyeventexecutiondatadetails Structure
  property_count: 0
  slug: step-functions-historyeventexecutiondatadetails-structure
- name: Step Functions Historyeventlist Structure
  property_count: 0
  slug: step-functions-historyeventlist-structure
- name: Step Functions Historyeventtype Structure
  property_count: 0
  slug: step-functions-historyeventtype-structure
- name: Step Functions Identity Structure
  property_count: 0
  slug: step-functions-identity-structure
- name: Step Functions Includeddetails Structure
  property_count: 0
  slug: step-functions-includeddetails-structure
- name: Step Functions Includeexecutiondata Structure
  property_count: 0
  slug: step-functions-includeexecutiondata-structure
- name: Step Functions Includeexecutiondatagetexecutionhistory Structure
  property_count: 0
  slug: step-functions-includeexecutiondatagetexecutionhistory-structure
- name: Step Functions Invalidarn Structure
  property_count: 0
  slug: step-functions-invalidarn-structure
- name: Step Functions Invaliddefinition Structure
  property_count: 0
  slug: step-functions-invaliddefinition-structure
- name: Step Functions Invalidexecutioninput Structure
  property_count: 0
  slug: step-functions-invalidexecutioninput-structure
- name: Step Functions Invalidloggingconfiguration Structure
  property_count: 0
  slug: step-functions-invalidloggingconfiguration-structure
- name: Step Functions Invalidname Structure
  property_count: 0
  slug: step-functions-invalidname-structure
- name: Step Functions Invalidoutput Structure
  property_count: 0
  slug: step-functions-invalidoutput-structure
- name: Step Functions Invalidtoken Structure
  property_count: 0
  slug: step-functions-invalidtoken-structure
- name: Step Functions Invalidtracingconfiguration Structure
  property_count: 0
  slug: step-functions-invalidtracingconfiguration-structure
- name: Step Functions Lambdafunctionfailedeventdetails Structure
  property_count: 0
  slug: step-functions-lambdafunctionfailedeventdetails-structure
- name: Step Functions Lambdafunctionscheduledeventdetails Structure
  property_count: 0
  slug: step-functions-lambdafunctionscheduledeventdetails-structure
- name: Step Functions Lambdafunctionschedulefailedeventdetails Structure
  property_count: 0
  slug: step-functions-lambdafunctionschedulefailedeventdetails-structure
- name: Step Functions Lambdafunctionstartfailedeventdetails Structure
  property_count: 0
  slug: step-functions-lambdafunctionstartfailedeventdetails-structure
- name: Step Functions Lambdafunctionsucceededeventdetails Structure
  property_count: 0
  slug: step-functions-lambdafunctionsucceededeventdetails-structure
- name: Step Functions Lambdafunctiontimedouteventdetails Structure
  property_count: 0
  slug: step-functions-lambdafunctiontimedouteventdetails-structure
- name: Step Functions Listactivitiesinput Structure
  property_count: 0
  slug: step-functions-listactivitiesinput-structure
- name: Step Functions Listactivitiesoutput Structure
  property_count: 0
  slug: step-functions-listactivitiesoutput-structure
- name: Step Functions Listexecutionsinput Structure
  property_count: 0
  slug: step-functions-listexecutionsinput-structure
- name: Step Functions Listexecutionsoutput Structure
  property_count: 0
  slug: step-functions-listexecutionsoutput-structure
- name: Step Functions Listexecutionspagetoken Structure
  property_count: 0
  slug: step-functions-listexecutionspagetoken-structure
- name: Step Functions Listmaprunsinput Structure
  property_count: 0
  slug: step-functions-listmaprunsinput-structure
- name: Step Functions Listmaprunsoutput Structure
  property_count: 0
  slug: step-functions-listmaprunsoutput-structure
- name: Step Functions Liststatemachinesinput Structure
  property_count: 0
  slug: step-functions-liststatemachinesinput-structure
- name: Step Functions Liststatemachinesoutput Structure
  property_count: 0
  slug: step-functions-liststatemachinesoutput-structure
- name: Step Functions Listtagsforresourceinput Structure
  property_count: 0
  slug: step-functions-listtagsforresourceinput-structure
- name: Step Functions Listtagsforresourceoutput Structure
  property_count: 0
  slug: step-functions-listtagsforresourceoutput-structure
- name: Step Functions Logdestination Structure
  property_count: 0
  slug: step-functions-logdestination-structure
- name: Step Functions Logdestinationlist Structure
  property_count: 0
  slug: step-functions-logdestinationlist-structure
- name: Step Functions Loggingconfiguration Structure
  property_count: 0
  slug: step-functions-loggingconfiguration-structure
- name: Step Functions Loglevel Structure
  property_count: 0
  slug: step-functions-loglevel-structure
- name: Step Functions Longarn Structure
  property_count: 0
  slug: step-functions-longarn-structure
- name: Step Functions Mapiterationeventdetails Structure
  property_count: 0
  slug: step-functions-mapiterationeventdetails-structure
- name: Step Functions Maprunexecutioncounts Structure
  property_count: 0
  slug: step-functions-maprunexecutioncounts-structure
- name: Step Functions Maprunfailedeventdetails Structure
  property_count: 0
  slug: step-functions-maprunfailedeventdetails-structure
- name: Step Functions Maprunitemcounts Structure
  property_count: 0
  slug: step-functions-maprunitemcounts-structure
- name: Step Functions Maprunlabel Structure
  property_count: 0
  slug: step-functions-maprunlabel-structure
- name: Step Functions Maprunlist Structure
  property_count: 0
  slug: step-functions-maprunlist-structure
- name: Step Functions Maprunlistitem Structure
  property_count: 0
  slug: step-functions-maprunlistitem-structure
- name: Step Functions Maprunstartedeventdetails Structure
  property_count: 0
  slug: step-functions-maprunstartedeventdetails-structure
- name: Step Functions Maprunstatus Structure
  property_count: 0
  slug: step-functions-maprunstatus-structure
- name: Step Functions Mapstatestartedeventdetails Structure
  property_count: 0
  slug: step-functions-mapstatestartedeventdetails-structure
- name: Step Functions Maxconcurrency Structure
  property_count: 0
  slug: step-functions-maxconcurrency-structure
- name: Step Functions Missingrequiredparameter Structure
  property_count: 0
  slug: step-functions-missingrequiredparameter-structure
- name: Step Functions Name Structure
  property_count: 0
  slug: step-functions-name-structure
- name: Step Functions Pagesize Structure
  property_count: 0
  slug: step-functions-pagesize-structure
- name: Step Functions Pagetoken Structure
  property_count: 0
  slug: step-functions-pagetoken-structure
- name: Step Functions Resourcenotfound Structure
  property_count: 0
  slug: step-functions-resourcenotfound-structure
- name: Step Functions Reverseorder Structure
  property_count: 0
  slug: step-functions-reverseorder-structure
- name: Step Functions Sendtaskfailureinput Structure
  property_count: 0
  slug: step-functions-sendtaskfailureinput-structure
- name: Step Functions Sendtaskfailureoutput Structure
  property_count: 0
  slug: step-functions-sendtaskfailureoutput-structure
- name: Step Functions Sendtaskheartbeatinput Structure
  property_count: 0
  slug: step-functions-sendtaskheartbeatinput-structure
- name: Step Functions Sendtaskheartbeatoutput Structure
  property_count: 0
  slug: step-functions-sendtaskheartbeatoutput-structure
- name: Step Functions Sendtasksuccessinput Structure
  property_count: 0
  slug: step-functions-sendtasksuccessinput-structure
- name: Step Functions Sendtasksuccessoutput Structure
  property_count: 0
  slug: step-functions-sendtasksuccessoutput-structure
- name: Step Functions Sensitivecause Structure
  property_count: 0
  slug: step-functions-sensitivecause-structure
- name: Step Functions Sensitivedata Structure
  property_count: 0
  slug: step-functions-sensitivedata-structure
- name: Step Functions Sensitivedatajobinput Structure
  property_count: 0
  slug: step-functions-sensitivedatajobinput-structure
- name: Step Functions Sensitiveerror Structure
  property_count: 0
  slug: step-functions-sensitiveerror-structure
- name: Step Functions Startexecutioninput Structure
  property_count: 0
  slug: step-functions-startexecutioninput-structure
- name: Step Functions Startexecutionoutput Structure
  property_count: 0
  slug: step-functions-startexecutionoutput-structure
- name: Step Functions Startsyncexecutioninput Structure
  property_count: 0
  slug: step-functions-startsyncexecutioninput-structure
- name: Step Functions Startsyncexecutionoutput Structure
  property_count: 0
  slug: step-functions-startsyncexecutionoutput-structure
- name: Step Functions Stateenteredeventdetails Structure
  property_count: 0
  slug: step-functions-stateenteredeventdetails-structure
- name: Step Functions Stateexitedeventdetails Structure
  property_count: 0
  slug: step-functions-stateexitedeventdetails-structure
- name: Step Functions Statemachinealreadyexists Structure
  property_count: 0
  slug: step-functions-statemachinealreadyexists-structure
- name: Step Functions Statemachinedeleting Structure
  property_count: 0
  slug: step-functions-statemachinedeleting-structure
- name: Step Functions Statemachinedoesnotexist Structure
  property_count: 0
  slug: step-functions-statemachinedoesnotexist-structure
- name: Step Functions Statemachinelimitexceeded Structure
  property_count: 0
  slug: step-functions-statemachinelimitexceeded-structure
- name: Step Functions Statemachinelist Structure
  property_count: 0
  slug: step-functions-statemachinelist-structure
- name: Step Functions Statemachinelistitem Structure
  property_count: 0
  slug: step-functions-statemachinelistitem-structure
- name: Step Functions Statemachinestatus Structure
  property_count: 0
  slug: step-functions-statemachinestatus-structure
- name: Step Functions Statemachinetype Structure
  property_count: 0
  slug: step-functions-statemachinetype-structure
- name: Step Functions Statemachinetypenotsupported Structure
  property_count: 0
  slug: step-functions-statemachinetypenotsupported-structure
- name: Step Functions Stopexecutioninput Structure
  property_count: 0
  slug: step-functions-stopexecutioninput-structure
- name: Step Functions Stopexecutionoutput Structure
  property_count: 0
  slug: step-functions-stopexecutionoutput-structure
- name: Step Functions Syncexecutionstatus Structure
  property_count: 0
  slug: step-functions-syncexecutionstatus-structure
- name: Step Functions Tag Structure
  property_count: 0
  slug: step-functions-tag-structure
- name: Step Functions Tagkey Structure
  property_count: 0
  slug: step-functions-tagkey-structure
- name: Step Functions Tagkeylist Structure
  property_count: 0
  slug: step-functions-tagkeylist-structure
- name: Step Functions Taglist Structure
  property_count: 0
  slug: step-functions-taglist-structure
- name: Step Functions Tagresourceinput Structure
  property_count: 0
  slug: step-functions-tagresourceinput-structure
- name: Step Functions Tagresourceoutput Structure
  property_count: 0
  slug: step-functions-tagresourceoutput-structure
- name: Step Functions Tagvalue Structure
  property_count: 0
  slug: step-functions-tagvalue-structure
- name: Step Functions Taskcredentials Structure
  property_count: 0
  slug: step-functions-taskcredentials-structure
- name: Step Functions Taskdoesnotexist Structure
  property_count: 0
  slug: step-functions-taskdoesnotexist-structure
- name: Step Functions Taskfailedeventdetails Structure
  property_count: 0
  slug: step-functions-taskfailedeventdetails-structure
- name: Step Functions Taskscheduledeventdetails Structure
  property_count: 0
  slug: step-functions-taskscheduledeventdetails-structure
- name: Step Functions Taskstartedeventdetails Structure
  property_count: 0
  slug: step-functions-taskstartedeventdetails-structure
- name: Step Functions Taskstartfailedeventdetails Structure
  property_count: 0
  slug: step-functions-taskstartfailedeventdetails-structure
- name: Step Functions Tasksubmitfailedeventdetails Structure
  property_count: 0
  slug: step-functions-tasksubmitfailedeventdetails-structure
- name: Step Functions Tasksubmittedeventdetails Structure
  property_count: 0
  slug: step-functions-tasksubmittedeventdetails-structure
- name: Step Functions Tasksucceededeventdetails Structure
  property_count: 0
  slug: step-functions-tasksucceededeventdetails-structure
- name: Step Functions Tasktimedout Structure
  property_count: 0
  slug: step-functions-tasktimedout-structure
- name: Step Functions Tasktimedouteventdetails Structure
  property_count: 0
  slug: step-functions-tasktimedouteventdetails-structure
- name: Step Functions Tasktoken Structure
  property_count: 0
  slug: step-functions-tasktoken-structure
- name: Step Functions Timeoutinseconds Structure
  property_count: 0
  slug: step-functions-timeoutinseconds-structure
- name: Step Functions Timestamp Structure
  property_count: 0
  slug: step-functions-timestamp-structure
- name: Step Functions Toleratedfailurecount Structure
  property_count: 0
  slug: step-functions-toleratedfailurecount-structure
- name: Step Functions Toleratedfailurepercentage Structure
  property_count: 0
  slug: step-functions-toleratedfailurepercentage-structure
- name: Step Functions Toomanytags Structure
  property_count: 0
  slug: step-functions-toomanytags-structure
- name: Step Functions Traceheader Structure
  property_count: 0
  slug: step-functions-traceheader-structure
- name: Step Functions Tracingconfiguration Structure
  property_count: 0
  slug: step-functions-tracingconfiguration-structure
- name: Step Functions Truncated Structure
  property_count: 0
  slug: step-functions-truncated-structure
- name: Step Functions Unsignedinteger Structure
  property_count: 0
  slug: step-functions-unsignedinteger-structure
- name: Step Functions Unsignedlong Structure
  property_count: 0
  slug: step-functions-unsignedlong-structure
- name: Step Functions Untagresourceinput Structure
  property_count: 0
  slug: step-functions-untagresourceinput-structure
- name: Step Functions Untagresourceoutput Structure
  property_count: 0
  slug: step-functions-untagresourceoutput-structure
- name: Step Functions Updatemapruninput Structure
  property_count: 0
  slug: step-functions-updatemapruninput-structure
- name: Step Functions Updatemaprunoutput Structure
  property_count: 0
  slug: step-functions-updatemaprunoutput-structure
- name: Step Functions Updatestatemachineinput Structure
  property_count: 0
  slug: step-functions-updatestatemachineinput-structure
- name: Step Functions Updatestatemachineoutput Structure
  property_count: 0
  slug: step-functions-updatestatemachineoutput-structure
- name: Step Functions Validationexception Structure
  property_count: 0
  slug: step-functions-validationexception-structure
jsonld:
- class_count: 40
  name: Aws Step Functions Context
  property_count: 0
  slug: aws-step-functions-context
layout: provider
mcp_servers:
- description: The Step Functions Developer Guide tells agents to use the AWS MCP Server, a hosted remote server for all of AWS that calls the Step Functions API through aws___run_script. AWS Labs also ships a local
  name: AWS Step Functions MCP servers
  slug: aws-step-functions-mcp-servers
modified: '2026-12-24'
name: AWS Step Functions
nav: Providers
network: true
overview: 'AWS Step Functions is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including State Machines API, AWS Step Functions API, AWS Step Functions #X Amz Target=AWSStepFunctions.CreateStat… API, and 6 more. Tagged areas include Amazon Web Services, iPaaS, Orchestration, Serverless, and Workflows.


  The AWS Step Functions catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  AWS Step Functions'' developer surface includes CLI, changelog, sandbox, signup flow, getting-started guide, API reference, FAQ, and 59 more developer resources.'
plans:
- name: AWS Step Functions Plans Pricing
  plan_count: 7
  slug: aws-step-functions-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 75
  name: AWS Step Functions Rate Limits
  slug: aws-step-functions-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: AWS Step Functions — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: aws-step-functions-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: AWS Step Functions API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: aws-step-functions-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: AWS Step Functions API Rules
  rule_count: 16
  severity_counts:
    error: 4
    hint: 0
    info: 2
    warn: 10
  slug: aws-step-functions-spectral-rules
score:
  band: exemplar
  composite: 79.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 77.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 79.66
  coverage:
    artifact_dirs: 49
    catalog_earned: 93.0
    catalog_earned_first_party: 24.0
    catalog_gap: 22.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.6
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 75.5
    developer_ergonomics: 82.0
    discoverability: 91.7
    operational_transparency: 71.4
  previous_composite: 80.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 11.1
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aws-step-functions/aws-step-functions-2026-06-20T172818.png
security:
- kind: authentication
  name: AWS Step Functions Authentication
  slug: aws-step-functions-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AWS Step Functions Domain Security
  slug: aws-step-functions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AWS Step Functions Vulnerability Disclosure
  slug: aws-step-functions-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: AWS Step Functions Trust Center
  slug: aws-step-functions-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: deploy-a-state-machine
  slug: aws-step-functions-deploy-a-state-machine
  url: https://artifacts.apis.io/aws-step-functions/skills/aws-step-functions-deploy-a-state-machine.md
- name: run-a-workflow
  slug: aws-step-functions-run-a-workflow
  url: https://artifacts.apis.io/aws-step-functions/skills/aws-step-functions-run-a-workflow.md
slug: aws-step-functions
tags:
- Amazon Web Services
- iPaaS
- Orchestration
- Serverless
- Workflows
- State Machines
use_cases:
- description: Coordinate multiple microservices in a reliable, fault-tolerant workflow.
  name: Microservice Orchestration
- description: Build ETL pipelines that process data in parallel across multiple services.
  name: Data Processing Pipelines
- description: Implement approval workflows that wait for human decisions via task tokens.
  name: Human Approval Workflows
- description: Automate complex multi-step processes triggered by events.
  name: Event-Driven Automation
- description: Orchestrate ML model training, evaluation, and deployment using SageMaker integrations.
  name: Machine Learning Pipelines
website: https://aws.amazon.com/step-functions/
---
