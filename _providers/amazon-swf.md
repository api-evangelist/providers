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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 2
  name: Amazon Simple Workflow Service Agentic Access
  operation_count: 59
  slug: amazon-swf-agentic-access
  summary_line: 59 operations · 44 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://swf.amazonaws.com
  baseurl_source: declared
  description: The Amazon Simple Workflow Service API from Amazon Simple Workflow Service — 37 operation(s) for amazon simple workflow service.
  name: Amazon Simple Workflow Service Amazon Simple Workflow Service API
  phrasing_intents:
  - id: CountClosedWorkflowExecutions
    intent: Count closed workflow executions
    question: How many workflow executions in a domain have already finished?
  - id: CountOpenWorkflowExecutions
    intent: Count open workflow executions
    question: How many workflow executions are still running in a domain?
  - id: CountPendingActivityTasks
    intent: Count pending activity tasks
    question: How many activity tasks are waiting in a task list?
  - id: CountPendingDecisionTasks
    intent: Count pending decision tasks
    question: How many decision tasks are waiting in a task list?
  - id: DeprecateActivityType
    intent: Deprecate an activity type
    question: How do I stop new activity tasks of a type being scheduled?
  - id: DeprecateDomain
    intent: Deprecate a domain
    question: How do I retire a domain so no new workflow executions can start?
  - id: DeprecateWorkflowType
    intent: Deprecate a workflow type
    question: How do I stop new workflow executions of a type being started?
  - id: PollForActivityTask
    intent: Poll for an activity task
    question: How does a worker pick up an activity task from a task list?
  phrasing_ops: 37
  slug: amazon-swf-amazon-simple-workflow-service-api
- baseURL: https://swf.amazonaws.com
  baseurl_source: declared
  description: The Swf Operations API from Amazon Simple Workflow Service — 2 operation(s) for swf operations.
  name: Amazon Simple Workflow Service Swf Operations API
  phrasing_intents:
  - id: CountClosedWorkflowExecutions
    intent: Count closed workflow executions in a domain
    question: How many closed workflow executions ran in my domain last month?
  - id: CountOpenWorkflowExecutions
    intent: Count open workflow executions in a domain
    question: How many workflow executions are still running in my domain?
  - id: CountPendingActivityTasks
    intent: Count pending activity tasks in a task list
    question: How many activity tasks are waiting to be picked up in a task list?
  - id: CountPendingDecisionTasks
    intent: Count pending decision tasks in a task list
    question: How many decision tasks are waiting for a decider in a task list?
  - id: DeprecateActivityType
    intent: Deprecate an activity type
    question: How do I stop new activity tasks being scheduled for an activity type?
  - id: DeprecateDomain
    intent: Deprecate a domain
    question: How do I stop new workflow executions being created in a domain?
  - id: DeprecateWorkflowType
    intent: Deprecate a workflow type
    question: How do I stop new workflow executions of a type from starting?
  - id: PollForActivityTask
    intent: Poll a task list for an activity task
    question: How do I get an activity task to work on from a task list?
  phrasing_ops: 22
  slug: amazon-swf-operations-api
artifact_total: 563
collections:
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-countclosedworkflowexecutions-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountOpenWorkflowExecutions API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-countopenworkflowexecutions-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountPendingActivityTasks API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-countpendingactivitytasks-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountPendingDecisionTasks API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-countpendingdecisiontasks-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.DeprecateActivityType API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-deprecateactivitytype-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.DeprecateDomain API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-deprecatedomain-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.DeprecateWorkflowType API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-deprecateworkflowtype-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.DescribeActivityType API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-describeactivitytype-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.DescribeDomain API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-describedomain-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.DescribeWorkflowExecution API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-describeworkflowexecution-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.DescribeWorkflowType API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-describeworkflowtype-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.GetWorkflowExecutionHistory API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-getworkflowexecutionhistory-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.ListActivityTypes API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-listactivitytypes-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.ListClosedWorkflowExecutions API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-listclosedworkflowexecutions-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.ListDomains API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-listdomains-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.ListOpenWorkflowExecutions API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-listopenworkflowexecutions-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.ListTagsForResource API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-listtagsforresource-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.ListWorkflowTypes API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-listworkflowtypes-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.PollForActivityTask API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-pollforactivitytask-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.PollForDecisionTask API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-pollfordecisiontask-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.RecordActivityTaskHeartbeat API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-recordactivitytaskheartbeat-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.RegisterActivityType API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-registeractivitytype-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.RegisterDomain API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-registerdomain-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.RegisterWorkflowType API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-registerworkflowtype-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.RequestCancelWorkflowExecution API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-requestcancelworkflowexecution-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.RespondActivityTaskCanceled API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-respondactivitytaskcanceled-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.RespondActivityTaskCompleted API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-respondactivitytaskcompleted-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.RespondActivityTaskFailed API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-respondactivitytaskfailed-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.RespondDecisionTaskCompleted API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-responddecisiontaskcompleted-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.SignalWorkflowExecution API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-signalworkflowexecution-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.StartWorkflowExecution API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-startworkflowexecution-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.TagResource API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-tagresource-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.TerminateWorkflowExecution API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-terminateworkflowexecution-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.UndeprecateActivityType API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-undeprecateactivitytype-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.UndeprecateDomain API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-undeprecatedomain-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.UndeprecateWorkflowType API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-undeprecateworkflowtype-api
- collection_type: postman
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.UntagResource API'
  slug: postman-amazon-swf-x-amz-target-simpleworkflowservice-untagresource-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-countclosedworkflowexecutions-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountOpenWorkflowExecutions API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-countopenworkflowexecutions-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountPendingActivityTasks API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-countpendingactivitytasks-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountPendingDecisionTasks API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-countpendingdecisiontasks-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.DeprecateActivityType API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-deprecateactivitytype-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.DeprecateDomain API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-deprecatedomain-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.DeprecateWorkflowType API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-deprecateworkflowtype-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.DescribeActivityType API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-describeactivitytype-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.DescribeDomain API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-describedomain-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.DescribeWorkflowExecution API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-describeworkflowexecution-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.DescribeWorkflowType API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-describeworkflowtype-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.GetWorkflowExecutionHistory API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-getworkflowexecutionhistory-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.ListActivityTypes API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-listactivitytypes-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.ListClosedWorkflowExecutions API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-listclosedworkflowexecutions-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.ListDomains API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-listdomains-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.ListOpenWorkflowExecutions API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-listopenworkflowexecutions-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.ListTagsForResource API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-listtagsforresource-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.ListWorkflowTypes API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-listworkflowtypes-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.PollForActivityTask API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-pollforactivitytask-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.PollForDecisionTask API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-pollfordecisiontask-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.RecordActivityTaskHeartbeat API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-recordactivitytaskheartbeat-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.RegisterActivityType API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-registeractivitytype-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.RegisterDomain API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-registerdomain-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.RegisterWorkflowType API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-registerworkflowtype-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.RequestCancelWorkflowExecution API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-requestcancelworkflowexecution-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.RespondActivityTaskCanceled API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-respondactivitytaskcanceled-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.RespondActivityTaskCompleted API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-respondactivitytaskcompleted-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.RespondActivityTaskFailed API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-respondactivitytaskfailed-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.RespondDecisionTaskCompleted API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-responddecisiontaskcompleted-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.SignalWorkflowExecution API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-signalworkflowexecution-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.StartWorkflowExecution API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-startworkflowexecution-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.TagResource API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-tagresource-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.TerminateWorkflowExecution API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-terminateworkflowexecution-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.UndeprecateActivityType API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-undeprecateactivitytype-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.UndeprecateDomain API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-undeprecatedomain-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.UndeprecateWorkflowType API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-undeprecateworkflowtype-api
- collection_type: open
  name: 'Amazon Simple Workflow Service #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.CountClosedWorkflowExecutions #X Amz Target=SimpleWorkflowService.UntagResource API'
  slug: open-amazon-swf-x-amz-target-simpleworkflowservice-untagresource-api
common:
- group: start
  title: ''
  type: Sandbox
  url: https://console.aws.amazon.com/console/home/?nc2=h_si&src=header-signin
- group: design
  href: https://artifacts.apis.io/amazon-swf/rules/amazon-swf-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-swf-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-swf/rules/amazon-swf-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-swf-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-swf/rules/amazon-swf-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-swf-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-swf/json-ld/amazon-swf-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-swf-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-swf/vocabulary/amazon-swf-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-swf-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-swf/data-model/amazon-swf-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-swf-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-swf/cli/amazon-swf-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-swf-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-swf/conventions/amazon-swf-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-swf-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-swf/conventions/amazon-swf-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-swf-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-adv-versioning.html
- group: design
  href: https://artifacts.apis.io/amazon-swf/lifecycle/amazon-swf-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-swf-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-swf/errors/amazon-swf-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-swf-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-swf/conformance/amazon-swf-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-swf-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-swf/llms/amazon-swf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-swf-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-swf/well-known/amazon-swf-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-swf-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-swf/well-known/amazon-swf-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-swf-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-swf/hosts/amazon-swf-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-swf-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-swf/vendors/amazon-swf-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-swf-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-swf/packages/amazon-swf-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-swf-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-swf/packages/amazon-swf-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-swf-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-swf/plans/amazon-swf-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-swf-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-swf/rate-limits/amazon-swf-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-swf-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-swf/finops/amazon-swf-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-swf-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-simple-workflow-service/overview
- group: agent
  href: https://artifacts.apis.io/amazon-swf/agentic-access/amazon-swf-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-swf-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-swf/security/amazon-swf-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-swf-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-swf/security/amazon-swf-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-swf-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-swf/security/amazon-swf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-swf-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-swf/authentication/amazon-swf-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-swf-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/swf/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/amazonswf/latest/developerguide/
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
- group: start
  title: ''
  type: Signup
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: start
  title: ''
  type: Login
  url: https://aws.amazon.com/console/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-swf/terms/amazon-swf-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-swf-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-swf/privacy/amazon-swf-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-swf-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-swf/compliance/amazon-swf-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-swf-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-swf/eligibility/amazon-swf-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-swf-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-swf/ai-preferences/amazon-swf-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-swf-ai-preferences.yml
created: '2026-03-16'
description: Amazon Simple Workflow Service (Amazon SWF) helps developers build, run, and scale background jobs that have parallel or sequential steps. It is a fully managed state tracker and task coordinator in the cloud that manages intertask dependencies, scheduling, and concurrency for application workflows.
examples:
- key_count: 2
  name: Amazon Simple Workflow Service Poll Activity Task Example
  slug: amazon-swf-poll-activity-task-example
- key_count: 3
  name: Amazon Simple Workflow Service Register Domain Example
  slug: amazon-swf-register-domain-example
- key_count: 7
  name: Amazon Simple Workflow Service Start Workflow Execution Example
  slug: amazon-swf-start-workflow-execution-example
features:
- description: Manages inter-task dependencies, scheduling, and concurrency for distributed workflows.
  name: Task Coordination
- description: Durably maintains application execution state throughout workflow lifecycle.
  name: State Tracking
- description: Supports workflows that run for up to 1 year with activity timeouts and retries.
  name: Long-Running Workflows
- description: Separates orchestration logic (deciders) from execution logic (activity workers).
  name: Decider and Activity Workers
- description: Supports multiple versions of workflow and activity types for safe deployments.
  name: Workflow Versioning
finops:
- has_sources: true
  method: derived
  name: Amazon Simple Workflow Service Finops
  primary_unit: gb
  service_category: ''
  slug: amazon-swf-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-swf.png
json_schemas:
- name: ActivityTask
  property_count: 6
  slug: amazon-swf-activity-task
- name: ActivityId
  property_count: 0
  slug: amazon-swf-activityid
- name: ActivityTask
  property_count: 6
  slug: amazon-swf-activitytask
- name: ActivityTaskCanceledEventAttributes
  property_count: 4
  slug: amazon-swf-activitytaskcanceledeventattributes
- name: ActivityTaskCancelRequestedEventAttributes
  property_count: 2
  slug: amazon-swf-activitytaskcancelrequestedeventattributes
- name: ActivityTaskCompletedEventAttributes
  property_count: 3
  slug: amazon-swf-activitytaskcompletedeventattributes
- name: ActivityTaskFailedEventAttributes
  property_count: 4
  slug: amazon-swf-activitytaskfailedeventattributes
- name: ActivityTaskScheduledEventAttributes
  property_count: 11
  slug: amazon-swf-activitytaskscheduledeventattributes
- name: ActivityTaskStartedEventAttributes
  property_count: 2
  slug: amazon-swf-activitytaskstartedeventattributes
- name: ActivityTaskStatus
  property_count: 1
  slug: amazon-swf-activitytaskstatus
- name: ActivityTaskTimedOutEventAttributes
  property_count: 4
  slug: amazon-swf-activitytasktimedouteventattributes
- name: ActivityTaskTimeoutType
  property_count: 0
  slug: amazon-swf-activitytasktimeouttype
- name: ActivityType
  property_count: 2
  slug: amazon-swf-activitytype
- name: ActivityTypeConfiguration
  property_count: 6
  slug: amazon-swf-activitytypeconfiguration
- name: ActivityTypeDetail
  property_count: 2
  slug: amazon-swf-activitytypedetail
- name: ActivityTypeInfo
  property_count: 5
  slug: amazon-swf-activitytypeinfo
- name: ActivityTypeInfoList
  property_count: 0
  slug: amazon-swf-activitytypeinfolist
- name: ActivityTypeInfos
  property_count: 2
  slug: amazon-swf-activitytypeinfos
- name: Arn
  property_count: 0
  slug: amazon-swf-arn
- name: Canceled
  property_count: 0
  slug: amazon-swf-canceled
- name: CancelTimerDecisionAttributes
  property_count: 1
  slug: amazon-swf-canceltimerdecisionattributes
- name: CancelTimerFailedCause
  property_count: 0
  slug: amazon-swf-canceltimerfailedcause
- name: CancelTimerFailedEventAttributes
  property_count: 3
  slug: amazon-swf-canceltimerfailedeventattributes
- name: CancelWorkflowExecutionDecisionAttributes
  property_count: 1
  slug: amazon-swf-cancelworkflowexecutiondecisionattributes
- name: CancelWorkflowExecutionFailedCause
  property_count: 0
  slug: amazon-swf-cancelworkflowexecutionfailedcause
- name: CancelWorkflowExecutionFailedEventAttributes
  property_count: 2
  slug: amazon-swf-cancelworkflowexecutionfailedeventattributes
- name: CauseMessage
  property_count: 0
  slug: amazon-swf-causemessage
- name: ChildPolicy
  property_count: 0
  slug: amazon-swf-childpolicy
- name: ChildWorkflowExecutionCanceledEventAttributes
  property_count: 5
  slug: amazon-swf-childworkflowexecutioncanceledeventattributes
- name: ChildWorkflowExecutionCompletedEventAttributes
  property_count: 5
  slug: amazon-swf-childworkflowexecutioncompletedeventattributes
- name: ChildWorkflowExecutionFailedEventAttributes
  property_count: 6
  slug: amazon-swf-childworkflowexecutionfailedeventattributes
- name: ChildWorkflowExecutionStartedEventAttributes
  property_count: 3
  slug: amazon-swf-childworkflowexecutionstartedeventattributes
- name: ChildWorkflowExecutionTerminatedEventAttributes
  property_count: 4
  slug: amazon-swf-childworkflowexecutionterminatedeventattributes
- name: ChildWorkflowExecutionTimedOutEventAttributes
  property_count: 5
  slug: amazon-swf-childworkflowexecutiontimedouteventattributes
- name: CloseStatus
  property_count: 0
  slug: amazon-swf-closestatus
- name: CloseStatusFilter
  property_count: 1
  slug: amazon-swf-closestatusfilter
- name: CompleteWorkflowExecutionDecisionAttributes
  property_count: 1
  slug: amazon-swf-completeworkflowexecutiondecisionattributes
- name: CompleteWorkflowExecutionFailedCause
  property_count: 0
  slug: amazon-swf-completeworkflowexecutionfailedcause
- name: CompleteWorkflowExecutionFailedEventAttributes
  property_count: 2
  slug: amazon-swf-completeworkflowexecutionfailedeventattributes
- name: ContinueAsNewWorkflowExecutionDecisionAttributes
  property_count: 9
  slug: amazon-swf-continueasnewworkflowexecutiondecisionattributes
- name: ContinueAsNewWorkflowExecutionFailedCause
  property_count: 0
  slug: amazon-swf-continueasnewworkflowexecutionfailedcause
- name: ContinueAsNewWorkflowExecutionFailedEventAttributes
  property_count: 2
  slug: amazon-swf-continueasnewworkflowexecutionfailedeventattributes
- name: Count
  property_count: 0
  slug: amazon-swf-count
- name: CountClosedWorkflowExecutionsInput
  property_count: 7
  slug: amazon-swf-countclosedworkflowexecutionsinput
- name: CountOpenWorkflowExecutionsInput
  property_count: 5
  slug: amazon-swf-countopenworkflowexecutionsinput
- name: CountPendingActivityTasksInput
  property_count: 2
  slug: amazon-swf-countpendingactivitytasksinput
- name: CountPendingDecisionTasksInput
  property_count: 2
  slug: amazon-swf-countpendingdecisiontasksinput
- name: Data
  property_count: 0
  slug: amazon-swf-data
- name: Decision
  property_count: 14
  slug: amazon-swf-decision
- name: DecisionTask
  property_count: 7
  slug: amazon-swf-decision-task
- name: DecisionList
  property_count: 0
  slug: amazon-swf-decisionlist
- name: DecisionTask
  property_count: 7
  slug: amazon-swf-decisiontask
- name: DecisionTaskCompletedEventAttributes
  property_count: 3
  slug: amazon-swf-decisiontaskcompletedeventattributes
- name: DecisionTaskScheduledEventAttributes
  property_count: 3
  slug: amazon-swf-decisiontaskscheduledeventattributes
- name: DecisionTaskStartedEventAttributes
  property_count: 2
  slug: amazon-swf-decisiontaskstartedeventattributes
- name: DecisionTaskTimedOutEventAttributes
  property_count: 3
  slug: amazon-swf-decisiontasktimedouteventattributes
- name: DecisionTaskTimeoutType
  property_count: 0
  slug: amazon-swf-decisiontasktimeouttype
- name: DecisionType
  property_count: 0
  slug: amazon-swf-decisiontype
- name: DefaultUndefinedFault
  property_count: 0
  slug: amazon-swf-defaultundefinedfault
- name: DeprecateActivityTypeInput
  property_count: 2
  slug: amazon-swf-deprecateactivitytypeinput
- name: DeprecateDomainInput
  property_count: 1
  slug: amazon-swf-deprecatedomaininput
- name: DeprecateWorkflowTypeInput
  property_count: 2
  slug: amazon-swf-deprecateworkflowtypeinput
- name: DescribeActivityTypeInput
  property_count: 2
  slug: amazon-swf-describeactivitytypeinput
- name: DescribeDomainInput
  property_count: 1
  slug: amazon-swf-describedomaininput
- name: DescribeWorkflowExecutionInput
  property_count: 2
  slug: amazon-swf-describeworkflowexecutioninput
- name: DescribeWorkflowTypeInput
  property_count: 2
  slug: amazon-swf-describeworkflowtypeinput
- name: Description
  property_count: 0
  slug: amazon-swf-description
- name: DomainAlreadyExistsFault
  property_count: 0
  slug: amazon-swf-domainalreadyexistsfault
- name: DomainConfiguration
  property_count: 1
  slug: amazon-swf-domainconfiguration
- name: DomainDeprecatedFault
  property_count: 0
  slug: amazon-swf-domaindeprecatedfault
- name: DomainDetail
  property_count: 2
  slug: amazon-swf-domaindetail
- name: DomainInfo
  property_count: 4
  slug: amazon-swf-domaininfo
- name: DomainInfoList
  property_count: 0
  slug: amazon-swf-domaininfolist
- name: DomainInfos
  property_count: 2
  slug: amazon-swf-domaininfos
- name: DomainName
  property_count: 0
  slug: amazon-swf-domainname
- name: DurationInDays
  property_count: 0
  slug: amazon-swf-durationindays
- name: DurationInSeconds
  property_count: 0
  slug: amazon-swf-durationinseconds
- name: DurationInSecondsOptional
  property_count: 0
  slug: amazon-swf-durationinsecondsoptional
- name: EventId
  property_count: 0
  slug: amazon-swf-eventid
- name: EventType
  property_count: 0
  slug: amazon-swf-eventtype
- name: ExecutionStatus
  property_count: 0
  slug: amazon-swf-executionstatus
- name: ExecutionTimeFilter
  property_count: 2
  slug: amazon-swf-executiontimefilter
- name: ExternalWorkflowExecutionCancelRequestedEventAttributes
  property_count: 2
  slug: amazon-swf-externalworkflowexecutioncancelrequestedeventattributes
- name: ExternalWorkflowExecutionSignaledEventAttributes
  property_count: 2
  slug: amazon-swf-externalworkflowexecutionsignaledeventattributes
- name: FailureReason
  property_count: 0
  slug: amazon-swf-failurereason
- name: FailWorkflowExecutionDecisionAttributes
  property_count: 2
  slug: amazon-swf-failworkflowexecutiondecisionattributes
- name: FailWorkflowExecutionFailedCause
  property_count: 0
  slug: amazon-swf-failworkflowexecutionfailedcause
- name: FailWorkflowExecutionFailedEventAttributes
  property_count: 2
  slug: amazon-swf-failworkflowexecutionfailedeventattributes
- name: FunctionId
  property_count: 0
  slug: amazon-swf-functionid
- name: FunctionInput
  property_count: 0
  slug: amazon-swf-functioninput
- name: FunctionName
  property_count: 0
  slug: amazon-swf-functionname
- name: GetWorkflowExecutionHistoryInput
  property_count: 5
  slug: amazon-swf-getworkflowexecutionhistoryinput
- name: History
  property_count: 2
  slug: amazon-swf-history
- name: HistoryEvent
  property_count: 57
  slug: amazon-swf-historyevent
- name: HistoryEventList
  property_count: 0
  slug: amazon-swf-historyeventlist
- name: Identity
  property_count: 0
  slug: amazon-swf-identity
- name: LambdaFunctionCompletedEventAttributes
  property_count: 3
  slug: amazon-swf-lambdafunctioncompletedeventattributes
- name: LambdaFunctionFailedEventAttributes
  property_count: 4
  slug: amazon-swf-lambdafunctionfailedeventattributes
- name: LambdaFunctionScheduledEventAttributes
  property_count: 6
  slug: amazon-swf-lambdafunctionscheduledeventattributes
- name: LambdaFunctionStartedEventAttributes
  property_count: 1
  slug: amazon-swf-lambdafunctionstartedeventattributes
- name: LambdaFunctionTimedOutEventAttributes
  property_count: 3
  slug: amazon-swf-lambdafunctiontimedouteventattributes
- name: LambdaFunctionTimeoutType
  property_count: 0
  slug: amazon-swf-lambdafunctiontimeouttype
- name: LimitedData
  property_count: 0
  slug: amazon-swf-limiteddata
- name: LimitExceededFault
  property_count: 0
  slug: amazon-swf-limitexceededfault
- name: ListClosedWorkflowExecutionsInput
  property_count: 10
  slug: amazon-swf-list-closed-workflow-executions-input
- name: ListActivityTypesInput
  property_count: 6
  slug: amazon-swf-listactivitytypesinput
- name: ListClosedWorkflowExecutionsInput
  property_count: 10
  slug: amazon-swf-listclosedworkflowexecutionsinput
- name: ListDomainsInput
  property_count: 4
  slug: amazon-swf-listdomainsinput
- name: ListOpenWorkflowExecutionsInput
  property_count: 8
  slug: amazon-swf-listopenworkflowexecutionsinput
- name: ListTagsForResourceInput
  property_count: 1
  slug: amazon-swf-listtagsforresourceinput
- name: ListTagsForResourceOutput
  property_count: 1
  slug: amazon-swf-listtagsforresourceoutput
- name: ListWorkflowTypesInput
  property_count: 6
  slug: amazon-swf-listworkflowtypesinput
- name: MarkerName
  property_count: 0
  slug: amazon-swf-markername
- name: MarkerRecordedEventAttributes
  property_count: 3
  slug: amazon-swf-markerrecordedeventattributes
- name: Name
  property_count: 0
  slug: amazon-swf-name
- name: OpenDecisionTasksCount
  property_count: 0
  slug: amazon-swf-opendecisiontaskscount
- name: OperationNotPermittedFault
  property_count: 0
  slug: amazon-swf-operationnotpermittedfault
- name: PageSize
  property_count: 0
  slug: amazon-swf-pagesize
- name: PageToken
  property_count: 0
  slug: amazon-swf-pagetoken
- name: PendingTaskCount
  property_count: 2
  slug: amazon-swf-pendingtaskcount
- name: PollForDecisionTaskInput
  property_count: 7
  slug: amazon-swf-poll-for-decision-task-input
- name: PollForActivityTaskInput
  property_count: 3
  slug: amazon-swf-pollforactivitytaskinput
- name: PollForDecisionTaskInput
  property_count: 7
  slug: amazon-swf-pollfordecisiontaskinput
- name: RecordActivityTaskHeartbeatInput
  property_count: 2
  slug: amazon-swf-recordactivitytaskheartbeatinput
- name: RecordMarkerDecisionAttributes
  property_count: 2
  slug: amazon-swf-recordmarkerdecisionattributes
- name: RecordMarkerFailedCause
  property_count: 0
  slug: amazon-swf-recordmarkerfailedcause
- name: RecordMarkerFailedEventAttributes
  property_count: 3
  slug: amazon-swf-recordmarkerfailedeventattributes
- name: RegisterActivityTypeInput
  property_count: 10
  slug: amazon-swf-register-activity-type-input
- name: RegisterWorkflowTypeInput
  property_count: 10
  slug: amazon-swf-register-workflow-type-input
- name: RegisterActivityTypeInput
  property_count: 10
  slug: amazon-swf-registeractivitytypeinput
- name: RegisterDomainInput
  property_count: 4
  slug: amazon-swf-registerdomaininput
- name: RegisterWorkflowTypeInput
  property_count: 10
  slug: amazon-swf-registerworkflowtypeinput
- name: RegistrationStatus
  property_count: 0
  slug: amazon-swf-registrationstatus
- name: RequestCancelActivityTaskDecisionAttributes
  property_count: 1
  slug: amazon-swf-requestcancelactivitytaskdecisionattributes
- name: RequestCancelActivityTaskFailedCause
  property_count: 0
  slug: amazon-swf-requestcancelactivitytaskfailedcause
- name: RequestCancelActivityTaskFailedEventAttributes
  property_count: 3
  slug: amazon-swf-requestcancelactivitytaskfailedeventattributes
- name: RequestCancelExternalWorkflowExecutionDecisionAttributes
  property_count: 3
  slug: amazon-swf-requestcancelexternalworkflowexecutiondecisionattributes
- name: RequestCancelExternalWorkflowExecutionFailedCause
  property_count: 0
  slug: amazon-swf-requestcancelexternalworkflowexecutionfailedcause
- name: RequestCancelExternalWorkflowExecutionFailedEventAttributes
  property_count: 6
  slug: amazon-swf-requestcancelexternalworkflowexecutionfailedeventattributes
- name: RequestCancelExternalWorkflowExecutionInitiatedEventAttributes
  property_count: 4
  slug: amazon-swf-requestcancelexternalworkflowexecutioninitiatedeventattributes
- name: RequestCancelWorkflowExecutionInput
  property_count: 3
  slug: amazon-swf-requestcancelworkflowexecutioninput
- name: ResourceTag
  property_count: 2
  slug: amazon-swf-resourcetag
- name: ResourceTagKey
  property_count: 0
  slug: amazon-swf-resourcetagkey
- name: ResourceTagKeyList
  property_count: 0
  slug: amazon-swf-resourcetagkeylist
- name: ResourceTagList
  property_count: 0
  slug: amazon-swf-resourcetaglist
- name: ResourceTagValue
  property_count: 0
  slug: amazon-swf-resourcetagvalue
- name: RespondDecisionTaskCompletedInput
  property_count: 5
  slug: amazon-swf-respond-decision-task-completed-input
- name: RespondActivityTaskCanceledInput
  property_count: 2
  slug: amazon-swf-respondactivitytaskcanceledinput
- name: RespondActivityTaskCompletedInput
  property_count: 2
  slug: amazon-swf-respondactivitytaskcompletedinput
- name: RespondActivityTaskFailedInput
  property_count: 3
  slug: amazon-swf-respondactivitytaskfailedinput
- name: RespondDecisionTaskCompletedInput
  property_count: 3
  slug: amazon-swf-responddecisiontaskcompletedinput
- name: ReverseOrder
  property_count: 0
  slug: amazon-swf-reverseorder
- name: Run
  property_count: 1
  slug: amazon-swf-run
- name: ScheduleActivityTaskDecisionAttributes
  property_count: 10
  slug: amazon-swf-scheduleactivitytaskdecisionattributes
- name: ScheduleActivityTaskFailedCause
  property_count: 0
  slug: amazon-swf-scheduleactivitytaskfailedcause
- name: ScheduleActivityTaskFailedEventAttributes
  property_count: 4
  slug: amazon-swf-scheduleactivitytaskfailedeventattributes
- name: ScheduleLambdaFunctionDecisionAttributes
  property_count: 5
  slug: amazon-swf-schedulelambdafunctiondecisionattributes
- name: ScheduleLambdaFunctionFailedCause
  property_count: 0
  slug: amazon-swf-schedulelambdafunctionfailedcause
- name: ScheduleLambdaFunctionFailedEventAttributes
  property_count: 4
  slug: amazon-swf-schedulelambdafunctionfailedeventattributes
- name: SignalWorkflowExecutionInput
  property_count: 5
  slug: amazon-swf-signal-workflow-execution-input
- name: SignalExternalWorkflowExecutionDecisionAttributes
  property_count: 5
  slug: amazon-swf-signalexternalworkflowexecutiondecisionattributes
- name: SignalExternalWorkflowExecutionFailedCause
  property_count: 0
  slug: amazon-swf-signalexternalworkflowexecutionfailedcause
- name: SignalExternalWorkflowExecutionFailedEventAttributes
  property_count: 6
  slug: amazon-swf-signalexternalworkflowexecutionfailedeventattributes
- name: SignalExternalWorkflowExecutionInitiatedEventAttributes
  property_count: 6
  slug: amazon-swf-signalexternalworkflowexecutioninitiatedeventattributes
- name: SignalName
  property_count: 0
  slug: amazon-swf-signalname
- name: SignalWorkflowExecutionInput
  property_count: 5
  slug: amazon-swf-signalworkflowexecutioninput
- name: StartWorkflowExecutionInput
  property_count: 11
  slug: amazon-swf-start-workflow-execution-input
- name: StartAtPreviousStartedEvent
  property_count: 0
  slug: amazon-swf-startatpreviousstartedevent
- name: StartChildWorkflowExecutionDecisionAttributes
  property_count: 11
  slug: amazon-swf-startchildworkflowexecutiondecisionattributes
- name: StartChildWorkflowExecutionFailedCause
  property_count: 0
  slug: amazon-swf-startchildworkflowexecutionfailedcause
- name: StartChildWorkflowExecutionFailedEventAttributes
  property_count: 6
  slug: amazon-swf-startchildworkflowexecutionfailedeventattributes
- name: StartChildWorkflowExecutionInitiatedEventAttributes
  property_count: 12
  slug: amazon-swf-startchildworkflowexecutioninitiatedeventattributes
- name: StartLambdaFunctionFailedCause
  property_count: 0
  slug: amazon-swf-startlambdafunctionfailedcause
- name: StartLambdaFunctionFailedEventAttributes
  property_count: 3
  slug: amazon-swf-startlambdafunctionfailedeventattributes
- name: StartTimerDecisionAttributes
  property_count: 3
  slug: amazon-swf-starttimerdecisionattributes
- name: StartTimerFailedCause
  property_count: 0
  slug: amazon-swf-starttimerfailedcause
- name: StartTimerFailedEventAttributes
  property_count: 3
  slug: amazon-swf-starttimerfailedeventattributes
- name: StartWorkflowExecutionInput
  property_count: 11
  slug: amazon-swf-startworkflowexecutioninput
- name: Tag
  property_count: 0
  slug: amazon-swf-tag
- name: TagFilter
  property_count: 1
  slug: amazon-swf-tagfilter
- name: TagList
  property_count: 0
  slug: amazon-swf-taglist
- name: TagResourceInput
  property_count: 2
  slug: amazon-swf-tagresourceinput
- name: TaskList
  property_count: 1
  slug: amazon-swf-tasklist
- name: TaskPriority
  property_count: 0
  slug: amazon-swf-taskpriority
- name: TaskToken
  property_count: 0
  slug: amazon-swf-tasktoken
- name: TerminateWorkflowExecutionInput
  property_count: 6
  slug: amazon-swf-terminate-workflow-execution-input
- name: TerminateReason
  property_count: 0
  slug: amazon-swf-terminatereason
- name: TerminateWorkflowExecutionInput
  property_count: 6
  slug: amazon-swf-terminateworkflowexecutioninput
- name: TimerCanceledEventAttributes
  property_count: 3
  slug: amazon-swf-timercanceledeventattributes
- name: TimerFiredEventAttributes
  property_count: 2
  slug: amazon-swf-timerfiredeventattributes
- name: TimerId
  property_count: 0
  slug: amazon-swf-timerid
- name: TimerStartedEventAttributes
  property_count: 4
  slug: amazon-swf-timerstartedeventattributes
- name: Timestamp
  property_count: 0
  slug: amazon-swf-timestamp
- name: TooManyTagsFault
  property_count: 0
  slug: amazon-swf-toomanytagsfault
- name: Truncated
  property_count: 0
  slug: amazon-swf-truncated
- name: TypeAlreadyExistsFault
  property_count: 0
  slug: amazon-swf-typealreadyexistsfault
- name: TypeDeprecatedFault
  property_count: 0
  slug: amazon-swf-typedeprecatedfault
- name: UndeprecateActivityTypeInput
  property_count: 2
  slug: amazon-swf-undeprecateactivitytypeinput
- name: UndeprecateDomainInput
  property_count: 1
  slug: amazon-swf-undeprecatedomaininput
- name: UndeprecateWorkflowTypeInput
  property_count: 2
  slug: amazon-swf-undeprecateworkflowtypeinput
- name: UnknownResourceFault
  property_count: 0
  slug: amazon-swf-unknownresourcefault
- name: UntagResourceInput
  property_count: 2
  slug: amazon-swf-untagresourceinput
- name: Version
  property_count: 0
  slug: amazon-swf-version
- name: VersionOptional
  property_count: 0
  slug: amazon-swf-versionoptional
- name: WorkflowExecution
  property_count: 2
  slug: amazon-swf-workflowexecution
- name: WorkflowExecutionAlreadyStartedFault
  property_count: 0
  slug: amazon-swf-workflowexecutionalreadystartedfault
- name: WorkflowExecutionCanceledEventAttributes
  property_count: 2
  slug: amazon-swf-workflowexecutioncanceledeventattributes
- name: WorkflowExecutionCancelRequestedCause
  property_count: 0
  slug: amazon-swf-workflowexecutioncancelrequestedcause
- name: WorkflowExecutionCancelRequestedEventAttributes
  property_count: 3
  slug: amazon-swf-workflowexecutioncancelrequestedeventattributes
- name: WorkflowExecutionCompletedEventAttributes
  property_count: 2
  slug: amazon-swf-workflowexecutioncompletedeventattributes
- name: WorkflowExecutionConfiguration
  property_count: 6
  slug: amazon-swf-workflowexecutionconfiguration
- name: WorkflowExecutionContinuedAsNewEventAttributes
  property_count: 11
  slug: amazon-swf-workflowexecutioncontinuedasneweventattributes
- name: WorkflowExecutionCount
  property_count: 2
  slug: amazon-swf-workflowexecutioncount
- name: WorkflowExecutionDetail
  property_count: 5
  slug: amazon-swf-workflowexecutiondetail
- name: WorkflowExecutionFailedEventAttributes
  property_count: 3
  slug: amazon-swf-workflowexecutionfailedeventattributes
- name: WorkflowExecutionFilter
  property_count: 1
  slug: amazon-swf-workflowexecutionfilter
- name: WorkflowExecutionInfo
  property_count: 9
  slug: amazon-swf-workflowexecutioninfo
- name: WorkflowExecutionInfoList
  property_count: 0
  slug: amazon-swf-workflowexecutioninfolist
- name: WorkflowExecutionInfos
  property_count: 2
  slug: amazon-swf-workflowexecutioninfos
- name: WorkflowExecutionOpenCounts
  property_count: 5
  slug: amazon-swf-workflowexecutionopencounts
- name: WorkflowExecutionSignaledEventAttributes
  property_count: 4
  slug: amazon-swf-workflowexecutionsignaledeventattributes
- name: WorkflowExecutionStartedEventAttributes
  property_count: 12
  slug: amazon-swf-workflowexecutionstartedeventattributes
- name: WorkflowExecutionTerminatedCause
  property_count: 0
  slug: amazon-swf-workflowexecutionterminatedcause
- name: WorkflowExecutionTerminatedEventAttributes
  property_count: 4
  slug: amazon-swf-workflowexecutionterminatedeventattributes
- name: WorkflowExecutionTimedOutEventAttributes
  property_count: 2
  slug: amazon-swf-workflowexecutiontimedouteventattributes
- name: WorkflowExecutionTimeoutType
  property_count: 0
  slug: amazon-swf-workflowexecutiontimeouttype
- name: WorkflowId
  property_count: 0
  slug: amazon-swf-workflowid
- name: WorkflowRunId
  property_count: 0
  slug: amazon-swf-workflowrunid
- name: WorkflowRunIdOptional
  property_count: 0
  slug: amazon-swf-workflowrunidoptional
- name: WorkflowType
  property_count: 2
  slug: amazon-swf-workflowtype
- name: WorkflowTypeConfiguration
  property_count: 6
  slug: amazon-swf-workflowtypeconfiguration
- name: WorkflowTypeDetail
  property_count: 2
  slug: amazon-swf-workflowtypedetail
- name: WorkflowTypeFilter
  property_count: 2
  slug: amazon-swf-workflowtypefilter
- name: WorkflowTypeInfo
  property_count: 5
  slug: amazon-swf-workflowtypeinfo
- name: WorkflowTypeInfoList
  property_count: 0
  slug: amazon-swf-workflowtypeinfolist
- name: WorkflowTypeInfos
  property_count: 2
  slug: amazon-swf-workflowtypeinfos
json_structures:
- name: Amazon Simple Workflow Service Activityid Structure
  property_count: 0
  slug: amazon-swf-activityid-structure
- name: Amazon Simple Workflow Service Activitytask Structure
  property_count: 0
  slug: amazon-swf-activitytask-structure
- name: Amazon Simple Workflow Service Activitytaskcanceledeventattributes Structure
  property_count: 0
  slug: amazon-swf-activitytaskcanceledeventattributes-structure
- name: Amazon Simple Workflow Service Activitytaskcancelrequestedeventattributes Structure
  property_count: 0
  slug: amazon-swf-activitytaskcancelrequestedeventattributes-structure
- name: Amazon Simple Workflow Service Activitytaskcompletedeventattributes Structure
  property_count: 0
  slug: amazon-swf-activitytaskcompletedeventattributes-structure
- name: Amazon Simple Workflow Service Activitytaskfailedeventattributes Structure
  property_count: 0
  slug: amazon-swf-activitytaskfailedeventattributes-structure
- name: Amazon Simple Workflow Service Activitytaskscheduledeventattributes Structure
  property_count: 0
  slug: amazon-swf-activitytaskscheduledeventattributes-structure
- name: Amazon Simple Workflow Service Activitytaskstartedeventattributes Structure
  property_count: 0
  slug: amazon-swf-activitytaskstartedeventattributes-structure
- name: Amazon Simple Workflow Service Activitytaskstatus Structure
  property_count: 0
  slug: amazon-swf-activitytaskstatus-structure
- name: Amazon Simple Workflow Service Activitytasktimedouteventattributes Structure
  property_count: 0
  slug: amazon-swf-activitytasktimedouteventattributes-structure
- name: Amazon Simple Workflow Service Activitytasktimeouttype Structure
  property_count: 0
  slug: amazon-swf-activitytasktimeouttype-structure
- name: Amazon Simple Workflow Service Activitytype Structure
  property_count: 0
  slug: amazon-swf-activitytype-structure
- name: Amazon Simple Workflow Service Activitytypeconfiguration Structure
  property_count: 0
  slug: amazon-swf-activitytypeconfiguration-structure
- name: Amazon Simple Workflow Service Activitytypedetail Structure
  property_count: 0
  slug: amazon-swf-activitytypedetail-structure
- name: Amazon Simple Workflow Service Activitytypeinfo Structure
  property_count: 0
  slug: amazon-swf-activitytypeinfo-structure
- name: Amazon Simple Workflow Service Activitytypeinfolist Structure
  property_count: 0
  slug: amazon-swf-activitytypeinfolist-structure
- name: Amazon Simple Workflow Service Activitytypeinfos Structure
  property_count: 0
  slug: amazon-swf-activitytypeinfos-structure
- name: Amazon Simple Workflow Service Arn Structure
  property_count: 0
  slug: amazon-swf-arn-structure
- name: Amazon Simple Workflow Service Canceled Structure
  property_count: 0
  slug: amazon-swf-canceled-structure
- name: Amazon Simple Workflow Service Canceltimerdecisionattributes Structure
  property_count: 0
  slug: amazon-swf-canceltimerdecisionattributes-structure
- name: Amazon Simple Workflow Service Canceltimerfailedcause Structure
  property_count: 0
  slug: amazon-swf-canceltimerfailedcause-structure
- name: Amazon Simple Workflow Service Canceltimerfailedeventattributes Structure
  property_count: 0
  slug: amazon-swf-canceltimerfailedeventattributes-structure
- name: Amazon Simple Workflow Service Cancelworkflowexecutiondecisionattributes Structure
  property_count: 0
  slug: amazon-swf-cancelworkflowexecutiondecisionattributes-structure
- name: Amazon Simple Workflow Service Cancelworkflowexecutionfailedcause Structure
  property_count: 0
  slug: amazon-swf-cancelworkflowexecutionfailedcause-structure
- name: Amazon Simple Workflow Service Cancelworkflowexecutionfailedeventattributes Structure
  property_count: 0
  slug: amazon-swf-cancelworkflowexecutionfailedeventattributes-structure
- name: Amazon Simple Workflow Service Causemessage Structure
  property_count: 0
  slug: amazon-swf-causemessage-structure
- name: Amazon Simple Workflow Service Childpolicy Structure
  property_count: 0
  slug: amazon-swf-childpolicy-structure
- name: Amazon Simple Workflow Service Childworkflowexecutioncanceledeventattributes Structure
  property_count: 0
  slug: amazon-swf-childworkflowexecutioncanceledeventattributes-structure
- name: Amazon Simple Workflow Service Childworkflowexecutioncompletedeventattributes Structure
  property_count: 0
  slug: amazon-swf-childworkflowexecutioncompletedeventattributes-structure
- name: Amazon Simple Workflow Service Childworkflowexecutionfailedeventattributes Structure
  property_count: 0
  slug: amazon-swf-childworkflowexecutionfailedeventattributes-structure
- name: Amazon Simple Workflow Service Childworkflowexecutionstartedeventattributes Structure
  property_count: 0
  slug: amazon-swf-childworkflowexecutionstartedeventattributes-structure
- name: Amazon Simple Workflow Service Childworkflowexecutionterminatedeventattributes Structure
  property_count: 0
  slug: amazon-swf-childworkflowexecutionterminatedeventattributes-structure
- name: Amazon Simple Workflow Service Childworkflowexecutiontimedouteventattributes Structure
  property_count: 0
  slug: amazon-swf-childworkflowexecutiontimedouteventattributes-structure
- name: Amazon Simple Workflow Service Closestatus Structure
  property_count: 0
  slug: amazon-swf-closestatus-structure
- name: Amazon Simple Workflow Service Closestatusfilter Structure
  property_count: 0
  slug: amazon-swf-closestatusfilter-structure
- name: Amazon Simple Workflow Service Completeworkflowexecutiondecisionattributes Structure
  property_count: 0
  slug: amazon-swf-completeworkflowexecutiondecisionattributes-structure
- name: Amazon Simple Workflow Service Completeworkflowexecutionfailedcause Structure
  property_count: 0
  slug: amazon-swf-completeworkflowexecutionfailedcause-structure
- name: Amazon Simple Workflow Service Completeworkflowexecutionfailedeventattributes Structure
  property_count: 0
  slug: amazon-swf-completeworkflowexecutionfailedeventattributes-structure
- name: Amazon Simple Workflow Service Continueasnewworkflowexecutiondecisionattributes Structure
  property_count: 0
  slug: amazon-swf-continueasnewworkflowexecutiondecisionattributes-structure
- name: Amazon Simple Workflow Service Continueasnewworkflowexecutionfailedcause Structure
  property_count: 0
  slug: amazon-swf-continueasnewworkflowexecutionfailedcause-structure
- name: Amazon Simple Workflow Service Continueasnewworkflowexecutionfailedeventattributes Structure
  property_count: 0
  slug: amazon-swf-continueasnewworkflowexecutionfailedeventattributes-structure
- name: Amazon Simple Workflow Service Count Structure
  property_count: 0
  slug: amazon-swf-count-structure
- name: Amazon Simple Workflow Service Countclosedworkflowexecutionsinput Structure
  property_count: 0
  slug: amazon-swf-countclosedworkflowexecutionsinput-structure
- name: Amazon Simple Workflow Service Countopenworkflowexecutionsinput Structure
  property_count: 0
  slug: amazon-swf-countopenworkflowexecutionsinput-structure
- name: Amazon Simple Workflow Service Countpendingactivitytasksinput Structure
  property_count: 0
  slug: amazon-swf-countpendingactivitytasksinput-structure
- name: Amazon Simple Workflow Service Countpendingdecisiontasksinput Structure
  property_count: 0
  slug: amazon-swf-countpendingdecisiontasksinput-structure
- name: Amazon Simple Workflow Service Data Structure
  property_count: 0
  slug: amazon-swf-data-structure
- name: Amazon Simple Workflow Service Decision Structure
  property_count: 0
  slug: amazon-swf-decision-structure
- name: Amazon Simple Workflow Service Decisionlist Structure
  property_count: 0
  slug: amazon-swf-decisionlist-structure
- name: Amazon Simple Workflow Service Decisiontask Structure
  property_count: 0
  slug: amazon-swf-decisiontask-structure
- name: Amazon Simple Workflow Service Decisiontaskcompletedeventattributes Structure
  property_count: 0
  slug: amazon-swf-decisiontaskcompletedeventattributes-structure
- name: Amazon Simple Workflow Service Decisiontaskscheduledeventattributes Structure
  property_count: 0
  slug: amazon-swf-decisiontaskscheduledeventattributes-structure
- name: Amazon Simple Workflow Service Decisiontaskstartedeventattributes Structure
  property_count: 0
  slug: amazon-swf-decisiontaskstartedeventattributes-structure
- name: Amazon Simple Workflow Service Decisiontasktimedouteventattributes Structure
  property_count: 0
  slug: amazon-swf-decisiontasktimedouteventattributes-structure
- name: Amazon Simple Workflow Service Decisiontasktimeouttype Structure
  property_count: 0
  slug: amazon-swf-decisiontasktimeouttype-structure
- name: Amazon Simple Workflow Service Decisiontype Structure
  property_count: 0
  slug: amazon-swf-decisiontype-structure
- name: Amazon Simple Workflow Service Defaultundefinedfault Structure
  property_count: 0
  slug: amazon-swf-defaultundefinedfault-structure
- name: Amazon Simple Workflow Service Deprecateactivitytypeinput Structure
  property_count: 0
  slug: amazon-swf-deprecateactivitytypeinput-structure
- name: Amazon Simple Workflow Service Deprecatedomaininput Structure
  property_count: 0
  slug: amazon-swf-deprecatedomaininput-structure
- name: Amazon Simple Workflow Service Deprecateworkflowtypeinput Structure
  property_count: 0
  slug: amazon-swf-deprecateworkflowtypeinput-structure
- name: Amazon Simple Workflow Service Describeactivitytypeinput Structure
  property_count: 0
  slug: amazon-swf-describeactivitytypeinput-structure
- name: Amazon Simple Workflow Service Describedomaininput Structure
  property_count: 0
  slug: amazon-swf-describedomaininput-structure
- name: Amazon Simple Workflow Service Describeworkflowexecutioninput Structure
  property_count: 0
  slug: amazon-swf-describeworkflowexecutioninput-structure
- name: Amazon Simple Workflow Service Describeworkflowtypeinput Structure
  property_count: 0
  slug: amazon-swf-describeworkflowtypeinput-structure
- name: Amazon Simple Workflow Service Description Structure
  property_count: 0
  slug: amazon-swf-description-structure
- name: Amazon Simple Workflow Service Domainalreadyexistsfault Structure
  property_count: 0
  slug: amazon-swf-domainalreadyexistsfault-structure
- name: Amazon Simple Workflow Service Domainconfiguration Structure
  property_count: 0
  slug: amazon-swf-domainconfiguration-structure
- name: Amazon Simple Workflow Service Domaindeprecatedfault Structure
  property_count: 0
  slug: amazon-swf-domaindeprecatedfault-structure
- name: Amazon Simple Workflow Service Domaindetail Structure
  property_count: 0
  slug: amazon-swf-domaindetail-structure
- name: Amazon Simple Workflow Service Domaininfo Structure
  property_count: 0
  slug: amazon-swf-domaininfo-structure
- name: Amazon Simple Workflow Service Domaininfolist Structure
  property_count: 0
  slug: amazon-swf-domaininfolist-structure
- name: Amazon Simple Workflow Service Domaininfos Structure
  property_count: 0
  slug: amazon-swf-domaininfos-structure
- name: Amazon Simple Workflow Service Domainname Structure
  property_count: 0
  slug: amazon-swf-domainname-structure
- name: Amazon Simple Workflow Service Durationindays Structure
  property_count: 0
  slug: amazon-swf-durationindays-structure
- name: Amazon Simple Workflow Service Durationinseconds Structure
  property_count: 0
  slug: amazon-swf-durationinseconds-structure
- name: Amazon Simple Workflow Service Durationinsecondsoptional Structure
  property_count: 0
  slug: amazon-swf-durationinsecondsoptional-structure
- name: Amazon Simple Workflow Service Eventid Structure
  property_count: 0
  slug: amazon-swf-eventid-structure
- name: Amazon Simple Workflow Service Eventtype Structure
  property_count: 0
  slug: amazon-swf-eventtype-structure
- name: Amazon Simple Workflow Service Executionstatus Structure
  property_count: 0
  slug: amazon-swf-executionstatus-structure
- name: Amazon Simple Workflow Service Executiontimefilter Structure
  property_count: 0
  slug: amazon-swf-executiontimefilter-structure
- name: Amazon Simple Workflow Service Externalworkflowexecutioncancelrequestedeventattributes Structure
  property_count: 0
  slug: amazon-swf-externalworkflowexecutioncancelrequestedeventattributes-structure
- name: Amazon Simple Workflow Service Externalworkflowexecutionsignaledeventattributes Structure
  property_count: 0
  slug: amazon-swf-externalworkflowexecutionsignaledeventattributes-structure
- name: Amazon Simple Workflow Service Failurereason Structure
  property_count: 0
  slug: amazon-swf-failurereason-structure
- name: Amazon Simple Workflow Service Failworkflowexecutiondecisionattributes Structure
  property_count: 0
  slug: amazon-swf-failworkflowexecutiondecisionattributes-structure
- name: Amazon Simple Workflow Service Failworkflowexecutionfailedcause Structure
  property_count: 0
  slug: amazon-swf-failworkflowexecutionfailedcause-structure
- name: Amazon Simple Workflow Service Failworkflowexecutionfailedeventattributes Structure
  property_count: 0
  slug: amazon-swf-failworkflowexecutionfailedeventattributes-structure
- name: Amazon Simple Workflow Service Functionid Structure
  property_count: 0
  slug: amazon-swf-functionid-structure
- name: Amazon Simple Workflow Service Functioninput Structure
  property_count: 0
  slug: amazon-swf-functioninput-structure
- name: Amazon Simple Workflow Service Functionname Structure
  property_count: 0
  slug: amazon-swf-functionname-structure
- name: Amazon Simple Workflow Service Getworkflowexecutionhistoryinput Structure
  property_count: 0
  slug: amazon-swf-getworkflowexecutionhistoryinput-structure
- name: Amazon Simple Workflow Service History Structure
  property_count: 0
  slug: amazon-swf-history-structure
- name: Amazon Simple Workflow Service Historyevent Structure
  property_count: 0
  slug: amazon-swf-historyevent-structure
- name: Amazon Simple Workflow Service Historyeventlist Structure
  property_count: 0
  slug: amazon-swf-historyeventlist-structure
- name: Amazon Simple Workflow Service Identity Structure
  property_count: 0
  slug: amazon-swf-identity-structure
- name: Amazon Simple Workflow Service Lambdafunctioncompletedeventattributes Structure
  property_count: 0
  slug: amazon-swf-lambdafunctioncompletedeventattributes-structure
- name: Amazon Simple Workflow Service Lambdafunctionfailedeventattributes Structure
  property_count: 0
  slug: amazon-swf-lambdafunctionfailedeventattributes-structure
- name: Amazon Simple Workflow Service Lambdafunctionscheduledeventattributes Structure
  property_count: 0
  slug: amazon-swf-lambdafunctionscheduledeventattributes-structure
- name: Amazon Simple Workflow Service Lambdafunctionstartedeventattributes Structure
  property_count: 0
  slug: amazon-swf-lambdafunctionstartedeventattributes-structure
- name: Amazon Simple Workflow Service Lambdafunctiontimedouteventattributes Structure
  property_count: 0
  slug: amazon-swf-lambdafunctiontimedouteventattributes-structure
- name: Amazon Simple Workflow Service Lambdafunctiontimeouttype Structure
  property_count: 0
  slug: amazon-swf-lambdafunctiontimeouttype-structure
- name: Amazon Simple Workflow Service Limiteddata Structure
  property_count: 0
  slug: amazon-swf-limiteddata-structure
- name: Amazon Simple Workflow Service Limitexceededfault Structure
  property_count: 0
  slug: amazon-swf-limitexceededfault-structure
- name: Amazon Simple Workflow Service Listactivitytypesinput Structure
  property_count: 0
  slug: amazon-swf-listactivitytypesinput-structure
- name: Amazon Simple Workflow Service Listclosedworkflowexecutionsinput Structure
  property_count: 0
  slug: amazon-swf-listclosedworkflowexecutionsinput-structure
- name: Amazon Simple Workflow Service Listdomainsinput Structure
  property_count: 0
  slug: amazon-swf-listdomainsinput-structure
- name: Amazon Simple Workflow Service Listopenworkflowexecutionsinput Structure
  property_count: 0
  slug: amazon-swf-listopenworkflowexecutionsinput-structure
- name: Amazon Simple Workflow Service Listtagsforresourceinput Structure
  property_count: 0
  slug: amazon-swf-listtagsforresourceinput-structure
- name: Amazon Simple Workflow Service Listtagsforresourceoutput Structure
  property_count: 0
  slug: amazon-swf-listtagsforresourceoutput-structure
- name: Amazon Simple Workflow Service Listworkflowtypesinput Structure
  property_count: 0
  slug: amazon-swf-listworkflowtypesinput-structure
- name: Amazon Simple Workflow Service Markername Structure
  property_count: 0
  slug: amazon-swf-markername-structure
- name: Amazon Simple Workflow Service Markerrecordedeventattributes Structure
  property_count: 0
  slug: amazon-swf-markerrecordedeventattributes-structure
- name: Amazon Simple Workflow Service Name Structure
  property_count: 0
  slug: amazon-swf-name-structure
- name: Amazon Simple Workflow Service Opendecisiontaskscount Structure
  property_count: 0
  slug: amazon-swf-opendecisiontaskscount-structure
- name: Amazon Simple Workflow Service Operationnotpermittedfault Structure
  property_count: 0
  slug: amazon-swf-operationnotpermittedfault-structure
- name: Amazon Simple Workflow Service Pagesize Structure
  property_count: 0
  slug: amazon-swf-pagesize-structure
- name: Amazon Simple Workflow Service Pagetoken Structure
  property_count: 0
  slug: amazon-swf-pagetoken-structure
- name: Amazon Simple Workflow Service Pendingtaskcount Structure
  property_count: 0
  slug: amazon-swf-pendingtaskcount-structure
- name: Amazon Simple Workflow Service Pollforactivitytaskinput Structure
  property_count: 0
  slug: amazon-swf-pollforactivitytaskinput-structure
- name: Amazon Simple Workflow Service Pollfordecisiontaskinput Structure
  property_count: 0
  slug: amazon-swf-pollfordecisiontaskinput-structure
- name: Amazon Simple Workflow Service Recordactivitytaskheartbeatinput Structure
  property_count: 0
  slug: amazon-swf-recordactivitytaskheartbeatinput-structure
- name: Amazon Simple Workflow Service Recordmarkerdecisionattributes Structure
  property_count: 0
  slug: amazon-swf-recordmarkerdecisionattributes-structure
- name: Amazon Simple Workflow Service Recordmarkerfailedcause Structure
  property_count: 0
  slug: amazon-swf-recordmarkerfailedcause-structure
- name: Amazon Simple Workflow Service Recordmarkerfailedeventattributes Structure
  property_count: 0
  slug: amazon-swf-recordmarkerfailedeventattributes-structure
- name: Amazon Simple Workflow Service Registeractivitytypeinput Structure
  property_count: 0
  slug: amazon-swf-registeractivitytypeinput-structure
- name: Amazon Simple Workflow Service Registerdomaininput Structure
  property_count: 0
  slug: amazon-swf-registerdomaininput-structure
- name: Amazon Simple Workflow Service Registerworkflowtypeinput Structure
  property_count: 0
  slug: amazon-swf-registerworkflowtypeinput-structure
- name: Amazon Simple Workflow Service Registrationstatus Structure
  property_count: 0
  slug: amazon-swf-registrationstatus-structure
- name: Amazon Simple Workflow Service Requestcancelactivitytaskdecisionattributes Structure
  property_count: 0
  slug: amazon-swf-requestcancelactivitytaskdecisionattributes-structure
- name: Amazon Simple Workflow Service Requestcancelactivitytaskfailedcause Structure
  property_count: 0
  slug: amazon-swf-requestcancelactivitytaskfailedcause-structure
- name: Amazon Simple Workflow Service Requestcancelactivitytaskfailedeventattributes Structure
  property_count: 0
  slug: amazon-swf-requestcancelactivitytaskfailedeventattributes-structure
- name: Amazon Simple Workflow Service Requestcancelexternalworkflowexecutiondecisionattributes Structure
  property_count: 0
  slug: amazon-swf-requestcancelexternalworkflowexecutiondecisionattributes-structure
- name: Amazon Simple Workflow Service Requestcancelexternalworkflowexecutionfailedcause Structure
  property_count: 0
  slug: amazon-swf-requestcancelexternalworkflowexecutionfailedcause-structure
- name: Amazon Simple Workflow Service Requestcancelexternalworkflowexecutionfailedeventattributes Structure
  property_count: 0
  slug: amazon-swf-requestcancelexternalworkflowexecutionfailedeventattributes-structure
- name: Amazon Simple Workflow Service Requestcancelexternalworkflowexecutioninitiatedeventattributes Structure
  property_count: 0
  slug: amazon-swf-requestcancelexternalworkflowexecutioninitiatedeventattributes-structure
- name: Amazon Simple Workflow Service Requestcancelworkflowexecutioninput Structure
  property_count: 0
  slug: amazon-swf-requestcancelworkflowexecutioninput-structure
- name: Amazon Simple Workflow Service Resourcetag Structure
  property_count: 0
  slug: amazon-swf-resourcetag-structure
- name: Amazon Simple Workflow Service Resourcetagkey Structure
  property_count: 0
  slug: amazon-swf-resourcetagkey-structure
- name: Amazon Simple Workflow Service Resourcetagkeylist Structure
  property_count: 0
  slug: amazon-swf-resourcetagkeylist-structure
- name: Amazon Simple Workflow Service Resourcetaglist Structure
  property_count: 0
  slug: amazon-swf-resourcetaglist-structure
- name: Amazon Simple Workflow Service Resourcetagvalue Structure
  property_count: 0
  slug: amazon-swf-resourcetagvalue-structure
- name: Amazon Simple Workflow Service Respondactivitytaskcanceledinput Structure
  property_count: 0
  slug: amazon-swf-respondactivitytaskcanceledinput-structure
- name: Amazon Simple Workflow Service Respondactivitytaskcompletedinput Structure
  property_count: 0
  slug: amazon-swf-respondactivitytaskcompletedinput-structure
- name: Amazon Simple Workflow Service Respondactivitytaskfailedinput Structure
  property_count: 0
  slug: amazon-swf-respondactivitytaskfailedinput-structure
- name: Amazon Simple Workflow Service Responddecisiontaskcompletedinput Structure
  property_count: 0
  slug: amazon-swf-responddecisiontaskcompletedinput-structure
- name: Amazon Simple Workflow Service Reverseorder Structure
  property_count: 0
  slug: amazon-swf-reverseorder-structure
- name: Amazon Simple Workflow Service Run Structure
  property_count: 0
  slug: amazon-swf-run-structure
- name: Amazon Simple Workflow Service Scheduleactivitytaskdecisionattributes Structure
  property_count: 0
  slug: amazon-swf-scheduleactivitytaskdecisionattributes-structure
- name: Amazon Simple Workflow Service Scheduleactivitytaskfailedcause Structure
  property_count: 0
  slug: amazon-swf-scheduleactivitytaskfailedcause-structure
- name: Amazon Simple Workflow Service Scheduleactivitytaskfailedeventattributes Structure
  property_count: 0
  slug: amazon-swf-scheduleactivitytaskfailedeventattributes-structure
- name: Amazon Simple Workflow Service Schedulelambdafunctiondecisionattributes Structure
  property_count: 0
  slug: amazon-swf-schedulelambdafunctiondecisionattributes-structure
- name: Amazon Simple Workflow Service Schedulelambdafunctionfailedcause Structure
  property_count: 0
  slug: amazon-swf-schedulelambdafunctionfailedcause-structure
- name: Amazon Simple Workflow Service Schedulelambdafunctionfailedeventattributes Structure
  property_count: 0
  slug: amazon-swf-schedulelambdafunctionfailedeventattributes-structure
- name: Amazon Simple Workflow Service Signalexternalworkflowexecutiondecisionattributes Structure
  property_count: 0
  slug: amazon-swf-signalexternalworkflowexecutiondecisionattributes-structure
- name: Amazon Simple Workflow Service Signalexternalworkflowexecutionfailedcause Structure
  property_count: 0
  slug: amazon-swf-signalexternalworkflowexecutionfailedcause-structure
- name: Amazon Simple Workflow Service Signalexternalworkflowexecutionfailedeventattributes Structure
  property_count: 0
  slug: amazon-swf-signalexternalworkflowexecutionfailedeventattributes-structure
- name: Amazon Simple Workflow Service Signalexternalworkflowexecutioninitiatedeventattributes Structure
  property_count: 0
  slug: amazon-swf-signalexternalworkflowexecutioninitiatedeventattributes-structure
- name: Amazon Simple Workflow Service Signalname Structure
  property_count: 0
  slug: amazon-swf-signalname-structure
- name: Amazon Simple Workflow Service Signalworkflowexecutioninput Structure
  property_count: 0
  slug: amazon-swf-signalworkflowexecutioninput-structure
- name: Amazon Simple Workflow Service Startatpreviousstartedevent Structure
  property_count: 0
  slug: amazon-swf-startatpreviousstartedevent-structure
- name: Amazon Simple Workflow Service Startchildworkflowexecutiondecisionattributes Structure
  property_count: 0
  slug: amazon-swf-startchildworkflowexecutiondecisionattributes-structure
- name: Amazon Simple Workflow Service Startchildworkflowexecutionfailedcause Structure
  property_count: 0
  slug: amazon-swf-startchildworkflowexecutionfailedcause-structure
- name: Amazon Simple Workflow Service Startchildworkflowexecutionfailedeventattributes Structure
  property_count: 0
  slug: amazon-swf-startchildworkflowexecutionfailedeventattributes-structure
- name: Amazon Simple Workflow Service Startchildworkflowexecutioninitiatedeventattributes Structure
  property_count: 0
  slug: amazon-swf-startchildworkflowexecutioninitiatedeventattributes-structure
- name: Amazon Simple Workflow Service Startlambdafunctionfailedcause Structure
  property_count: 0
  slug: amazon-swf-startlambdafunctionfailedcause-structure
- name: Amazon Simple Workflow Service Startlambdafunctionfailedeventattributes Structure
  property_count: 0
  slug: amazon-swf-startlambdafunctionfailedeventattributes-structure
- name: Amazon Simple Workflow Service Starttimerdecisionattributes Structure
  property_count: 0
  slug: amazon-swf-starttimerdecisionattributes-structure
- name: Amazon Simple Workflow Service Starttimerfailedcause Structure
  property_count: 0
  slug: amazon-swf-starttimerfailedcause-structure
- name: Amazon Simple Workflow Service Starttimerfailedeventattributes Structure
  property_count: 0
  slug: amazon-swf-starttimerfailedeventattributes-structure
- name: Amazon Simple Workflow Service Startworkflowexecutioninput Structure
  property_count: 0
  slug: amazon-swf-startworkflowexecutioninput-structure
- name: Amazon Simple Workflow Service Tag Structure
  property_count: 0
  slug: amazon-swf-tag-structure
- name: Amazon Simple Workflow Service Tagfilter Structure
  property_count: 0
  slug: amazon-swf-tagfilter-structure
- name: Amazon Simple Workflow Service Taglist Structure
  property_count: 0
  slug: amazon-swf-taglist-structure
- name: Amazon Simple Workflow Service Tagresourceinput Structure
  property_count: 0
  slug: amazon-swf-tagresourceinput-structure
- name: Amazon Simple Workflow Service Tasklist Structure
  property_count: 0
  slug: amazon-swf-tasklist-structure
- name: Amazon Simple Workflow Service Taskpriority Structure
  property_count: 0
  slug: amazon-swf-taskpriority-structure
- name: Amazon Simple Workflow Service Tasktoken Structure
  property_count: 0
  slug: amazon-swf-tasktoken-structure
- name: Amazon Simple Workflow Service Terminatereason Structure
  property_count: 0
  slug: amazon-swf-terminatereason-structure
- name: Amazon Simple Workflow Service Terminateworkflowexecutioninput Structure
  property_count: 0
  slug: amazon-swf-terminateworkflowexecutioninput-structure
- name: Amazon Simple Workflow Service Timercanceledeventattributes Structure
  property_count: 0
  slug: amazon-swf-timercanceledeventattributes-structure
- name: Amazon Simple Workflow Service Timerfiredeventattributes Structure
  property_count: 0
  slug: amazon-swf-timerfiredeventattributes-structure
- name: Amazon Simple Workflow Service Timerid Structure
  property_count: 0
  slug: amazon-swf-timerid-structure
- name: Amazon Simple Workflow Service Timerstartedeventattributes Structure
  property_count: 0
  slug: amazon-swf-timerstartedeventattributes-structure
- name: Amazon Simple Workflow Service Timestamp Structure
  property_count: 0
  slug: amazon-swf-timestamp-structure
- name: Amazon Simple Workflow Service Toomanytagsfault Structure
  property_count: 0
  slug: amazon-swf-toomanytagsfault-structure
- name: Amazon Simple Workflow Service Truncated Structure
  property_count: 0
  slug: amazon-swf-truncated-structure
- name: Amazon Simple Workflow Service Typealreadyexistsfault Structure
  property_count: 0
  slug: amazon-swf-typealreadyexistsfault-structure
- name: Amazon Simple Workflow Service Typedeprecatedfault Structure
  property_count: 0
  slug: amazon-swf-typedeprecatedfault-structure
- name: Amazon Simple Workflow Service Undeprecateactivitytypeinput Structure
  property_count: 0
  slug: amazon-swf-undeprecateactivitytypeinput-structure
- name: Amazon Simple Workflow Service Undeprecatedomaininput Structure
  property_count: 0
  slug: amazon-swf-undeprecatedomaininput-structure
- name: Amazon Simple Workflow Service Undeprecateworkflowtypeinput Structure
  property_count: 0
  slug: amazon-swf-undeprecateworkflowtypeinput-structure
- name: Amazon Simple Workflow Service Unknownresourcefault Structure
  property_count: 0
  slug: amazon-swf-unknownresourcefault-structure
- name: Amazon Simple Workflow Service Untagresourceinput Structure
  property_count: 0
  slug: amazon-swf-untagresourceinput-structure
- name: Amazon Simple Workflow Service Version Structure
  property_count: 0
  slug: amazon-swf-version-structure
- name: Amazon Simple Workflow Service Versionoptional Structure
  property_count: 0
  slug: amazon-swf-versionoptional-structure
- name: Amazon Simple Workflow Service Workflowexecution Structure
  property_count: 0
  slug: amazon-swf-workflowexecution-structure
- name: Amazon Simple Workflow Service Workflowexecutionalreadystartedfault Structure
  property_count: 0
  slug: amazon-swf-workflowexecutionalreadystartedfault-structure
- name: Amazon Simple Workflow Service Workflowexecutioncanceledeventattributes Structure
  property_count: 0
  slug: amazon-swf-workflowexecutioncanceledeventattributes-structure
- name: Amazon Simple Workflow Service Workflowexecutioncancelrequestedcause Structure
  property_count: 0
  slug: amazon-swf-workflowexecutioncancelrequestedcause-structure
- name: Amazon Simple Workflow Service Workflowexecutioncancelrequestedeventattributes Structure
  property_count: 0
  slug: amazon-swf-workflowexecutioncancelrequestedeventattributes-structure
- name: Amazon Simple Workflow Service Workflowexecutioncompletedeventattributes Structure
  property_count: 0
  slug: amazon-swf-workflowexecutioncompletedeventattributes-structure
- name: Amazon Simple Workflow Service Workflowexecutionconfiguration Structure
  property_count: 0
  slug: amazon-swf-workflowexecutionconfiguration-structure
- name: Amazon Simple Workflow Service Workflowexecutioncontinuedasneweventattributes Structure
  property_count: 0
  slug: amazon-swf-workflowexecutioncontinuedasneweventattributes-structure
- name: Amazon Simple Workflow Service Workflowexecutioncount Structure
  property_count: 0
  slug: amazon-swf-workflowexecutioncount-structure
- name: Amazon Simple Workflow Service Workflowexecutiondetail Structure
  property_count: 0
  slug: amazon-swf-workflowexecutiondetail-structure
- name: Amazon Simple Workflow Service Workflowexecutionfailedeventattributes Structure
  property_count: 0
  slug: amazon-swf-workflowexecutionfailedeventattributes-structure
- name: Amazon Simple Workflow Service Workflowexecutionfilter Structure
  property_count: 0
  slug: amazon-swf-workflowexecutionfilter-structure
- name: Amazon Simple Workflow Service Workflowexecutioninfo Structure
  property_count: 0
  slug: amazon-swf-workflowexecutioninfo-structure
- name: Amazon Simple Workflow Service Workflowexecutioninfolist Structure
  property_count: 0
  slug: amazon-swf-workflowexecutioninfolist-structure
- name: Amazon Simple Workflow Service Workflowexecutioninfos Structure
  property_count: 0
  slug: amazon-swf-workflowexecutioninfos-structure
- name: Amazon Simple Workflow Service Workflowexecutionopencounts Structure
  property_count: 0
  slug: amazon-swf-workflowexecutionopencounts-structure
- name: Amazon Simple Workflow Service Workflowexecutionsignaledeventattributes Structure
  property_count: 0
  slug: amazon-swf-workflowexecutionsignaledeventattributes-structure
- name: Amazon Simple Workflow Service Workflowexecutionstartedeventattributes Structure
  property_count: 0
  slug: amazon-swf-workflowexecutionstartedeventattributes-structure
- name: Amazon Simple Workflow Service Workflowexecutionterminatedcause Structure
  property_count: 0
  slug: amazon-swf-workflowexecutionterminatedcause-structure
- name: Amazon Simple Workflow Service Workflowexecutionterminatedeventattributes Structure
  property_count: 0
  slug: amazon-swf-workflowexecutionterminatedeventattributes-structure
- name: Amazon Simple Workflow Service Workflowexecutiontimedouteventattributes Structure
  property_count: 0
  slug: amazon-swf-workflowexecutiontimedouteventattributes-structure
- name: Amazon Simple Workflow Service Workflowexecutiontimeouttype Structure
  property_count: 0
  slug: amazon-swf-workflowexecutiontimeouttype-structure
- name: Amazon Simple Workflow Service Workflowid Structure
  property_count: 0
  slug: amazon-swf-workflowid-structure
- name: Amazon Simple Workflow Service Workflowrunid Structure
  property_count: 0
  slug: amazon-swf-workflowrunid-structure
- name: Amazon Simple Workflow Service Workflowrunidoptional Structure
  property_count: 0
  slug: amazon-swf-workflowrunidoptional-structure
- name: Amazon Simple Workflow Service Workflowtype Structure
  property_count: 0
  slug: amazon-swf-workflowtype-structure
- name: Amazon Simple Workflow Service Workflowtypeconfiguration Structure
  property_count: 0
  slug: amazon-swf-workflowtypeconfiguration-structure
- name: Amazon Simple Workflow Service Workflowtypedetail Structure
  property_count: 0
  slug: amazon-swf-workflowtypedetail-structure
- name: Amazon Simple Workflow Service Workflowtypefilter Structure
  property_count: 0
  slug: amazon-swf-workflowtypefilter-structure
- name: Amazon Simple Workflow Service Workflowtypeinfo Structure
  property_count: 0
  slug: amazon-swf-workflowtypeinfo-structure
- name: Amazon Simple Workflow Service Workflowtypeinfolist Structure
  property_count: 0
  slug: amazon-swf-workflowtypeinfolist-structure
- name: Amazon Simple Workflow Service Workflowtypeinfos Structure
  property_count: 0
  slug: amazon-swf-workflowtypeinfos-structure
jsonld:
- class_count: 13
  name: Amazon Swf Context
  property_count: 0
  slug: amazon-swf-context
layout: provider
modified: '2026-05-19'
name: Amazon Simple Workflow Service
nav: Providers
network: true
overview: 'Amazon Simple Workflow Service is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Amazon Simple Workflow Service API and Swf Operations API. Tagged areas include Automation, Amazon Web Services, Task Coordination, and Workflows.


  The Amazon Simple Workflow Service catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Simple Workflow Service''s developer surface includes sandbox, CLI, getting-started guide, authentication, developer portal, documentation, support, and 43 more developer resources.'
plans:
- name: Amazon Simple Workflow Service Plans Pricing
  plan_count: 10
  slug: amazon-swf-plans-pricing
- name: Amazon Simple Workflow Service Price Estimates
  plan_count: 0
  slug: amazon-swf-price-estimates
random_paper: 27
rate_limits:
- limit_count: 44
  name: Amazon Simple Workflow Service Rate Limits
  slug: amazon-swf-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Simple Workflow Service — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-swf-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Amazon Simple Workflow Service API Rules
  rule_count: 64
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 2
  slug: amazon-swf-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Amazon Simple Workflow Service API Rules
  rule_count: 15
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 10
  slug: amazon-swf-spectral-rules
score:
  band: exemplar
  composite: 78.0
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
    base: 75.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.97
  coverage:
    artifact_dirs: 45
    catalog_earned: 85.0
    catalog_earned_first_party: 24.0
    catalog_gap: 30.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 79.3
    developer_ergonomics: 80.9
    discoverability: 76.8
    operational_transparency: 64.3
  previous_composite: 78.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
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
screenshot: https://apis.io/screenshots/amazon-swf/amazon-swf-2026-06-20T171832.png
security:
- kind: authentication
  name: Amazon Simple Workflow Service Authentication
  slug: amazon-swf-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Simple Workflow Service Domain Security
  slug: amazon-swf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Simple Workflow Service Vulnerability Disclosure
  slug: amazon-swf-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Simple Workflow Service Trust Center
  slug: amazon-swf-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-swf
tags:
- Automation
- Amazon Web Services
- Task Coordination
- Workflows
use_cases:
- description: Coordinate multi-step media encoding, transcoding, and publishing workflows.
  name: Media Processing Pipelines
- description: Orchestrate e-commerce order fulfillment with parallel and sequential steps.
  name: Order Processing
- description: Manage ETL pipelines and data processing jobs across distributed systems.
  name: Data Analytics Workflows
- description: Coordinate workflows that require human review or approval steps.
  name: Human Task Orchestration
website: https://aws.amazon.com/swf/
---
