---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 303
  human_in_the_loop: 11
  name: Amazon Bedrock Agentic Access
  operation_count: 505
  slug: amazon-bedrock-agentic-access
  summary_line: 505 operations · 303 acting · 11 human-in-the-loop
api_count: 82
apis:
- description: OpenAI-compatible inference endpoint for Amazon Bedrock (bedrock-mantle), serving most models under /v1 and some under /openai/v1, with its own per-model quotas separate from bedrock-runtime.
  name: Amazon Bedrock Mantle (OpenAI-compatible) API
  slug: amazon-bedrock-mantle-api
- description: The Amazon Bedrock Agent API provides operations for managing and configuring autonomous AI agents, knowledge bases for RAG, data sources, and ingestion jobs. Authentication uses AWS Signature Version
  name: Amazon Bedrock Agent API
  slug: amazon-bedrock-agent-api
- description: The Amazon Bedrock Agent Runtime API provides operations for invoking Bedrock agents and retrieving content from knowledge bases for RAG applications. Authentication uses AWS Signature Version 4 (SigV
  name: Amazon Bedrock Agent Runtime API
  slug: amazon-bedrock-agent-runtime-api
- baseURL: https://bedrock.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for multi-turn conversations with models.
  name: Amazon Bedrock Converse API
  phrasing_intents:
  - id: Converse
    intent: Send messages to a model and get a full response
    question: How do I send a prompt to a foundation model and get one full answer back?
  - id: ConverseStream
    intent: Stream a model's response as it generates it
    question: Can I stream a model's output so I can show it as it's generated?
  phrasing_ops: 2
  slug: amazon-bedrock-converse-api
- baseURL: https://bedrock.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for listing custom models.
  name: Amazon Bedrock Custom Models API
  phrasing_intents:
  - id: CreateCustomModel
    intent: Create a custom model for inference
    question: How do I train a custom model on my own data and use it for inference?
  - id: DeleteCustomModel
    intent: Delete a custom model
    question: How do I delete a custom model I no longer need?
  - id: GetCustomModel
    intent: Get a custom model
    question: What are the properties of a custom model I created?
  - id: ListCustomModels
    intent: List custom models
    question: Which custom models have I created?
  phrasing_ops: 4
  slug: amazon-bedrock-custom-models-api
- baseURL: https://bedrock.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for listing and describing foundation models.
  name: Amazon Bedrock Foundation Models API
  phrasing_intents:
  - id: GetFoundationModel
    intent: Get details about a foundation model
    question: What does a specific foundation model support, like input modality and inference type?
  - id: ListFoundationModels
    intent: List foundation models
    question: Which foundation models can I use in Amazon Bedrock?
  phrasing_ops: 2
  slug: amazon-bedrock-foundation-models-api
- baseURL: https://bedrock.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for invoking models and running inference.
  name: Amazon Bedrock Inference API
  phrasing_intents:
  - id: InvokeModel
    intent: Run inference on a model
    question: How do I send a prompt to a foundation model and get the generated text back?
  - id: InvokeModelWithResponseStream
    intent: Stream a model's inference response
    question: Can I get a model's output as it generates it, piece by piece?
  phrasing_ops: 2
  slug: amazon-bedrock-inference-api
- baseURL: https://bedrock.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing model customization jobs.
  name: Amazon Bedrock Model Customization API
  phrasing_intents:
  - id: CreateCustomModelDeployment
    intent: Deploy a custom model for inference
    question: How do I deploy a custom model so I can send it prompts?
  - id: ListCustomModelDeployments
    intent: List custom model deployments
    question: Which custom models have I deployed for on-demand inference?
  - id: DeleteCustomModelDeployment
    intent: Delete a custom model deployment
    question: How do I stop and remove a custom model deployment?
  - id: GetCustomModelDeployment
    intent: Get a custom model deployment
    question: What is the status of a custom model deployment I deployed?
  - id: UpdateCustomModelDeployment
    intent: Swap the model in a custom model deployment
    question: Can I deploy a newer version of a custom model without creating a new deployment?
  - id: CreateModelCustomizationJob
    intent: Start a model customization job
    question: How do I fine-tune a base model on my training data?
  - id: ListModelCustomizationJobs
    intent: List model customization jobs
    question: Which model customization jobs have I submitted?
  - id: GetModelCustomizationJob
    intent: Get a model customization job
    question: Has my model customization job finished?
  phrasing_ops: 8
  slug: amazon-bedrock-model-customization-api
- baseURL: https://bedrock.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing provisioned model throughput.
  name: Amazon Bedrock Provisioned Throughput API
  phrasing_intents:
  - id: CreateProvisionedModelThroughput
    intent: Reserve dedicated model throughput
    question: How do I reserve dedicated throughput for a custom model?
  - id: ListProvisionedModelThroughputs
    intent: List provisioned model throughput
    question: Which models have provisioned throughput?
  phrasing_ops: 2
  slug: amazon-bedrock-provisioned-throughput-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Advanced Prompt Optimization Jobs API from Amazon Bedrock — 2 operation(s) for bedrock advanced prompt optimization jobs.
  name: Amazon Bedrock Bedrock Advanced Prompt Optimization Jobs API
  phrasing_intents:
  - id: BatchDeleteAdvancedPromptOptimizationJob
    intent: Delete several advanced prompt optimization jobs
    question: How do I delete a batch of advanced prompt optimization jobs at once?
  - id: CreateAdvancedPromptOptimizationJob
    intent: Optimize prompt templates for a model
    question: How do I optimize prompt templates for a model using my evaluation data?
  - id: ListAdvancedPromptOptimizationJobs
    intent: List advanced prompt optimization jobs
    question: Which advanced prompt optimization jobs have I run?
  - id: GetAdvancedPromptOptimizationJob
    intent: Get an advanced prompt optimization job
    question: What is the status of one advanced prompt optimization job?
  phrasing_ops: 4
  slug: amazon-bedrock-advanced-prompt-optimization-jobs-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Async Invoke API from Amazon Bedrock — 2 operation(s) for bedrock async invoke.
  name: Amazon Bedrock Bedrock Async Invoke API
  phrasing_intents:
  - id: GetAsyncInvoke
    intent: Get an asynchronous invocation
    question: How do I check the status of an async invocation?
  - id: ListAsyncInvokes
    intent: List asynchronous invocations
    question: Which asynchronous invocations have I started?
  - id: StartAsyncInvoke
    intent: Start an asynchronous invocation
    question: How do I send a prompt to a model without waiting for the response?
  phrasing_ops: 3
  slug: amazon-bedrock-async-invoke-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Automated Reasoning Policies API from Amazon Bedrock — 2 operation(s) for bedrock automated reasoning policies.
  name: Amazon Bedrock Bedrock Automated Reasoning Policies API
  phrasing_intents:
  - id: CreateAutomatedReasoningPolicy
    intent: Create an Automated Reasoning policy
    question: How do I create a reasoning policy that detects hallucinations in my agent?
  - id: ListAutomatedReasoningPolicies
    intent: List Automated Reasoning policies
    question: Which Automated Reasoning policies exist in my account?
  - id: GetAutomatedReasoningPolicy
    intent: Get an Automated Reasoning policy
    question: What rules and variables does a reasoning policy contain?
  - id: UpdateAutomatedReasoningPolicy
    intent: Update an Automated Reasoning policy
    question: How do I add new rules to an existing reasoning policy?
  - id: DeleteAutomatedReasoningPolicy
    intent: Delete an Automated Reasoning policy
    question: How do I permanently delete a reasoning policy?
  phrasing_ops: 5
  slug: amazon-bedrock-automated-reasoning-policies-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Build Workflows API from Amazon Bedrock — 2 operation(s) for bedrock build workflows.
  name: Amazon Bedrock Bedrock Build Workflows API
  phrasing_intents:
  - id: DeleteAutomatedReasoningPolicyBuildWorkflow
    intent: Delete an Automated Reasoning policy build workflow
    question: How do I permanently remove an Automated Reasoning policy build workflow?
  - id: GetAutomatedReasoningPolicyBuildWorkflow
    intent: Get an Automated Reasoning policy build workflow
    question: What status is a particular Automated Reasoning policy build workflow in?
  - id: ListAutomatedReasoningPolicyBuildWorkflows
    intent: List Automated Reasoning policy build workflows
    question: Which build workflows have been attempted on an Automated Reasoning policy?
  phrasing_ops: 3
  slug: amazon-bedrock-build-workflows-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Enforcedguardrailsconfiguration API from Amazon Bedrock — 2 operation(s) for bedrock enforcedguardrailsconfiguration.
  name: Amazon Bedrock Bedrock Enforcedguardrailsconfiguration API
  phrasing_intents:
  - id: DeleteEnforcedGuardrailConfiguration
    intent: Delete an enforced guardrail configuration
    question: How do I remove an enforced guardrail configuration from my account?
  - id: ListEnforcedGuardrailsConfiguration
    intent: List enforced guardrail configurations
    question: Which enforced guardrail configurations exist on my account?
  - id: PutEnforcedGuardrailConfiguration
    intent: Set an enforced guardrail configuration
    question: How do I set an enforced guardrail configuration for my account?
  phrasing_ops: 3
  slug: amazon-bedrock-enforcedguardrailsconfiguration-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Evaluation Jobs API from Amazon Bedrock — 3 operation(s) for bedrock evaluation jobs.
  name: Amazon Bedrock Bedrock Evaluation Jobs API
  phrasing_intents:
  - id: BatchDeleteEvaluationJob
    intent: Delete several evaluation jobs at once
    question: How do I delete a batch of model evaluation jobs in one request?
  - id: CreateEvaluationJob
    intent: Create an evaluation job
    question: How do I create a model evaluation job to test prompt performance?
  - id: ListEvaluationJobs
    intent: List evaluation jobs
    question: Which model evaluation jobs have I run?
  - id: GetEvaluationJob
    intent: Get an evaluation job's status
    question: Has my evaluation job finished yet?
  phrasing_ops: 4
  slug: amazon-bedrock-evaluation-jobs-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Guardrails API from Amazon Bedrock — 2 operation(s) for bedrock guardrails.
  name: Amazon Bedrock Bedrock Guardrails API
  phrasing_intents:
  - id: CreateGuardrailVersion
    intent: Create a snapshot version of a guardrail
    question: How do I take a snapshot of a guardrail before I make more changes?
  - id: GetGuardrail
    intent: Get a guardrail's configuration
    question: What topics and words does a particular guardrail block?
  - id: UpdateGuardrail
    intent: Update a guardrail's blocking messages and topics
    question: How do I change the message shown when a prompt is blocked by a guardrail?
  - id: DeleteGuardrail
    intent: Delete a guardrail and all its versions
    question: How do I delete a guardrail I no longer use?
  - id: CreateGuardrail
    intent: Create a guardrail to block topics and words
    question: How do I create a guardrail that blocks topics like hate speech or adult content?
  - id: ListGuardrails
    intent: List guardrails in the account
    question: Which guardrails exist in my account?
  phrasing_ops: 6
  slug: amazon-bedrock-guardrails-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Imported Models API from Amazon Bedrock — 2 operation(s) for bedrock imported models.
  name: Amazon Bedrock Bedrock Imported Models API
  phrasing_intents:
  - id: DeleteImportedModel
    intent: Delete an imported custom model
    question: How do I remove a custom model I imported into Bedrock?
  - id: GetImportedModel
    intent: Get an imported custom model
    question: What properties are stored on a custom model I imported into Bedrock?
  - id: ListImportedModels
    intent: List imported custom models
    question: Which custom models have I imported into Bedrock?
  phrasing_ops: 3
  slug: amazon-bedrock-imported-models-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Inference Profiles API from Amazon Bedrock — 2 operation(s) for bedrock inference profiles.
  name: Amazon Bedrock Bedrock Inference Profiles API
  phrasing_intents:
  - id: CreateInferenceProfile
    intent: Create an application inference profile
    question: How do I track model costs and metrics with an application inference profile?
  - id: ListInferenceProfiles
    intent: List inference profiles
    question: Which inference profiles can I use for cross-region routing?
  - id: GetInferenceProfile
    intent: Get an inference profile
    question: What model source and tags does a given inference profile have?
  - id: DeleteInferenceProfile
    intent: Delete an application inference profile
    question: How do I delete an application inference profile I no longer use?
  phrasing_ops: 4
  slug: amazon-bedrock-inference-profiles-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Logging API from Amazon Bedrock — 1 operation(s) for bedrock logging.
  name: Amazon Bedrock Bedrock Logging API
  phrasing_intents:
  - id: DeleteModelInvocationLoggingConfiguration
    intent: Delete the model invocation logging configuration
    question: How do I stop logging model invocations?
  - id: GetModelInvocationLoggingConfiguration
    intent: Get the model invocation logging configuration
    question: What is the current configuration for logging model invocations?
  - id: PutModelInvocationLoggingConfiguration
    intent: Set the model invocation logging configuration
    question: How do I start logging model invocations to an S3 bucket?
  phrasing_ops: 3
  slug: amazon-bedrock-logging-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Marketplace Model API from Amazon Bedrock — 2 operation(s) for bedrock marketplace model.
  name: Amazon Bedrock Bedrock Marketplace Model API
  phrasing_intents:
  - id: CreateMarketplaceModelEndpoint
    intent: Deploy a marketplace model to an endpoint
    question: How do I deploy a model from the Bedrock Marketplace to a SageMaker endpoint?
  - id: ListMarketplaceModelEndpoints
    intent: List marketplace model endpoints
    question: Which model endpoints from the Bedrock Marketplace are deployed in my account?
  - id: DeleteMarketplaceModelEndpoint
    intent: Delete a marketplace model endpoint
    question: How do I delete a marketplace model endpoint?
  - id: GetMarketplaceModelEndpoint
    intent: Get a marketplace model endpoint
    question: What model and status does a specific marketplace model endpoint have?
  - id: UpdateMarketplaceModelEndpoint
    intent: Update a marketplace model endpoint
    question: Can I change the configuration of an existing marketplace model endpoint?
  phrasing_ops: 5
  slug: amazon-bedrock-marketplace-model-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Model Copy Jobs API from Amazon Bedrock — 2 operation(s) for bedrock model copy jobs.
  name: Amazon Bedrock Bedrock Model Copy Jobs API
  phrasing_intents:
  - id: CreateModelCopyJob
    intent: Copy a model to another region
    question: How do I copy a model so I can use it in another region?
  - id: ListModelCopyJobs
    intent: List model copy jobs
    question: Which model copy jobs have I submitted?
  - id: GetModelCopyJob
    intent: Get a model copy job
    question: What is the status of a model copy job?
  phrasing_ops: 3
  slug: amazon-bedrock-model-copy-jobs-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Model Import Jobs API from Amazon Bedrock — 2 operation(s) for bedrock model import jobs.
  name: Amazon Bedrock Bedrock Model Import Jobs API
  phrasing_intents:
  - id: CreateModelImportJob
    intent: Import a customized model
    question: How do I import a model I customized in SageMaker?
  - id: ListModelImportJobs
    intent: List model import jobs
    question: Which model import jobs have I submitted?
  - id: GetModelImportJob
    intent: Get a model import job
    question: What is the status of a model import job?
  phrasing_ops: 3
  slug: amazon-bedrock-model-import-jobs-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Operations API from Amazon Bedrock — 29 operation(s) for bedrock operations.
  name: Amazon Bedrock Bedrock Operations API
  phrasing_intents:
  - id: InvokeDataAutomation
    intent: Run a data automation sync job
    question: How do I run a data automation job synchronously on my data automation profile?
  - id: InvokeDataAutomationAsync
    intent: Start a data automation job asynchronously
    question: Can I kick off a data automation job and get notified when it finishes?
  - id: GetUseCaseForModelAccess
    intent: Get a customer's model access use case
    question: What use case has my customer submitted for model access?
  - id: PutUseCaseForModelAccess
    intent: Submit a customer's model access use case
    question: How do I submit a customer's use case for model access?
  - id: CancelAutomatedReasoningPolicyBuildWorkflow
    intent: Cancel an automated reasoning policy build
    question: Can I stop an automated reasoning policy build that is still running?
  - id: CreateAutomatedReasoningPolicyVersion
    intent: Create a new version of a reasoning policy
    question: How do I create a new version of an automated reasoning policy?
  - id: ExportAutomatedReasoningPolicyVersion
    intent: Export an automated reasoning policy version
    question: Can I export the complete policy definition of a reasoning policy version?
  - id: GetAutomatedReasoningPolicyAnnotations
    intent: Get annotations on a reasoning policy build
    question: What corrections have been made to the rules and variables in a reasoning policy build?
  phrasing_ops: 85
  slug: amazon-bedrock-operations-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Prompt Routers API from Amazon Bedrock — 2 operation(s) for bedrock prompt routers.
  name: Amazon Bedrock Bedrock Prompt Routers API
  phrasing_intents:
  - id: CreatePromptRouter
    intent: Create a prompt router
    question: How do I route requests between several foundation models?
  - id: ListPromptRouters
    intent: List prompt routers
    question: Which prompt routers have I created in Bedrock?
  - id: GetPromptRouter
    intent: Get a prompt router
    question: What models and routing criteria does a prompt router use?
  - id: DeletePromptRouter
    intent: Delete a prompt router
    question: How do I delete a prompt router I no longer use?
  phrasing_ops: 4
  slug: amazon-bedrock-prompt-routers-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Provisioned Model Throughput API from Amazon Bedrock — 1 operation(s) for bedrock provisioned model throughput.
  name: Amazon Bedrock Bedrock Provisioned Model Throughput API
  phrasing_intents:
  - id: CreateProvisionedModelThroughput
    intent: Reserve dedicated model throughput
    question: How do I reserve dedicated throughput for a custom model?
  - id: DeleteProvisionedModelThroughput
    intent: Delete a provisioned throughput
    question: Can I delete a provisioned throughput before its commitment term ends?
  - id: GetProvisionedModelThroughput
    intent: Get a provisioned throughput
    question: What model and units does a provisioned throughput use?
  - id: UpdateProvisionedModelThroughput
    intent: Change a provisioned throughput's model or name
    question: Can I switch the model behind an existing provisioned throughput?
  - id: ListProvisionedModelThroughputs
    intent: List provisioned model throughputs
    question: Which provisioned throughputs are currently running in my account?
  phrasing_ops: 5
  slug: amazon-bedrock-provisioned-model-throughput-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Resource Policy API from Amazon Bedrock — 2 operation(s) for bedrock resource policy.
  name: Amazon Bedrock Bedrock Resource Policy API
  phrasing_intents:
  - id: DeleteResourcePolicy
    intent: Delete a model or agent resource policy
    question: How do I remove the resource policy from a Bedrock model or agent?
  - id: GetResourcePolicy
    intent: Get a model or agent resource policy
    question: What resource policy is attached to a Bedrock model or agent?
  - id: PutResourcePolicy
    intent: Add a resource policy to a model or agent
    question: How do I attach a resource policy to a Bedrock model or agent?
  - id: DeleteResourcePolicy
    intent: Remove a knowledge base resource policy
    question: How do I revoke cross-account access to a knowledge base?
  - id: GetResourcePolicy
    intent: Get a knowledge base resource policy
    question: What resource policy is attached to a Bedrock knowledge base?
  - id: PutResourcePolicy
    intent: Attach a resource policy to a knowledge base
    question: How do I allow other AWS accounts to access a knowledge base?
  phrasing_ops: 6
  slug: amazon-bedrock-resource-policy-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Stop API from Amazon Bedrock — 4 operation(s) for bedrock stop.
  name: Amazon Bedrock Bedrock Stop API
  phrasing_intents:
  - id: StopAdvancedPromptOptimizationJob
    intent: Stop an advanced prompt optimization job
    question: How do I cancel an advanced prompt optimization job that is still running?
  - id: StopEvaluationJob
    intent: Stop an evaluation job
    question: Can I stop an evaluation job that is still being created?
  - id: StopModelInvocationJob
    intent: Stop a batch inference job
    question: How do I stop a batch inference job so I'm not charged for tokens already processed?
  - id: StopModelCustomizationJob
    intent: Stop a model customization job
    question: Can I stop a model customization job that is still active?
  - id: StopIngestionJob
    intent: Stop a knowledge base data ingestion job
    question: How do I stop a knowledge base ingestion job that is still running?
  - id: StopFlowExecution
    intent: Stop a flow execution
    question: How do I stop a flow execution that is still processing?
  - id: StopBatchEvaluation
    intent: Stop a batch evaluation
    question: Can I stop a batch evaluation that is still running?
  phrasing_ops: 7
  slug: amazon-bedrock-stop-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Test Cases API from Amazon Bedrock — 2 operation(s) for bedrock test cases.
  name: Amazon Bedrock Bedrock Test Cases API
  phrasing_intents:
  - id: CreateAutomatedReasoningPolicyTestCase
    intent: Add a test to an automated reasoning policy
    question: How do I test that my automated reasoning policy returns the right answer?
  - id: ListAutomatedReasoningPolicyTestCases
    intent: List automated reasoning policy tests
    question: What sample inputs and expected outcomes does my automated reasoning policy have?
  - id: DeleteAutomatedReasoningPolicyTestCase
    intent: Delete an automated reasoning policy test
    question: Can I remove a reasoning test from my policy?
  - id: GetAutomatedReasoningPolicyTestCase
    intent: Get an automated reasoning policy test
    question: What input and expected outcome does one reasoning policy test have?
  - id: UpdateAutomatedReasoningPolicyTestCase
    intent: Update an automated reasoning policy test
    question: Can I change the expected result of a reasoning test?
  phrasing_ops: 5
  slug: amazon-bedrock-test-cases-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Ab Tests API from Amazon Bedrock — 2 operation(s) for bedrock ab tests.
  name: Amazon Bedrock Bedrock Ab Tests API
  phrasing_intents:
  - id: CreateABTest
    intent: Create an A/B test for agent variants
    question: How do I compare two agent configurations with an A/B test?
  - id: ListABTests
    intent: List A/B tests in the account
    question: Which A/B tests have I run in my account?
  - id: DeleteABTest
    intent: Delete an A/B test and its gateway rules
    question: How do I delete an A/B test I no longer need?
  - id: GetABTest
    intent: Get an A/B test's status and results
    question: Has my A/B test finished, and which variant won?
  - id: UpdateABTest
    intent: Update an A/B test's variants or status
    question: Can I change the traffic split or variants of an A/B test after creating it?
  phrasing_ops: 5
  slug: amazon-bedrock-ab-tests-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Actiongroups API from Amazon Bedrock — 2 operation(s) for bedrock actiongroups.
  name: Amazon Bedrock Bedrock Actiongroups API
  phrasing_intents:
  - id: CreateAgentActionGroup
    intent: Create an action group for an agent
    question: How do I let my agent call external APIs by defining an action group?
  - id: ListAgentActionGroups
    intent: List an agent's action groups
    question: Which actions can my agent currently carry out?
  - id: DeleteAgentActionGroup
    intent: Delete an action group from an agent
    question: How do I remove an action group my agent no longer needs?
  - id: GetAgentActionGroup
    intent: Get an action group on an agent
    question: What does a specific action group on my agent define?
  - id: UpdateAgentActionGroup
    intent: Update an action group on an agent
    question: How do I rename an action group my agent uses?
  phrasing_ops: 5
  slug: amazon-bedrock-actiongroups-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Agentaliases API from Amazon Bedrock — 2 operation(s) for bedrock agentaliases.
  name: Amazon Bedrock Bedrock Agentaliases API
  phrasing_intents:
  - id: CreateAgentAlias
    intent: Create an alias for an agent
    question: How do I create a named alias for an agent so I can deploy it?
  - id: ListAgentAliases
    intent: List an agent's aliases
    question: Which aliases exist for my agent?
  - id: DeleteAgentAlias
    intent: Delete an agent alias
    question: How do I delete an alias from an agent?
  - id: GetAgentAlias
    intent: Get an agent alias
    question: What routing configuration does a particular agent alias have?
  - id: UpdateAgentAlias
    intent: Update an agent alias
    question: How do I rename an existing agent alias?
  phrasing_ops: 5
  slug: amazon-bedrock-agentaliases-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Agentcollaborators API from Amazon Bedrock — 2 operation(s) for bedrock agentcollaborators.
  name: Amazon Bedrock Bedrock Agentcollaborators API
  phrasing_intents:
  - id: AssociateAgentCollaborator
    intent: Make one agent a collaborator on another
    question: How do I let one agent help another agent with its tasks?
  - id: ListAgentCollaborators
    intent: List an agent's collaborators
    question: Which agents are collaborating with my agent?
  - id: DisassociateAgentCollaborator
    intent: Remove an agent collaborator
    question: How do I stop an agent from collaborating with another?
  - id: GetAgentCollaborator
    intent: Get one agent's collaborator
    question: What instruction does a specific agent collaborator have?
  - id: UpdateAgentCollaborator
    intent: Update an agent's collaborator
    question: Can I change the instruction a collaborator agent uses?
  phrasing_ops: 5
  slug: amazon-bedrock-agentcollaborators-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Agents API from Amazon Bedrock — 3 operation(s) for bedrock agents.
  name: Amazon Bedrock Bedrock Agents API
  phrasing_intents:
  - id: CreateAgent
    intent: Create a Bedrock agent
    question: How do I create an agent that orchestrates foundation models and APIs?
  - id: ListAgents
    intent: List my agents
    question: Which agents have I created in Bedrock?
  - id: DeleteAgent
    intent: Delete an agent
    question: How do I delete an agent I no longer use?
  - id: GetAgent
    intent: Get an agent's details
    question: What model and role does a specific agent use?
  - id: PrepareAgent
    intent: Prepare a draft version of an agent
    question: How do I create a draft version of an agent for testing?
  - id: UpdateAgent
    intent: Update an agent's configuration
    question: How do I change the model or role an agent uses?
  - id: InvokeInlineAgent
    intent: Invoke an inline agent session
    question: How do I start a chat session with an inline agent?
  phrasing_ops: 7
  slug: amazon-bedrock-agents-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Agentversions API from Amazon Bedrock — 2 operation(s) for bedrock agentversions.
  name: Amazon Bedrock Bedrock Agentversions API
  phrasing_intents:
  - id: DeleteAgentVersion
    intent: Delete an agent version
    question: How do I delete an old version of my agent?
  - id: GetAgentVersion
    intent: Get an agent version
    question: What are the details of a specific version of my agent?
  - id: ListAgentVersions
    intent: List an agent's versions
    question: Which versions exist for my agent?
  phrasing_ops: 3
  slug: amazon-bedrock-agentversions-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Aliases API from Amazon Bedrock — 3 operation(s) for bedrock aliases.
  name: Amazon Bedrock Bedrock Aliases API
  phrasing_intents:
  - id: CreateFlowAlias
    intent: Create an alias for a flow
    question: How do I create an alias that points to a specific flow version?
  - id: ListFlowAliases
    intent: List a flow's aliases
    question: Which aliases point to a particular flow?
  - id: GetFlowAlias
    intent: Get a flow alias
    question: What version does a given flow alias point to?
  - id: UpdateFlowAlias
    intent: Update a flow alias
    question: How do I point an existing flow alias at a different version?
  - id: DeleteFlowAlias
    intent: Delete a flow alias
    question: How do I remove an alias from a flow?
  - id: InvokeFlow
    intent: Invoke a flow alias
    question: How do I run a flow through an alias and see its output?
  phrasing_ops: 6
  slug: amazon-bedrock-aliases-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Blueprints API from Amazon Bedrock — 2 operation(s) for bedrock blueprints.
  name: Amazon Bedrock Bedrock Blueprints API
  phrasing_intents:
  - id: CreateBlueprint
    intent: Create a data automation blueprint
    question: How do I create a new data automation blueprint?
  - id: ListBlueprints
    intent: List data automation blueprints
    question: Which data automation blueprints exist?
  - id: GetBlueprint
    intent: Get a data automation blueprint
    question: What schema does a given blueprint have?
  - id: UpdateBlueprint
    intent: Update a data automation blueprint
    question: How do I change the schema of an existing blueprint?
  - id: DeleteBlueprint
    intent: Delete a data automation blueprint
    question: How do I delete a data automation blueprint?
  phrasing_ops: 5
  slug: amazon-bedrock-blueprints-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Browser Profiles API from Amazon Bedrock — 2 operation(s) for bedrock browser profiles.
  name: Amazon Bedrock Bedrock Browser Profiles API
  phrasing_intents:
  - id: CreateBrowserProfile
    intent: Create a browser profile
    question: How do I create a browser profile to save cookies and browsing history?
  - id: ListBrowserProfiles
    intent: List browser profiles
    question: Which browser profiles exist in my account?
  - id: GetBrowserProfile
    intent: Get a browser profile
    question: What cookies and history does a browser profile contain?
  - id: DeleteBrowserProfile
    intent: Delete a browser profile
    question: How do I delete a browser profile I no longer need?
  phrasing_ops: 4
  slug: amazon-bedrock-browser-profiles-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Browsers API from Amazon Bedrock — 2 operation(s) for bedrock browsers.
  name: Amazon Bedrock Bedrock Browsers API
  phrasing_intents:
  - id: CreateBrowser
    intent: Create a custom browser
    question: How do I create a custom browser with its own execution role and network config?
  - id: ListBrowsers
    intent: List custom browsers
    question: Which custom browsers do I have in my account?
  - id: GetBrowser
    intent: Get a custom browser
    question: What execution role and network config does a specific browser have?
  - id: DeleteBrowser
    intent: Delete a custom browser
    question: How do I delete a custom browser I no longer use?
  phrasing_ops: 4
  slug: amazon-bedrock-browsers-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Capacity Providers API from Amazon Bedrock — 2 operation(s) for bedrock capacity providers.
  name: Amazon Bedrock Bedrock Capacity Providers API
  phrasing_intents:
  - id: CreateCapacityProvider
    intent: Create a capacity provider
    question: How do I define the EC2 infrastructure for my AgentCore runtimes?
  - id: ListCapacityProviders
    intent: List capacity providers
    question: Which capacity providers exist in my account?
  - id: GetCapacityProvider
    intent: Get a capacity provider
    question: What status and configuration does a capacity provider have?
  - id: UpdateCapacityProvider
    intent: Update a capacity provider's description
    question: Can I change the description of a capacity provider?
  - id: DeleteCapacityProvider
    intent: Delete a capacity provider
    question: How do I delete a capacity provider?
  phrasing_ops: 5
  slug: amazon-bedrock-capacity-providers-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Code Interpreters API from Amazon Bedrock — 2 operation(s) for bedrock code interpreters.
  name: Amazon Bedrock Bedrock Code Interpreters API
  phrasing_intents:
  - id: CreateCodeInterpreter
    intent: Create a custom code interpreter
    question: How do I create a custom code interpreter to run my own Python code?
  - id: ListCodeInterpreters
    intent: List custom code interpreters
    question: Which custom code interpreters do I have in my account?
  - id: GetCodeInterpreter
    intent: Get a custom code interpreter
    question: What role and network config does a specific code interpreter use?
  - id: DeleteCodeInterpreter
    intent: Delete a custom code interpreter
    question: How do I delete a custom code interpreter I no longer use?
  phrasing_ops: 4
  slug: amazon-bedrock-code-interpreters-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Configuration Bundles API from Amazon Bedrock — 3 operation(s) for bedrock configuration bundles.
  name: Amazon Bedrock Bedrock Configuration Bundles API
  phrasing_intents:
  - id: CreateConfigurationBundle
    intent: Create a configuration bundle
    question: How do I store versioned component configs for agent evaluation workflows?
  - id: GetConfigurationBundle
    intent: Get a configuration bundle's latest version
    question: What components are in my latest configuration bundle?
  - id: UpdateConfigurationBundle
    intent: Update a configuration bundle
    question: How do I change the components in an existing configuration bundle?
  - id: DeleteConfigurationBundle
    intent: Delete a configuration bundle
    question: Can I delete a configuration bundle and all its versions?
  - id: ListConfigurationBundles
    intent: List configuration bundles
    question: Which configuration bundles exist in my account?
  phrasing_ops: 5
  slug: amazon-bedrock-configuration-bundles-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Connectors API from Amazon Bedrock — 2 operation(s) for bedrock connectors.
  name: Amazon Bedrock Bedrock Connectors API
  phrasing_intents:
  - id: CreatePaymentConnector
    intent: Create a payment connector for a payment manager
    question: How do I connect a payment provider to a payment manager?
  - id: GetPaymentConnector
    intent: Get a payment connector
    question: What type and credential settings does a payment connector have?
  - id: UpdatePaymentConnector
    intent: Update a payment connector
    question: Can I rotate the credentials of an existing payment connector?
  - id: DeletePaymentConnector
    intent: Delete a payment connector
    question: How do I remove a payment connector from a payment manager?
  phrasing_ops: 4
  slug: amazon-bedrock-connectors-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Data Automation Libraries API from Amazon Bedrock — 2 operation(s) for bedrock data automation libraries.
  name: Amazon Bedrock Bedrock Data Automation Libraries API
  phrasing_intents:
  - id: CreateDataAutomationLibrary
    intent: Create a data automation library
    question: How do I create a library for automating data workflows in Bedrock?
  - id: ListDataAutomationLibraries
    intent: List data automation libraries
    question: Which data automation libraries exist in my project?
  - id: GetDataAutomationLibrary
    intent: Get a data automation library
    question: What details are stored in one data automation library?
  - id: UpdateDataAutomationLibrary
    intent: Update a data automation library
    question: How do I change the description of an existing data automation library?
  - id: DeleteDataAutomationLibrary
    intent: Delete a data automation library
    question: How do I delete a data automation library I no longer use?
  phrasing_ops: 5
  slug: amazon-bedrock-data-automation-libraries-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Data Automation Projects API from Amazon Bedrock — 2 operation(s) for bedrock data automation projects.
  name: Amazon Bedrock Bedrock Data Automation Projects API
  phrasing_intents:
  - id: CreateDataAutomationProject
    intent: Create a data automation project
    question: How do I create a data automation project that outputs to a standard location?
  - id: ListDataAutomationProjects
    intent: List data automation projects
    question: Which data automation projects exist in my account?
  - id: GetDataAutomationProject
    intent: Get a data automation project
    question: What are the details of one data automation project?
  - id: UpdateDataAutomationProject
    intent: Update a data automation project
    question: How do I change the output settings of an existing data automation project?
  - id: DeleteDataAutomationProject
    intent: Delete a data automation project
    question: How do I delete a data automation project?
  phrasing_ops: 5
  slug: amazon-bedrock-data-automation-projects-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Datasets API from Amazon Bedrock — 2 operation(s) for bedrock datasets.
  name: Amazon Bedrock Bedrock Datasets API
  phrasing_intents:
  - id: CreateDataset
    intent: Create a dataset
    question: How do I create a new dataset for my training data?
  - id: ListDatasets
    intent: List my datasets
    question: Which datasets do I have in my account?
  - id: GetDataset
    intent: Get a dataset's metadata
    question: What is the status of a dataset I created?
  - id: UpdateDataset
    intent: Update a dataset's description
    question: Can I change the description of an existing dataset?
  - id: DeleteDataset
    intent: Delete a dataset
    question: How do I delete a dataset I no longer need?
  phrasing_ops: 5
  slug: amazon-bedrock-datasets-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Documents API from Amazon Bedrock — 3 operation(s) for bedrock documents.
  name: Amazon Bedrock Bedrock Documents API
  phrasing_intents:
  - id: DeleteKnowledgeBaseDocuments
    intent: Delete documents from a knowledge base data source
    question: How do I remove documents from a data source connected to my knowledge base?
  - id: GetKnowledgeBaseDocuments
    intent: Get specific documents from a knowledge base data source
    question: How do I fetch specific documents from a data source connected to my knowledge base?
  - id: IngestKnowledgeBaseDocuments
    intent: Ingest documents directly into a knowledge base
    question: How do I add documents directly into a knowledge base instead of a data source?
  - id: ListKnowledgeBaseDocuments
    intent: List documents in a knowledge base data source
    question: What documents are in a data source connected to my knowledge base?
  phrasing_ops: 4
  slug: amazon-bedrock-documents-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Endpoints API from Amazon Bedrock — 2 operation(s) for bedrock endpoints.
  name: Amazon Bedrock Bedrock Endpoints API
  phrasing_intents:
  - id: CreateHarnessEndpoint
    intent: Create an endpoint on a harness
    question: How do I point a harness endpoint at a specific model version?
  - id: ListHarnessEndpoints
    intent: List endpoints of a harness
    question: Which endpoints are attached to a harness?
  - id: DeleteHarnessEndpoint
    intent: Delete a harness endpoint
    question: How do I remove an endpoint from a harness?
  - id: GetHarnessEndpoint
    intent: Get a harness endpoint
    question: What version does a harness endpoint currently serve?
  - id: UpdateHarnessEndpoint
    intent: Update a harness endpoint
    question: Can I change which harness version an endpoint serves?
  phrasing_ops: 5
  slug: amazon-bedrock-endpoints-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Evaluations API from Amazon Bedrock — 3 operation(s) for bedrock evaluations.
  name: Amazon Bedrock Bedrock Evaluations API
  phrasing_intents:
  - id: DeleteBatchEvaluation
    intent: Delete a batch evaluation
    question: How do I remove a batch evaluation and its results?
  - id: GetBatchEvaluation
    intent: Get a batch evaluation
    question: What is the status of a batch evaluation I started?
  - id: Evaluate
    intent: Score agent traces with an evaluator
    question: Can I score a single agent session right away with an evaluator?
  - id: ListBatchEvaluations
    intent: List batch evaluations
    question: Which batch evaluations have I run?
  - id: StartBatchEvaluation
    intent: Start a batch evaluation of agent sessions
    question: How do I evaluate an agent's performance across many sessions in one job?
  phrasing_ops: 5
  slug: amazon-bedrock-evaluations-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Evaluators API from Amazon Bedrock — 3 operation(s) for bedrock evaluators.
  name: Amazon Bedrock Bedrock Evaluators API
  phrasing_intents:
  - id: CreateEvaluator
    intent: Create a custom evaluator for agents
    question: How do I create a custom evaluator for agent quality assessment?
  - id: GetEvaluator
    intent: Get an evaluator's configuration
    question: What evaluation level and configuration does a custom evaluator use?
  - id: UpdateEvaluator
    intent: Update a custom evaluator
    question: Can I change the evaluation level of a custom evaluator I already made?
  - id: DeleteEvaluator
    intent: Delete a custom evaluator
    question: How do I delete a custom evaluator I no longer use?
  - id: ListEvaluators
    intent: List all evaluators
    question: Which built-in and custom evaluators are available?
  phrasing_ops: 5
  slug: amazon-bedrock-evaluators-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Events API from Amazon Bedrock — 3 operation(s) for bedrock events.
  name: Amazon Bedrock Bedrock Events API
  phrasing_intents:
  - id: ListFlowExecutionEvents
    intent: List events from a flow execution
    question: What did happen at each step of a flow execution?
  - id: CreateEvent
    intent: Record an event in an agent memory
    question: How do I log an interaction into an agent's memory?
  - id: DeleteEvent
    intent: Delete an event from an agent memory
    question: Can I permanently remove an event from an agent's memory?
  - id: GetEvent
    intent: Get an event from an agent memory
    question: What did a specific actor say in a session?
  phrasing_ops: 4
  slug: amazon-bedrock-events-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Examples API from Amazon Bedrock — 4 operation(s) for bedrock examples.
  name: Amazon Bedrock Bedrock Examples API
  phrasing_intents:
  - id: AddDatasetExamples
    intent: Add examples to a dataset draft
    question: How do I add new training examples to a dataset I'm building?
  - id: DeleteDatasetExamples
    intent: Delete examples from a dataset draft
    question: How do I remove specific examples from a dataset draft?
  - id: ListDatasetExamples
    intent: List examples in a dataset
    question: What training examples are in my dataset?
  - id: UpdateDatasetExamples
    intent: Update examples in a dataset draft
    question: How do I edit existing examples in a dataset draft?
  phrasing_ops: 4
  slug: amazon-bedrock-examples-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Executions API from Amazon Bedrock — 3 operation(s) for bedrock executions.
  name: Amazon Bedrock Bedrock Executions API
  phrasing_intents:
  - id: GetFlowExecution
    intent: Get a flow execution
    question: How do I check the status and errors of one flow execution?
  - id: ListFlowExecutions
    intent: List a flow's executions
    question: Which executions have run on a flow?
  - id: StartFlowExecution
    intent: Start a flow execution
    question: How do I run a flow asynchronously for longer than five minutes?
  phrasing_ops: 3
  slug: amazon-bedrock-executions-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Flows API from Amazon Bedrock — 3 operation(s) for bedrock flows.
  name: Amazon Bedrock Bedrock Flows API
  phrasing_intents:
  - id: ValidateFlowDefinition
    intent: Validate a flow definition
    question: Can I check a flow definition for errors before saving it?
  - id: PrepareFlow
    intent: Prepare a draft flow for invocation
    question: How do I make a draft flow ready to run?
  - id: GetFlow
    intent: Get a flow's details
    question: What nodes and settings does a flow have?
  - id: UpdateFlow
    intent: Update a flow's definition
    question: How do I change the nodes or settings of an existing flow?
  - id: DeleteFlow
    intent: Delete a flow
    question: How do I delete a flow I no longer need?
  - id: CreateFlow
    intent: Create a prompt flow
    question: How do I build a prompt flow that sends input through several steps?
  - id: ListFlows
    intent: List my prompt flows
    question: Which prompt flows have I created?
  phrasing_ops: 7
  slug: amazon-bedrock-flows-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Gateways API from Amazon Bedrock — 2 operation(s) for bedrock gateways.
  name: Amazon Bedrock Bedrock Gateways API
  phrasing_intents:
  - id: CreateGateway
    intent: Create a gateway for an agent
    question: How do I let my agent call external services through a gateway?
  - id: ListGateways
    intent: List gateways in my account
    question: Which gateways have I set up for my agents?
  - id: DeleteGateway
    intent: Delete a gateway
    question: How do I remove a gateway I no longer use?
  - id: GetGateway
    intent: Get a gateway's configuration
    question: What role and authorizer does a specific gateway use?
  - id: UpdateGateway
    intent: Replace a gateway's configuration
    question: How do I change the role or authorizer on a gateway?
  phrasing_ops: 5
  slug: amazon-bedrock-gateways-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Harnesses API from Amazon Bedrock — 3 operation(s) for bedrock harnesses.
  name: Amazon Bedrock Bedrock Harnesses API
  phrasing_intents:
  - id: InvokeHarness
    intent: Invoke a harness with messages
    question: How do I send a chat message to an agent running in a harness?
  - id: CreateHarness
    intent: Create an agent harness
    question: How do I create a harness that runs an agent with a system prompt and tools?
  - id: ListHarnesses
    intent: List agent harnesses
    question: Which harnesses are available for my agent?
  - id: DeleteHarness
    intent: Delete a harness
    question: How do I delete a harness?
  - id: GetHarness
    intent: Get a harness
    question: What model and tools does a harness use?
  - id: UpdateHarness
    intent: Update a harness
    question: How do I change the allowed tools on an existing harness?
  phrasing_ops: 6
  slug: amazon-bedrock-harnesses-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Identities API from Amazon Bedrock — 35 operation(s) for bedrock identities.
  name: Amazon Bedrock Bedrock Identities API
  phrasing_intents:
  - id: CompleteResourceTokenAuth
    intent: Complete the OAuth2 session for a resource
    question: How do I finish the user's OAuth2 session so they can get a resource token?
  - id: GetResourceApiKey
    intent: Get an API key for a credential provider
    question: How do I retrieve the API key for a credential provider?
  - id: GetResourceOauth2Token
    intent: Get an OAuth2 token for a resource
    question: How do I get an OAuth2 token for a resource with specific scopes?
  - id: GetResourcePaymentToken
    intent: Generate a payment provider token
    question: How do I generate an authentication token for a payment provider?
  - id: GetWorkloadAccessToken
    intent: Get an access token for a workload
    question: How do I get an access token for an agentic workload that isn't acting on a user?
  - id: GetWorkloadAccessTokenForJWT
    intent: Get a workload token from a user's JWT
    question: How do I get a workload access token using a user's JWT?
  - id: GetWorkloadAccessTokenForUserId
    intent: Get a workload token for a user ID
    question: How do I get a workload access token for a specific user?
  - id: GetTokenVault
    intent: Get a token vault
    question: How do I retrieve information about a token vault?
  phrasing_ops: 35
  slug: amazon-bedrock-identities-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Ingestionjobs API from Amazon Bedrock — 2 operation(s) for bedrock ingestionjobs.
  name: Amazon Bedrock Bedrock Ingestionjobs API
  phrasing_intents:
  - id: GetIngestionJob
    intent: Get a data ingestion job
    question: How do I check the status of a single data ingestion job?
  - id: ListIngestionJobs
    intent: List ingestion jobs for a data source
    question: Which ingestion jobs have run for a data source?
  - id: StartIngestionJob
    intent: Start a data ingestion job
    question: How do I kick off a new ingestion job for a data source?
  phrasing_ops: 3
  slug: amazon-bedrock-ingestionjobs-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Invocations API from Amazon Bedrock — 3 operation(s) for bedrock invocations.
  name: Amazon Bedrock Bedrock Invocations API
  phrasing_intents:
  - id: CreateInvocation
    intent: Start a new invocation in a session
    question: How do I start a new conversation invocation inside a session?
  - id: ListInvocations
    intent: List invocations in a session
    question: Which invocations are stored in a session?
  - id: GetAgentCard
    intent: Get an agent's A2A agent card
    question: What does the agent card look like for an AgentCore Runtime agent?
  - id: InvokeAgentRuntime
    intent: Invoke an agent or tool in a runtime
    question: How do I send a request to an agent hosted in an AgentCore Runtime?
  phrasing_ops: 4
  slug: amazon-bedrock-invocations-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Invocationsteps API from Amazon Bedrock — 2 operation(s) for bedrock invocationsteps.
  name: Amazon Bedrock Bedrock Invocationsteps API
  phrasing_intents:
  - id: PutInvocationStep
    intent: Add a step to a session invocation
    question: How do I store a text or image checkpoint in a session's invocation?
  - id: ListInvocationSteps
    intent: List invocation steps in a session
    question: What steps have been recorded in a session's invocation?
  - id: GetInvocationStep
    intent: Get one step of a session invocation
    question: How do I read the details of a single step in a session's invocation?
  phrasing_ops: 3
  slug: amazon-bedrock-invocationsteps-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Library Ingestion Jobs API from Amazon Bedrock — 2 operation(s) for bedrock library ingestion jobs.
  name: Amazon Bedrock Bedrock Library Ingestion Jobs API
  phrasing_intents:
  - id: InvokeDataAutomationLibraryIngestionJob
    intent: Run an ingestion job on a Data Automation Library
    question: How do I kick off a data ingestion job for a Data Automation Library?
  - id: ListDataAutomationLibraryIngestionJobs
    intent: List ingestion jobs for a Data Automation Library
    question: Which ingestion jobs have run on my Data Automation Library?
  - id: GetDataAutomationLibraryIngestionJob
    intent: Get a Data Automation Library ingestion job
    question: Has my Data Automation Library ingestion job finished?
  phrasing_ops: 3
  slug: amazon-bedrock-library-ingestion-jobs-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Memories API from Amazon Bedrock — 3 operation(s) for bedrock memories.
  name: Amazon Bedrock Bedrock Memories API
  phrasing_intents:
  - id: DeleteAgentMemory
    intent: Delete an agent's memory
    question: How do I delete a memory from an agent alias?
  - id: GetAgentMemory
    intent: Get an agent's stored sessions
    question: How do I read the stored sessions of an agent alias?
  - id: CreateMemory
    intent: Create an agent memory
    question: How do I create a new memory for an agent?
  - id: ListMemories
    intent: List agent memories in the region
    question: Which agent memories exist in my current region?
  phrasing_ops: 4
  slug: amazon-bedrock-memories-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Memoryrecords API from Amazon Bedrock — 5 operation(s) for bedrock memoryrecords.
  name: Amazon Bedrock Bedrock Memoryrecords API
  phrasing_intents:
  - id: BatchCreateMemoryRecords
    intent: Add several memory records to a memory at once
    question: How do I add a batch of custom memory records to an AgentCore memory in one call?
  - id: BatchDeleteMemoryRecords
    intent: Delete several memory records at once
    question: Can I remove multiple memory records from a memory in a single batch request?
  - id: BatchUpdateMemoryRecords
    intent: Update several memory records at once
    question: How do I overwrite the content of many memory records in a single batch?
  - id: DeleteMemoryRecord
    intent: Delete one memory record
    question: How do I permanently delete a single memory record from an AgentCore memory?
  - id: GetMemoryRecord
    intent: Get one memory record
    question: How do I read a single memory record from an AgentCore memory?
  - id: ListMemoryRecords
    intent: List memory records in a memory
    question: Which memory records are stored in an AgentCore memory?
  phrasing_ops: 6
  slug: amazon-bedrock-memoryrecords-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Online Evaluation Configs API from Amazon Bedrock — 3 operation(s) for bedrock online evaluation configs.
  name: Amazon Bedrock Bedrock Online Evaluation Configs API
  phrasing_intents:
  - id: CreateOnlineEvaluationConfig
    intent: Create an online evaluation config
    question: How do I set up continuous monitoring of my agent's performance in production?
  - id: GetOnlineEvaluationConfig
    intent: Get an online evaluation config
    question: What rule and data source does a given online evaluation config use?
  - id: UpdateOnlineEvaluationConfig
    intent: Update an online evaluation config
    question: Can I change the rule or data source of an online evaluation config?
  - id: DeleteOnlineEvaluationConfig
    intent: Delete an online evaluation config
    question: How do I stop and remove an online evaluation config?
  - id: ListOnlineEvaluationConfigs
    intent: List online evaluation configs
    question: Which online evaluation configs exist in my account?
  phrasing_ops: 5
  slug: amazon-bedrock-online-evaluation-configs-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Payments API from Amazon Bedrock — 13 operation(s) for bedrock payments.
  name: Amazon Bedrock Bedrock Payments API
  phrasing_intents:
  - id: GetPaymentInstrumentBalance
    intent: Get a payment instrument's balance on a chain
    question: How much of a given token is left on a payment instrument's chain?
  - id: CreatePaymentInstrument
    intent: Create a payment instrument for a connector
    question: How do I add a new wallet or card as a payment instrument?
  - id: GetPaymentInstrument
    intent: Get a payment instrument
    question: What type and details does a payment instrument have?
  - id: DeletePaymentInstrument
    intent: Delete a payment instrument (soft delete)
    question: How do I remove a payment instrument I no longer use?
  - id: ListPaymentInstruments
    intent: List payment instruments for a manager
    question: Which payment instruments does my payment manager have?
  - id: CreatePaymentSession
    intent: Create a payment session
    question: How do I start a new payment session for a user?
  - id: GetPaymentSession
    intent: Get a payment session
    question: What limits and expiry does a payment session have?
  - id: DeletePaymentSession
    intent: Delete a payment session
    question: How do I permanently remove a payment session?
  phrasing_ops: 15
  slug: amazon-bedrock-payments-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Policies API from Amazon Bedrock — 2 operation(s) for bedrock policies.
  name: Amazon Bedrock Bedrock Policies API
  phrasing_intents:
  - id: CreatePolicy
    intent: Create a policy in a policy engine
    question: How do I create a policy that controls which agent interactions are allowed?
  - id: ListPolicies
    intent: List policies in a policy engine
    question: Which policies are defined in my AgentCore policy engine?
  - id: GetPolicy
    intent: Get a policy's definition and status
    question: What does a specific policy in my policy engine actually define?
  - id: UpdatePolicy
    intent: Update a policy's definition or description
    question: Can I change the definition of a policy that's already in use?
  - id: DeletePolicy
    intent: Delete a policy from a policy engine
    question: How do I remove a policy I no longer want agents to follow?
  phrasing_ops: 5
  slug: amazon-bedrock-policies-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Policy Engines API from Amazon Bedrock — 2 operation(s) for bedrock policy engines.
  name: Amazon Bedrock Bedrock Policy Engines API
  phrasing_intents:
  - id: CreatePolicyEngine
    intent: Create a policy engine
    question: How do I create a policy engine to authorize agent tool calls?
  - id: ListPolicyEngines
    intent: List policy engines
    question: Which policy engines exist in my AgentCore Policy account?
  - id: GetPolicyEngine
    intent: Get a policy engine
    question: What is the current status of a policy engine?
  - id: UpdatePolicyEngine
    intent: Update a policy engine's description
    question: Can I change the description of an existing policy engine?
  - id: DeletePolicyEngine
    intent: Delete a policy engine
    question: How do I delete a policy engine I no longer use?
  phrasing_ops: 5
  slug: amazon-bedrock-policy-engines-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Policy Generations API from Amazon Bedrock — 2 operation(s) for bedrock policy generations.
  name: Amazon Bedrock Bedrock Policy Generations API
  phrasing_intents:
  - id: StartPolicyGeneration
    intent: Generate Dogwood policies from plain text
    question: How do I turn a natural language policy description into formal Dogwood policies?
  - id: ListPolicyGenerations
    intent: List policy generation requests
    question: Which AI policy generation requests have been run on a policy engine?
  - id: GetPolicyGeneration
    intent: Get a policy generation request
    question: What did a specific policy generation request produce?
  phrasing_ops: 3
  slug: amazon-bedrock-policy-generations-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Prompts API from Amazon Bedrock — 2 operation(s) for bedrock prompts.
  name: Amazon Bedrock Bedrock Prompts API
  phrasing_intents:
  - id: CreatePrompt
    intent: Create a prompt in my library
    question: How do I save a reusable prompt in my library?
  - id: ListPrompts
    intent: List prompts in my library
    question: Which prompts do I have saved in my prompt library?
  - id: GetPrompt
    intent: Get a prompt's draft or a version
    question: What does the current draft of a prompt contain?
  - id: UpdatePrompt
    intent: Update a prompt in my library
    question: How do I edit an existing prompt?
  - id: DeletePrompt
    intent: Delete a prompt or a version
    question: How do I delete a prompt from my library?
  phrasing_ops: 5
  slug: amazon-bedrock-prompts-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Rate Limits API from Amazon Bedrock — 3 operation(s) for bedrock rate limits.
  name: Amazon Bedrock Bedrock Rate Limits API
  phrasing_intents:
  - id: BatchPutGatewayRateLimits
    intent: Replace all rate limits on a gateway
    question: How do I set every rate limit on a gateway in one request?
  - id: CreateGatewayRateLimit
    intent: Create a rate limit on a gateway
    question: How do I throttle requests through a gateway by dimension?
  - id: ListGatewayRateLimits
    intent: List a gateway's rate limits
    question: What rate limits are set on my gateway?
  - id: DeleteGatewayRateLimit
    intent: Delete a gateway rate limit
    question: How do I remove a rate limit from a gateway?
  - id: GetGatewayRateLimit
    intent: Get a gateway rate limit
    question: What entries does a specific gateway rate limit have?
  - id: UpdateGatewayRateLimit
    intent: Update a gateway rate limit's entries
    question: Can I change the entries of an existing gateway rate limit?
  phrasing_ops: 6
  slug: amazon-bedrock-rate-limits-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Recommendations API from Amazon Bedrock — 2 operation(s) for bedrock recommendations.
  name: Amazon Bedrock Bedrock Recommendations API
  phrasing_intents:
  - id: DeleteRecommendation
    intent: Delete a recommendation
    question: How do I remove a recommendation and its results?
  - id: GetRecommendation
    intent: Get a recommendation's status and results
    question: Has my recommendation finished and what did it suggest?
  - id: ListRecommendations
    intent: List recommendations in my account
    question: Which recommendations have I started in this account?
  - id: StartRecommendation
    intent: Start a recommendation job
    question: How do I get optimization suggestions for my agent's system prompt?
  phrasing_ops: 4
  slug: amazon-bedrock-recommendations-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Records API from Amazon Bedrock — 2 operation(s) for bedrock records.
  name: Amazon Bedrock Bedrock Records API
  phrasing_intents:
  - id: CreateRegistryRecord
    intent: Create a registry record
    question: How do I register an MCP server or A2A agent in a registry?
  - id: ListRegistryRecords
    intent: List records in a registry
    question: Which MCP, A2A or custom records are in my registry?
  - id: GetRegistryRecord
    intent: Get a registry record
    question: What are the details of one registry record?
  - id: UpdateRegistryRecord
    intent: Update a registry record
    question: Can I rename a registry record or change its descriptors?
  - id: DeleteRegistryRecord
    intent: Delete a registry record
    question: How do I remove a registry record?
  phrasing_ops: 5
  slug: amazon-bedrock-records-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Registries API from Amazon Bedrock — 2 operation(s) for bedrock registries.
  name: Amazon Bedrock Bedrock Registries API
  phrasing_intents:
  - id: CreateRegistry
    intent: Create a registry for MCP servers and agents
    question: How do I create a registry to catalog MCP servers and A2A agents?
  - id: ListRegistries
    intent: List registries in my account
    question: Which registries exist in my Bedrock account?
  - id: GetRegistry
    intent: Get a registry's details
    question: What is the status and authorizer type of a registry?
  - id: UpdateRegistry
    intent: Update a registry's name or settings
    question: Can I rename an existing registry?
  - id: DeleteRegistry
    intent: Delete a registry
    question: How do I delete a registry that still has records in it?
  phrasing_ops: 5
  slug: amazon-bedrock-registries-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Retrievalinstructions API from Amazon Bedrock — 2 operation(s) for bedrock retrievalinstructions.
  name: Amazon Bedrock Bedrock Retrievalinstructions API
  phrasing_intents:
  - id: CreateRetrievalInstruction
    intent: Create a retrieval instruction
    question: How do I add a retrieval instruction to my account?
  - id: ListRetrievalInstructions
    intent: List retrieval instructions
    question: Which retrieval instructions exist in my account?
  - id: GetRetrievalInstruction
    intent: Get a retrieval instruction
    question: What does a specific retrieval instruction say?
  - id: UpdateRetrievalInstruction
    intent: Update a retrieval instruction
    question: How do I change the content of an existing retrieval instruction?
  - id: DeleteRetrievalInstruction
    intent: Delete a retrieval instruction
    question: How do I delete a retrieval instruction?
  phrasing_ops: 5
  slug: amazon-bedrock-retrievalinstructions-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Rules API from Amazon Bedrock — 2 operation(s) for bedrock rules.
  name: Amazon Bedrock Bedrock Rules API
  phrasing_intents:
  - id: CreateGatewayRule
    intent: Create a gateway rule
    question: How do I route requests to a target based on the caller's principal?
  - id: ListGatewayRules
    intent: List a gateway's rules
    question: What rules are defined on my Bedrock gateway?
  - id: DeleteGatewayRule
    intent: Delete a gateway rule
    question: How do I remove a routing rule from a gateway?
  - id: GetGatewayRule
    intent: Get a gateway rule
    question: What conditions and actions does a specific gateway rule use?
  - id: UpdateGatewayRule
    intent: Update a gateway rule
    question: Can I change the priority of an existing gateway rule?
  phrasing_ops: 5
  slug: amazon-bedrock-rules-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Runtime Endpoints API from Amazon Bedrock — 2 operation(s) for bedrock runtime endpoints.
  name: Amazon Bedrock Bedrock Runtime Endpoints API
  phrasing_intents:
  - id: CreateAgentRuntimeEndpoint
    intent: Create a runtime endpoint for an agent
    question: How do I create a runtime endpoint for an Amazon Bedrock AgentCore Runtime?
  - id: ListAgentRuntimeEndpoints
    intent: List endpoints for an agent runtime
    question: Which runtime endpoints exist for my agent runtime?
  - id: GetAgentRuntimeEndpoint
    intent: Get an agent runtime endpoint
    question: What version and description does a specific agent runtime endpoint have?
  - id: UpdateAgentRuntimeEndpoint
    intent: Update an agent runtime endpoint
    question: How do I change the version an agent runtime endpoint points to?
  - id: DeleteAgentRuntimeEndpoint
    intent: Delete an agent runtime endpoint
    question: How do I delete a runtime endpoint from an agent?
  phrasing_ops: 5
  slug: amazon-bedrock-runtime-endpoints-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Runtimes API from Amazon Bedrock — 2 operation(s) for bedrock runtimes.
  name: Amazon Bedrock Bedrock Runtimes API
  phrasing_intents:
  - id: CreateAgentRuntime
    intent: Create an AgentCore Runtime
    question: How do I create a runtime for my Amazon Bedrock AgentCore?
  - id: ListAgentRuntimes
    intent: List AgentCore runtimes in my account
    question: Which AgentCore runtimes exist in my account?
  - id: GetAgentRuntime
    intent: Get an AgentCore runtime
    question: What artifact and role does a specific AgentCore runtime use?
  - id: UpdateAgentRuntime
    intent: Update an AgentCore runtime
    question: How do I change the artifact or role on an existing runtime?
  - id: DeleteAgentRuntime
    intent: Delete an AgentCore runtime
    question: How do I delete an AgentCore runtime?
  phrasing_ops: 5
  slug: amazon-bedrock-runtimes-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Sessions API from Amazon Bedrock — 16 operation(s) for bedrock sessions.
  name: Amazon Bedrock Bedrock Sessions API
  phrasing_intents:
  - id: EndSession
    intent: End a session
    question: How do I end a session so I can still read its content but not add to it?
  - id: CreateSession
    intent: Create a session for LangGraph or LlamaIndex apps
    question: How do I create a session to store conversations for a LangGraph or LlamaIndex app?
  - id: ListSessions
    intent: List sessions in my account
    question: Which sessions exist in my AWS account?
  - id: GetSession
    intent: Get a session's details
    question: What details are stored in a session?
  - id: UpdateSession
    intent: Update a session's metadata or encryption settings
    question: Can I change the metadata stored on a session?
  - id: DeleteSession
    intent: Delete an ended session
    question: How do I permanently delete a session I already ended?
  - id: InvokeBrowser
    intent: Send an OS-level action to a browser session
    question: How do I click a button or type text in a browser session?
  - id: ListBrowserSessions
    intent: List browser sessions for a browser
    question: Which browser sessions are running for a given browser?
  phrasing_ops: 19
  slug: amazon-bedrock-sessions-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Targets API from Amazon Bedrock — 2 operation(s) for bedrock targets.
  name: Amazon Bedrock Bedrock Targets API
  phrasing_intents:
  - id: CreateGatewayTarget
    intent: Add an endpoint target to a gateway
    question: How do I add a new endpoint that a gateway can connect to?
  - id: ListGatewayTargets
    intent: List targets on a gateway
    question: Which endpoints is a particular gateway configured to connect to?
  - id: DeleteGatewayTarget
    intent: Delete a gateway target
    question: How do I remove an endpoint target from a gateway?
  - id: GetGatewayTarget
    intent: Get a gateway target
    question: What configuration does one gateway target have?
  - id: UpdateGatewayTarget
    intent: Update a gateway target
    question: Can I change the endpoint configuration of an existing gateway target?
  phrasing_ops: 5
  slug: amazon-bedrock-targets-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Versions API from Amazon Bedrock — 10 operation(s) for bedrock versions.
  name: Amazon Bedrock Bedrock Versions API
  phrasing_intents:
  - id: CreateAutomatedReasoningPolicyVersion
    intent: Create a version of an Automated Reasoning policy
    question: How do I publish a new version of an Automated Reasoning policy?
  - id: CreateFlowVersion
    intent: Create a version of a flow
    question: How do I create a version of a flow I can deploy?
  - id: ListFlowVersions
    intent: List versions of a flow
    question: What versions exist for my flow?
  - id: GetFlowVersion
    intent: Get a version of a flow
    question: How do I look up one version of a flow?
  - id: DeleteFlowVersion
    intent: Delete a version of a flow
    question: How do I delete an old version of a flow?
  - id: CreatePromptVersion
    intent: Create a version of a prompt
    question: How do I create a version of a prompt for production?
  - id: CreateRetrievalInstructionVersion
    intent: Create a version of a retrieval instruction
    question: How do I create a version from a retrieval instruction's reviewed content?
  - id: ListRetrievalInstructionVersions
    intent: List versions of a retrieval instruction
    question: What versions exist for a retrieval instruction?
  phrasing_ops: 15
  slug: amazon-bedrock-versions-api
- baseURL: https://bedrock-agent.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bedrock Vpcconfigurations API from Amazon Bedrock — 2 operation(s) for bedrock vpcconfigurations.
  name: Amazon Bedrock Bedrock Vpcconfigurations API
  phrasing_intents:
  - id: CreateVpcConfiguration
    intent: Connect a knowledge base to a VPC resource
    question: How do I let a knowledge base reach a private resource in my VPC?
  - id: ListVpcConfigurations
    intent: List VPC configurations for a knowledge base
    question: Which VPC configurations does my knowledge base connect through?
  - id: DeleteVpcConfiguration
    intent: Delete a VPC configuration
    question: How do I disconnect a knowledge base from a VPC resource?
  - id: GetVpcConfiguration
    intent: Get a VPC configuration's status
    question: Is my VPC configuration still creating or has it failed?
  phrasing_ops: 4
  slug: amazon-bedrock-vpcconfigurations-api
- baseURL: https://bedrock-mantle.us-east-1.api.aws/v1
  baseurl_source: declared
  description: The Data Sources API from Amazon Bedrock — 2 operation(s) for data sources.
  name: Amazon Bedrock Data Sources API
  phrasing_intents:
  - id: CreateDataSource
    intent: Connect a data source to a knowledge base
    question: How do I connect a database or S3 bucket to a knowledge base?
  - id: ListDataSources
    intent: List data sources in a knowledge base
    question: Which data sources are connected to my knowledge base?
  - id: DeleteDataSource
    intent: Delete a data source from a knowledge base
    question: How do I remove a data source from a knowledge base?
  - id: GetDataSource
    intent: Get a data source's configuration
    question: What configuration is a specific data source using?
  - id: UpdateDataSource
    intent: Update a data source's configuration
    question: How do I rename a data source or change its deletion policy?
  phrasing_ops: 5
  slug: amazon-bedrock-data-sources-api
- baseURL: https://bedrock-mantle.us-east-1.api.aws/v1
  baseurl_source: declared
  description: The Knowledge Bases API from Amazon Bedrock — 4 operation(s) for knowledge bases.
  name: Amazon Bedrock Knowledge Bases API
  phrasing_intents:
  - id: AssociateAgentKnowledgeBase
    intent: Associate a knowledge base with an agent
    question: How do I connect a knowledge base to an agent so it can answer questions from my data?
  - id: ListAgentKnowledgeBases
    intent: List knowledge bases attached to an agent
    question: Which knowledge bases are currently attached to my agent?
  - id: CreateKnowledgeBase
    intent: Create a knowledge base
    question: How do I create a knowledge base so my agents can search my data?
  - id: ListKnowledgeBases
    intent: List knowledge bases in the account
    question: What knowledge bases exist in my account?
  - id: DeleteKnowledgeBase
    intent: Delete a knowledge base
    question: How do I delete a knowledge base I no longer need?
  - id: GetKnowledgeBase
    intent: Get a knowledge base
    question: How do I see the configuration of one knowledge base?
  - id: UpdateKnowledgeBase
    intent: Update a knowledge base's name, description and role
    question: Can I rename a knowledge base or change its description?
  - id: DisassociateAgentKnowledgeBase
    intent: Remove a knowledge base from an agent
    question: How do I detach a knowledge base from an agent?
  phrasing_ops: 10
  slug: amazon-bedrock-knowledge-bases-api
artifact_total: 476
collections:
- collection_type: postman
  name: Amazon Bedrock Converse API
  slug: postman-amazon-bedrock-converse-api
- collection_type: postman
  name: Amazon Bedrock Converse Custom Models API
  slug: postman-amazon-bedrock-custom-models-api
- collection_type: postman
  name: Amazon Bedrock Converse Foundation Models API
  slug: postman-amazon-bedrock-foundation-models-api
- collection_type: postman
  name: Amazon Bedrock Converse Inference API
  slug: postman-amazon-bedrock-inference-api
- collection_type: postman
  name: Amazon Bedrock Converse Model Customization API
  slug: postman-amazon-bedrock-model-customization-api
- collection_type: postman
  name: Amazon Bedrock Converse Provisioned Throughput API
  slug: postman-amazon-bedrock-provisioned-throughput-api
- collection_type: open
  name: Amazon Bedrock Converse API
  slug: open-amazon-bedrock-converse-api
- collection_type: open
  name: Amazon Bedrock Converse Custom Models API
  slug: open-amazon-bedrock-custom-models-api
- collection_type: open
  name: Amazon Bedrock Converse Foundation Models API
  slug: open-amazon-bedrock-foundation-models-api
- collection_type: open
  name: Amazon Bedrock Converse Inference API
  slug: open-amazon-bedrock-inference-api
- collection_type: open
  name: Amazon Bedrock Converse Model Customization API
  slug: open-amazon-bedrock-model-customization-api
- collection_type: open
  name: Amazon Bedrock Converse Provisioned Throughput API
  slug: open-amazon-bedrock-provisioned-throughput-api
- collection_type: open
  name: Amazon Bedrock Runtime API
  slug: open-amazon-bedrock-runtime
- collection_type: open
  name: Amazon Bedrock API
  slug: open-amazon-bedrock
common:
- group: design
  href: https://artifacts.apis.io/amazon-bedrock/rules/amazon-bedrock-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-bedrock-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-bedrock/rules/amazon-bedrock-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-bedrock-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-bedrock/vocabulary/amazon-bedrock-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-bedrock-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-bedrock/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-bedrock/data-model/amazon-bedrock-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-bedrock-data-model.yml
- group: operate
  href: https://artifacts.apis.io/amazon-bedrock/changelog/amazon-bedrock-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-bedrock-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-bedrock/conventions/amazon-bedrock-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-bedrock-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-bedrock/conventions/amazon-bedrock-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-bedrock-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-bedrock/lifecycle/amazon-bedrock-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-bedrock-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-bedrock/errors/amazon-bedrock-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-bedrock-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-bedrock/conformance/amazon-bedrock-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-bedrock-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-bedrock/llms/amazon-bedrock-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-bedrock-llms.txt
- group: build
  href: https://artifacts.apis.io/amazon-bedrock/mcp/amazon-bedrock-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amazon-bedrock-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amazon-bedrock/mcp/amazon-bedrock-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-bedrock-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-bedrock/well-known/amazon-bedrock-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-bedrock-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-bedrock/well-known/amazon-bedrock-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-bedrock-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-bedrock/hosts/amazon-bedrock-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-bedrock-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-bedrock/integrations/amazon-bedrock-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-bedrock-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-bedrock/vendors/amazon-bedrock-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-bedrock-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-bedrock/packages/amazon-bedrock-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-bedrock-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-bedrock/packages/amazon-bedrock-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-bedrock-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: auth
  href: https://artifacts.apis.io/amazon-bedrock/authentication/amazon-bedrock-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-bedrock-authentication.yml
- group: operate
  href: https://artifacts.apis.io/amazon-bedrock/rate-limits/amazon-bedrock-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-bedrock-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-bedrock/finops/amazon-bedrock-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-bedrock-finops.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-bedrock/plans/amazon-bedrock-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-bedrock-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/amazon-bedrock/capabilities/amazon-bedrock-capability-edges.yml
  title: Amazon Bedrock Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-bedrock-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-bedrock/overview
- group: agent
  href: https://artifacts.apis.io/amazon-bedrock/agentic-access/amazon-bedrock-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-bedrock-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-bedrock/security/amazon-bedrock-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-bedrock-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-bedrock/security/amazon-bedrock-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-bedrock-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-bedrock/security/amazon-bedrock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-bedrock-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/bedrock/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/bedrock/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/bedrock/pricing/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/bedrock/
- group: start
  title: ''
  type: Login
  url: https://console.aws.amazon.com/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/machine-learning/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/bedrock/faqs/
- group: start
  title: ''
  type: GettingStarted
  url: https://aws.amazon.com/bedrock/getting-started/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: commercial
  href: https://artifacts.apis.io/amazon-bedrock/terms/amazon-bedrock-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-bedrock-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-bedrock/privacy/amazon-bedrock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-bedrock-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-bedrock/compliance/amazon-bedrock-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-bedrock-compliance.yml
created: '2026-05-11'
description: Amazon Bedrock is a fully managed AWS service that makes high-performing foundation models from leading AI companies available through a unified API for building generative AI applications. It supports text and image generation, conversational AI, model customization and fine-tuning, retrieval-augmented generation (RAG) via knowledge bases, autonomous agents, guardrails for responsible AI, and provisioned throughput for production workloads. The Bedrock APIs are AWS regional service endpoints accessed over HTTPS using AWS Signature Version 4 (SigV4) authentication, typically via the AWS SDKs.
examples:
- key_count: 2
  name: Converse Example
  slug: converse-example
- key_count: 2
  name: Create Knowledge Base Example
  slug: create-knowledge-base-example
- key_count: 2
  name: Invoke Model Example
  slug: invoke-model-example
finops:
- has_sources: true
  method: derived
  name: Amazon Bedrock Finops
  primary_unit: ''
  service_category: ''
  slug: amazon-bedrock-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-bedrock.png
json_schemas:
- name: AddDatasetExamplesResponse
  property_count: 6
  slug: amazon-bedrock-add-dataset-examples-response
- name: AssociateAgentCollaboratorRequest
  property_count: 7
  slug: amazon-bedrock-associate-agent-collaborator-request
- name: BatchCreateMemoryRecordsInput
  property_count: 4
  slug: amazon-bedrock-batch-create-memory-records-input
- name: BatchCreateMemoryRecordsOutput
  property_count: 2
  slug: amazon-bedrock-batch-create-memory-records-output
- name: BatchDeleteAdvancedPromptOptimizationJobRequest
  property_count: 1
  slug: amazon-bedrock-batch-delete-advanced-prompt-optimization-job-request
- name: BatchDeleteAdvancedPromptOptimizationJobResponse
  property_count: 2
  slug: amazon-bedrock-batch-delete-advanced-prompt-optimization-job-response
- name: BatchDeleteEvaluationJobRequest
  property_count: 1
  slug: amazon-bedrock-batch-delete-evaluation-job-request
- name: BatchDeleteEvaluationJobResponse
  property_count: 2
  slug: amazon-bedrock-batch-delete-evaluation-job-response
- name: BatchDeleteMemoryRecordsOutput
  property_count: 2
  slug: amazon-bedrock-batch-delete-memory-records-output
- name: BatchPutGatewayRateLimitsRequest
  property_count: 3
  slug: amazon-bedrock-batch-put-gateway-rate-limits-request
- name: BatchUpdateMemoryRecordsOutput
  property_count: 2
  slug: amazon-bedrock-batch-update-memory-records-output
- name: BedrockAgentDeleteResourcePolicyRequest
  property_count: 2
  slug: amazon-bedrock-bedrock-agent-delete-resource-policy-request
- name: BedrockAgentDeleteResourcePolicyResponse
  property_count: 2
  slug: amazon-bedrock-bedrock-agent-delete-resource-policy-response
- name: BedrockAgentGetResourcePolicyResponse
  property_count: 3
  slug: amazon-bedrock-bedrock-agent-get-resource-policy-response
- name: BedrockAgentPutResourcePolicyRequest
  property_count: 3
  slug: amazon-bedrock-bedrock-agent-put-resource-policy-request
- name: BedrockAgentPutResourcePolicyResponse
  property_count: 2
  slug: amazon-bedrock-bedrock-agent-put-resource-policy-response
- name: CreateABTestRequest
  property_count: 10
  slug: amazon-bedrock-create-abtest-request
- name: CreateABTestResponse
  property_count: 6
  slug: amazon-bedrock-create-abtest-response
- name: CreateAdvancedPromptOptimizationJobRequest
  property_count: 8
  slug: amazon-bedrock-create-advanced-prompt-optimization-job-request
- name: CreateAgentActionGroupRequest
  property_count: 11
  slug: amazon-bedrock-create-agent-action-group-request
- name: CreateAgentAliasRequest
  property_count: 6
  slug: amazon-bedrock-create-agent-alias-request
- name: CreateAgentRequest
  property_count: 15
  slug: amazon-bedrock-create-agent-request
- name: CreateAutomatedReasoningPolicyRequest
  property_count: 6
  slug: amazon-bedrock-create-automated-reasoning-policy-request
- name: CreateAutomatedReasoningPolicyResponse
  property_count: 7
  slug: amazon-bedrock-create-automated-reasoning-policy-response
- name: CreateAutomatedReasoningPolicyTestCaseRequest
  property_count: 6
  slug: amazon-bedrock-create-automated-reasoning-policy-test-case-request
- name: CreateBlueprintRequest
  property_count: 7
  slug: amazon-bedrock-create-blueprint-request
- name: CreateBrowserProfileRequest
  property_count: 4
  slug: amazon-bedrock-create-browser-profile-request
- name: CreateBrowserProfileResponse
  property_count: 4
  slug: amazon-bedrock-create-browser-profile-response
- name: CreateBrowserRequest
  property_count: 11
  slug: amazon-bedrock-create-browser-request
- name: CreateBrowserResponse
  property_count: 4
  slug: amazon-bedrock-create-browser-response
- name: CreateCapacityProviderInput
  property_count: 6
  slug: amazon-bedrock-create-capacity-provider-input
- name: CreateCapacityProviderOutput
  property_count: 4
  slug: amazon-bedrock-create-capacity-provider-output
- name: CreateCodeInterpreterRequest
  property_count: 8
  slug: amazon-bedrock-create-code-interpreter-request
- name: CreateCodeInterpreterResponse
  property_count: 4
  slug: amazon-bedrock-create-code-interpreter-response
- name: CreateConfigurationBundleRequest
  property_count: 9
  slug: amazon-bedrock-create-configuration-bundle-request
- name: CreateConfigurationBundleResponse
  property_count: 4
  slug: amazon-bedrock-create-configuration-bundle-response
- name: CreateConsentPortalResponse
  property_count: 12
  slug: amazon-bedrock-create-consent-portal-response
- name: CreateDataAutomationLibraryRequest
  property_count: 5
  slug: amazon-bedrock-create-data-automation-library-request
- name: CreateDataAutomationProjectRequest
  property_count: 11
  slug: amazon-bedrock-create-data-automation-project-request
- name: CreateDataAutomationProjectResponse
  property_count: 3
  slug: amazon-bedrock-create-data-automation-project-response
- name: CreateDatasetRequest
  property_count: 7
  slug: amazon-bedrock-create-dataset-request
- name: CreateDatasetResponse
  property_count: 4
  slug: amazon-bedrock-create-dataset-response
- name: CreateEvaluationJobRequest
  property_count: 10
  slug: amazon-bedrock-create-evaluation-job-request
- name: CreateEvaluatorRequest
  property_count: 7
  slug: amazon-bedrock-create-evaluator-request
- name: CreateEvaluatorResponse
  property_count: 4
  slug: amazon-bedrock-create-evaluator-response
- name: CreateEventInput
  property_count: 10
  slug: amazon-bedrock-create-event-input
- name: CreateFlowAliasRequest
  property_count: 7
  slug: amazon-bedrock-create-flow-alias-request
- name: CreateFlowAliasResponse
  property_count: 9
  slug: amazon-bedrock-create-flow-alias-response
- name: CreateFlowRequest
  property_count: 7
  slug: amazon-bedrock-create-flow-request
- name: CreateFlowResponse
  property_count: 11
  slug: amazon-bedrock-create-flow-response
- name: CreateGatewayRateLimitRequest
  property_count: 6
  slug: amazon-bedrock-create-gateway-rate-limit-request
- name: CreateGatewayRateLimitResponse
  property_count: 8
  slug: amazon-bedrock-create-gateway-rate-limit-response
- name: CreateGatewayRequest
  property_count: 14
  slug: amazon-bedrock-create-gateway-request
- name: CreateGatewayResponse
  property_count: 23
  slug: amazon-bedrock-create-gateway-response
- name: CreateGuardrailRequest
  property_count: 14
  slug: amazon-bedrock-create-guardrail-request
- name: CreateGuardrailResponse
  property_count: 4
  slug: amazon-bedrock-create-guardrail-response
- name: CreateGuardrailVersionRequest
  property_count: 3
  slug: amazon-bedrock-create-guardrail-version-request
- name: CreateHarnessEndpointRequest
  property_count: 6
  slug: amazon-bedrock-create-harness-endpoint-request
- name: CreateHarnessRequest
  property_count: 19
  slug: amazon-bedrock-create-harness-request
- name: CreateInferenceProfileRequest
  property_count: 5
  slug: amazon-bedrock-create-inference-profile-request
- name: CreateInferenceProfileResponse
  property_count: 2
  slug: amazon-bedrock-create-inference-profile-response
- name: CreateInvocationRequest
  property_count: 3
  slug: amazon-bedrock-create-invocation-request
- name: CreateMarketplaceModelEndpointRequest
  property_count: 6
  slug: amazon-bedrock-create-marketplace-model-endpoint-request
- name: CreateMemoryInput
  property_count: 11
  slug: amazon-bedrock-create-memory-input
- name: CreateModelCopyJobRequest
  property_count: 5
  slug: amazon-bedrock-create-model-copy-job-request
- name: CreateModelCopyJobResponse
  property_count: 1
  slug: amazon-bedrock-create-model-copy-job-response
- name: CreateModelImportJobRequest
  property_count: 9
  slug: amazon-bedrock-create-model-import-job-request
- name: CreateModelImportJobResponse
  property_count: 1
  slug: amazon-bedrock-create-model-import-job-response
- name: CreateModelInvocationJobRequest
  property_count: 10
  slug: amazon-bedrock-create-model-invocation-job-request
- name: CreateOnlineEvaluationConfigRequest
  property_count: 12
  slug: amazon-bedrock-create-online-evaluation-config-request
- name: CreateOnlineEvaluationConfigResponse
  property_count: 7
  slug: amazon-bedrock-create-online-evaluation-config-response
- name: CreatePaymentConnectorRequest
  property_count: 7
  slug: amazon-bedrock-create-payment-connector-request
- name: CreatePaymentConnectorResponse
  property_count: 8
  slug: amazon-bedrock-create-payment-connector-response
- name: CreatePaymentManagerRequest
  property_count: 8
  slug: amazon-bedrock-create-payment-manager-request
- name: CreatePaymentManagerResponse
  property_count: 11
  slug: amazon-bedrock-create-payment-manager-response
- name: CreatePolicyEngineRequest
  property_count: 5
  slug: amazon-bedrock-create-policy-engine-request
- name: CreatePolicyEngineResponse
  property_count: 9
  slug: amazon-bedrock-create-policy-engine-response
- name: CreatePolicyRequest
  property_count: 7
  slug: amazon-bedrock-create-policy-request
- name: CreatePolicyResponse
  property_count: 11
  slug: amazon-bedrock-create-policy-response
- name: CreatePromptRequest
  property_count: 7
  slug: amazon-bedrock-create-prompt-request
- name: CreatePromptResponse
  property_count: 10
  slug: amazon-bedrock-create-prompt-response
- name: CreatePromptRouterRequest
  property_count: 7
  slug: amazon-bedrock-create-prompt-router-request
- name: CreatePromptRouterResponse
  property_count: 1
  slug: amazon-bedrock-create-prompt-router-response
- name: CreateProvisionedModelThroughputRequest
  property_count: 6
  slug: amazon-bedrock-create-provisioned-model-throughput-request
- name: DeleteAgentActionGroupRequest
  property_count: 4
  slug: amazon-bedrock-delete-agent-action-group-request
- name: DeleteAgentAliasResponse
  property_count: 3
  slug: amazon-bedrock-delete-agent-alias-response
- name: DeleteAgentMemoryRequest
  property_count: 4
  slug: amazon-bedrock-delete-agent-memory-request
- name: DeleteAgentVersionRequest
  property_count: 3
  slug: amazon-bedrock-delete-agent-version-request
- name: DeleteAgentVersionResponse
  property_count: 3
  slug: amazon-bedrock-delete-agent-version-response
- name: DeleteAutomatedReasoningPolicyBuildWorkflowRequest
  property_count: 3
  slug: amazon-bedrock-delete-automated-reasoning-policy-build-workflow-request
- name: DeleteAutomatedReasoningPolicyBuildWorkflowResponse
  property_count: 0
  slug: amazon-bedrock-delete-automated-reasoning-policy-build-workflow-response
- name: DeleteAutomatedReasoningPolicyRequest
  property_count: 2
  slug: amazon-bedrock-delete-automated-reasoning-policy-request
- name: DeleteAutomatedReasoningPolicyTestCaseRequest
  property_count: 3
  slug: amazon-bedrock-delete-automated-reasoning-policy-test-case-request
- name: DeleteBatchEvaluationResponse
  property_count: 3
  slug: amazon-bedrock-delete-batch-evaluation-response
- name: DeleteBlueprintRequest
  property_count: 2
  slug: amazon-bedrock-delete-blueprint-request
- name: DeleteBrowserProfileResponse
  property_count: 5
  slug: amazon-bedrock-delete-browser-profile-response
- name: DeleteBrowserResponse
  property_count: 3
  slug: amazon-bedrock-delete-browser-response
- name: DeleteCodeInterpreterResponse
  property_count: 3
  slug: amazon-bedrock-delete-code-interpreter-response
- name: DeleteDataAutomationLibraryRequest
  property_count: 1
  slug: amazon-bedrock-delete-data-automation-library-request
- name: DeleteDatasetExamplesRequest
  property_count: 3
  slug: amazon-bedrock-delete-dataset-examples-request
- name: DeleteDatasetExamplesResponse
  property_count: 5
  slug: amazon-bedrock-delete-dataset-examples-response
- name: DeleteDatasetResponse
  property_count: 5
  slug: amazon-bedrock-delete-dataset-response
- name: DeleteEnforcedGuardrailConfigurationRequest
  property_count: 1
  slug: amazon-bedrock-delete-enforced-guardrail-configuration-request
- name: DeleteEnforcedGuardrailConfigurationResponse
  property_count: 0
  slug: amazon-bedrock-delete-enforced-guardrail-configuration-response
- name: DeleteEventInput
  property_count: 4
  slug: amazon-bedrock-delete-event-input
- name: DeleteEventOutput
  property_count: 1
  slug: amazon-bedrock-delete-event-output
- name: DeleteHarnessEndpointRequest
  property_count: 3
  slug: amazon-bedrock-delete-harness-endpoint-request
- name: DeleteHarnessRequest
  property_count: 3
  slug: amazon-bedrock-delete-harness-request
- name: DeleteImportedModelRequest
  property_count: 1
  slug: amazon-bedrock-delete-imported-model-request
- name: DeleteImportedModelResponse
  property_count: 0
  slug: amazon-bedrock-delete-imported-model-response
- name: DeleteInferenceProfileRequest
  property_count: 1
  slug: amazon-bedrock-delete-inference-profile-request
- name: DeleteKnowledgeBaseDocumentsRequest
  property_count: 4
  slug: amazon-bedrock-delete-knowledge-base-documents-request
- name: DeleteMarketplaceModelEndpointRequest
  property_count: 1
  slug: amazon-bedrock-delete-marketplace-model-endpoint-request
- name: DeleteMemoryRecordInput
  property_count: 3
  slug: amazon-bedrock-delete-memory-record-input
- name: DeleteModelInvocationLoggingConfigurationRequest
  property_count: 0
  slug: amazon-bedrock-delete-model-invocation-logging-configuration-request
- name: DeleteModelInvocationLoggingConfigurationResponse
  property_count: 0
  slug: amazon-bedrock-delete-model-invocation-logging-configuration-response
- name: DeleteOnlineEvaluationConfigResponse
  property_count: 3
  slug: amazon-bedrock-delete-online-evaluation-config-response
- name: DeletePaymentConnectorRequest
  property_count: 3
  slug: amazon-bedrock-delete-payment-connector-request
- name: DeletePolicyEngineResponse
  property_count: 9
  slug: amazon-bedrock-delete-policy-engine-response
- name: DeletePolicyResponse
  property_count: 11
  slug: amazon-bedrock-delete-policy-response
- name: DeletePromptRouterRequest
  property_count: 1
  slug: amazon-bedrock-delete-prompt-router-request
- name: DeleteProvisionedModelThroughputRequest
  property_count: 1
  slug: amazon-bedrock-delete-provisioned-model-throughput-request
- name: DisassociateAgentCollaboratorRequest
  property_count: 3
  slug: amazon-bedrock-disassociate-agent-collaborator-request
- name: EvaluateRequest
  property_count: 4
  slug: amazon-bedrock-evaluate-request
- name: GetABTestResponse
  property_count: 19
  slug: amazon-bedrock-get-abtest-response
- name: GetAdvancedPromptOptimizationJobResponse
  property_count: 11
  slug: amazon-bedrock-get-advanced-prompt-optimization-job-response
- name: GetAgentActionGroupRequest
  property_count: 3
  slug: amazon-bedrock-get-agent-action-group-request
- name: GetAgentAliasRequest
  property_count: 2
  slug: amazon-bedrock-get-agent-alias-request
- name: GetAgentCardRequest
  property_count: 3
  slug: amazon-bedrock-get-agent-card-request
- name: GetAgentCollaboratorRequest
  property_count: 3
  slug: amazon-bedrock-get-agent-collaborator-request
- name: GetAgentMemoryRequest
  property_count: 6
  slug: amazon-bedrock-get-agent-memory-request
- name: GetAgentMemoryResponse
  property_count: 2
  slug: amazon-bedrock-get-agent-memory-response
- name: GetAgentVersionRequest
  property_count: 2
  slug: amazon-bedrock-get-agent-version-request
- name: GetAgentVersionResponse
  property_count: 1
  slug: amazon-bedrock-get-agent-version-response
- name: GetAsyncInvokeRequest
  property_count: 1
  slug: amazon-bedrock-get-async-invoke-request
- name: GetAsyncInvokeResponse
  property_count: 9
  slug: amazon-bedrock-get-async-invoke-response
- name: GetAutomatedReasoningPolicyBuildWorkflowRequest
  property_count: 2
  slug: amazon-bedrock-get-automated-reasoning-policy-build-workflow-request
- name: GetAutomatedReasoningPolicyBuildWorkflowResponse
  property_count: 9
  slug: amazon-bedrock-get-automated-reasoning-policy-build-workflow-response
- name: GetAutomatedReasoningPolicyResponse
  property_count: 9
  slug: amazon-bedrock-get-automated-reasoning-policy-response
- name: GetAutomatedReasoningPolicyTestCaseRequest
  property_count: 2
  slug: amazon-bedrock-get-automated-reasoning-policy-test-case-request
- name: GetBatchEvaluationResponse
  property_count: 18
  slug: amazon-bedrock-get-batch-evaluation-response
- name: GetBlueprintRequest
  property_count: 3
  slug: amazon-bedrock-get-blueprint-request
- name: GetBrowserProfileResponse
  property_count: 10
  slug: amazon-bedrock-get-browser-profile-response
- name: GetBrowserResponse
  property_count: 15
  slug: amazon-bedrock-get-browser-response
- name: GetCapacityProviderOutput
  property_count: 11
  slug: amazon-bedrock-get-capacity-provider-output
- name: GetCodeInterpreterResponse
  property_count: 12
  slug: amazon-bedrock-get-code-interpreter-response
- name: GetConfigurationBundleResponse
  property_count: 10
  slug: amazon-bedrock-get-configuration-bundle-response
- name: GetConsentPortalResponse
  property_count: 12
  slug: amazon-bedrock-get-consent-portal-response
- name: GetDataAutomationLibraryIngestionJobRequest
  property_count: 2
  slug: amazon-bedrock-get-data-automation-library-ingestion-job-request
- name: GetDataAutomationLibraryIngestionJobResponse
  property_count: 1
  slug: amazon-bedrock-get-data-automation-library-ingestion-job-response
- name: GetDataAutomationLibraryRequest
  property_count: 1
  slug: amazon-bedrock-get-data-automation-library-request
- name: GetDataAutomationProjectRequest
  property_count: 2
  slug: amazon-bedrock-get-data-automation-project-request
- name: GetDatasetResponse
  property_count: 16
  slug: amazon-bedrock-get-dataset-response
- name: GetEvaluationJobResponse
  property_count: 14
  slug: amazon-bedrock-get-evaluation-job-response
- name: GetEvaluatorRequest
  property_count: 2
  slug: amazon-bedrock-get-evaluator-request
- name: GetEvaluatorResponse
  property_count: 13
  slug: amazon-bedrock-get-evaluator-response
- name: GetEventInput
  property_count: 4
  slug: amazon-bedrock-get-event-input
- name: GetFlowAliasResponse
  property_count: 9
  slug: amazon-bedrock-get-flow-alias-response
- name: GetFlowExecutionRequest
  property_count: 3
  slug: amazon-bedrock-get-flow-execution-request
- name: GetFlowExecutionResponse
  property_count: 8
  slug: amazon-bedrock-get-flow-execution-response
- name: GetFlowResponse
  property_count: 12
  slug: amazon-bedrock-get-flow-response
- name: GetGatewayRateLimitResponse
  property_count: 8
  slug: amazon-bedrock-get-gateway-rate-limit-response
- name: GetGatewayResponse
  property_count: 23
  slug: amazon-bedrock-get-gateway-response
- name: GetGuardrailResponse
  property_count: 20
  slug: amazon-bedrock-get-guardrail-response
- name: GetHarnessEndpointRequest
  property_count: 2
  slug: amazon-bedrock-get-harness-endpoint-request
- name: GetHarnessRequest
  property_count: 2
  slug: amazon-bedrock-get-harness-request
- name: GetImportedModelRequest
  property_count: 1
  slug: amazon-bedrock-get-imported-model-request
- name: GetImportedModelResponse
  property_count: 10
  slug: amazon-bedrock-get-imported-model-response
- name: GetInferenceProfileResponse
  property_count: 9
  slug: amazon-bedrock-get-inference-profile-response
- name: GetIngestionJobRequest
  property_count: 3
  slug: amazon-bedrock-get-ingestion-job-request
- name: GetIngestionJobResponse
  property_count: 1
  slug: amazon-bedrock-get-ingestion-job-response
- name: GetInvocationStepRequest
  property_count: 3
  slug: amazon-bedrock-get-invocation-step-request
- name: GetInvocationStepResponse
  property_count: 1
  slug: amazon-bedrock-get-invocation-step-response
- name: GetKnowledgeBaseDocumentsRequest
  property_count: 3
  slug: amazon-bedrock-get-knowledge-base-documents-request
- name: GetKnowledgeBaseDocumentsResponse
  property_count: 1
  slug: amazon-bedrock-get-knowledge-base-documents-response
- name: GetMarketplaceModelEndpointRequest
  property_count: 1
  slug: amazon-bedrock-get-marketplace-model-endpoint-request
- name: GetModelCopyJobRequest
  property_count: 1
  slug: amazon-bedrock-get-model-copy-job-request
- name: GetModelCopyJobResponse
  property_count: 11
  slug: amazon-bedrock-get-model-copy-job-response
- name: GetModelImportJobRequest
  property_count: 1
  slug: amazon-bedrock-get-model-import-job-request
- name: GetModelImportJobResponse
  property_count: 13
  slug: amazon-bedrock-get-model-import-job-response
- name: GetModelInvocationJobResponse
  property_count: 20
  slug: amazon-bedrock-get-model-invocation-job-response
- name: GetModelInvocationLoggingConfigurationRequest
  property_count: 0
  slug: amazon-bedrock-get-model-invocation-logging-configuration-request
- name: GetModelInvocationLoggingConfigurationResponse
  property_count: 1
  slug: amazon-bedrock-get-model-invocation-logging-configuration-response
- name: GetOauth2CredentialProviderResponse
  property_count: 12
  slug: amazon-bedrock-get-oauth2-credential-provider-response
- name: GetOnlineEvaluationConfigResponse
  property_count: 16
  slug: amazon-bedrock-get-online-evaluation-config-response
- name: GetPaymentConnectorResponse
  property_count: 11
  slug: amazon-bedrock-get-payment-connector-response
- name: GetPaymentManagerResponse
  property_count: 13
  slug: amazon-bedrock-get-payment-manager-response
- name: GetPolicyEngineResponse
  property_count: 9
  slug: amazon-bedrock-get-policy-engine-response
- name: GetPolicyGenerationRequest
  property_count: 2
  slug: amazon-bedrock-get-policy-generation-request
- name: GetPolicyGenerationResponse
  property_count: 10
  slug: amazon-bedrock-get-policy-generation-response
- name: GetPolicyResponse
  property_count: 11
  slug: amazon-bedrock-get-policy-response
- name: GetPromptResponse
  property_count: 10
  slug: amazon-bedrock-get-prompt-response
- name: GetPromptRouterResponse
  property_count: 10
  slug: amazon-bedrock-get-prompt-router-response
- name: GetProvisionedModelThroughputResponse
  property_count: 13
  slug: amazon-bedrock-get-provisioned-model-throughput-response
- name: GetResourceOauth2TokenRequest
  property_count: 11
  slug: amazon-bedrock-get-resource-oauth2-token-request
- name: IngestKnowledgeBaseDocumentsRequest
  property_count: 4
  slug: amazon-bedrock-ingest-knowledge-base-documents-request
- name: InvokeAgentRequest
  property_count: 12
  slug: amazon-bedrock-invoke-agent-request
- name: InvokeAgentRuntimeCommandRequest
  property_count: 11
  slug: amazon-bedrock-invoke-agent-runtime-command-request
- name: InvokeAgentRuntimeRequest
  property_count: 16
  slug: amazon-bedrock-invoke-agent-runtime-request
- name: InvokeAgentRuntimeResponse
  property_count: 11
  slug: amazon-bedrock-invoke-agent-runtime-response
- name: InvokeDataAutomationLibraryIngestionJobRequest
  property_count: 8
  slug: amazon-bedrock-invoke-data-automation-library-ingestion-job-request
- name: InvokeDataAutomationLibraryIngestionJobResponse
  property_count: 1
  slug: amazon-bedrock-invoke-data-automation-library-ingestion-job-response
- name: InvokeFlowRequest
  property_count: 6
  slug: amazon-bedrock-invoke-flow-request
- name: InvokeHarnessRequest
  property_count: 18
  slug: amazon-bedrock-invoke-harness-request
- name: InvokeInlineAgentRequest
  property_count: 22
  slug: amazon-bedrock-invoke-inline-agent-request
- name: ListABTestsRequest
  property_count: 2
  slug: amazon-bedrock-list-abtests-request
- name: ListAdvancedPromptOptimizationJobsRequest
  property_count: 4
  slug: amazon-bedrock-list-advanced-prompt-optimization-jobs-request
- name: ListAdvancedPromptOptimizationJobsResponse
  property_count: 2
  slug: amazon-bedrock-list-advanced-prompt-optimization-jobs-response
- name: ListAgentActionGroupsRequest
  property_count: 4
  slug: amazon-bedrock-list-agent-action-groups-request
- name: ListAgentActionGroupsResponse
  property_count: 2
  slug: amazon-bedrock-list-agent-action-groups-response
- name: ListAgentAliasesRequest
  property_count: 3
  slug: amazon-bedrock-list-agent-aliases-request
- name: ListAgentAliasesResponse
  property_count: 2
  slug: amazon-bedrock-list-agent-aliases-response
- name: ListAgentCollaboratorsRequest
  property_count: 4
  slug: amazon-bedrock-list-agent-collaborators-request
- name: ListAgentCollaboratorsResponse
  property_count: 2
  slug: amazon-bedrock-list-agent-collaborators-response
- name: ListAgentVersionsRequest
  property_count: 3
  slug: amazon-bedrock-list-agent-versions-request
- name: ListAgentVersionsResponse
  property_count: 2
  slug: amazon-bedrock-list-agent-versions-response
- name: ListAgentsRequest
  property_count: 2
  slug: amazon-bedrock-list-agents-request
- name: ListAgentsResponse
  property_count: 2
  slug: amazon-bedrock-list-agents-response
- name: ListAsyncInvokesRequest
  property_count: 7
  slug: amazon-bedrock-list-async-invokes-request
- name: ListAsyncInvokesResponse
  property_count: 2
  slug: amazon-bedrock-list-async-invokes-response
- name: ListAutomatedReasoningPolicyBuildWorkflowsRequest
  property_count: 3
  slug: amazon-bedrock-list-automated-reasoning-policy-build-workflows-request
- name: ListAutomatedReasoningPolicyBuildWorkflowsResponse
  property_count: 2
  slug: amazon-bedrock-list-automated-reasoning-policy-build-workflows-response
- name: ListAutomatedReasoningPolicyTestCasesRequest
  property_count: 3
  slug: amazon-bedrock-list-automated-reasoning-policy-test-cases-request
- name: ListAutomatedReasoningPolicyTestCasesResponse
  property_count: 2
  slug: amazon-bedrock-list-automated-reasoning-policy-test-cases-response
- name: ListBatchEvaluationsRequest
  property_count: 2
  slug: amazon-bedrock-list-batch-evaluations-request
- name: ListBlueprintsRequest
  property_count: 6
  slug: amazon-bedrock-list-blueprints-request
- name: ListBlueprintsResponse
  property_count: 2
  slug: amazon-bedrock-list-blueprints-response
- name: ListBrowserProfilesRequest
  property_count: 3
  slug: amazon-bedrock-list-browser-profiles-request
- name: ListBrowserProfilesResponse
  property_count: 2
  slug: amazon-bedrock-list-browser-profiles-response
- name: ListBrowsersRequest
  property_count: 3
  slug: amazon-bedrock-list-browsers-request
- name: ListBrowsersResponse
  property_count: 2
  slug: amazon-bedrock-list-browsers-response
- name: ListCapacityProvidersInput
  property_count: 2
  slug: amazon-bedrock-list-capacity-providers-input
- name: ListCodeInterpretersRequest
  property_count: 3
  slug: amazon-bedrock-list-code-interpreters-request
- name: ListCodeInterpretersResponse
  property_count: 2
  slug: amazon-bedrock-list-code-interpreters-response
- name: ListConfigurationBundlesRequest
  property_count: 2
  slug: amazon-bedrock-list-configuration-bundles-request
- name: ListDataAutomationLibrariesRequest
  property_count: 3
  slug: amazon-bedrock-list-data-automation-libraries-request
- name: ListDataAutomationLibrariesResponse
  property_count: 2
  slug: amazon-bedrock-list-data-automation-libraries-response
- name: ListDataAutomationLibraryIngestionJobsRequest
  property_count: 3
  slug: amazon-bedrock-list-data-automation-library-ingestion-jobs-request
- name: ListDataAutomationLibraryIngestionJobsResponse
  property_count: 2
  slug: amazon-bedrock-list-data-automation-library-ingestion-jobs-response
- name: ListDataAutomationProjectsRequest
  property_count: 6
  slug: amazon-bedrock-list-data-automation-projects-request
- name: ListDatasetExamplesResponse
  property_count: 4
  slug: amazon-bedrock-list-dataset-examples-response
- name: ListEnforcedGuardrailsConfigurationRequest
  property_count: 1
  slug: amazon-bedrock-list-enforced-guardrails-configuration-request
- name: ListEnforcedGuardrailsConfigurationResponse
  property_count: 2
  slug: amazon-bedrock-list-enforced-guardrails-configuration-response
- name: ListEvaluationJobsRequest
  property_count: 9
  slug: amazon-bedrock-list-evaluation-jobs-request
- name: ListEvaluationJobsResponse
  property_count: 2
  slug: amazon-bedrock-list-evaluation-jobs-response
- name: ListFlowExecutionEventsRequest
  property_count: 6
  slug: amazon-bedrock-list-flow-execution-events-request
- name: ListFlowExecutionEventsResponse
  property_count: 2
  slug: amazon-bedrock-list-flow-execution-events-response
- name: ListFlowExecutionsRequest
  property_count: 4
  slug: amazon-bedrock-list-flow-executions-request
- name: ListFlowExecutionsResponse
  property_count: 2
  slug: amazon-bedrock-list-flow-executions-response
- name: ListFlowsRequest
  property_count: 2
  slug: amazon-bedrock-list-flows-request
- name: ListGatewayRateLimitsRequest
  property_count: 3
  slug: amazon-bedrock-list-gateway-rate-limits-request
- name: ListGatewaysRequest
  property_count: 2
  slug: amazon-bedrock-list-gateways-request
- name: ListGuardrailsRequest
  property_count: 3
  slug: amazon-bedrock-list-guardrails-request
- name: ListHarnessEndpointsRequest
  property_count: 3
  slug: amazon-bedrock-list-harness-endpoints-request
- name: ListHarnessEndpointsResponse
  property_count: 2
  slug: amazon-bedrock-list-harness-endpoints-response
- name: ListHarnessesResponse
  property_count: 2
  slug: amazon-bedrock-list-harnesses-response
- name: ListImportedModelsRequest
  property_count: 7
  slug: amazon-bedrock-list-imported-models-request
- name: ListImportedModelsResponse
  property_count: 2
  slug: amazon-bedrock-list-imported-models-response
- name: ListInferenceProfilesRequest
  property_count: 3
  slug: amazon-bedrock-list-inference-profiles-request
- name: ListInferenceProfilesResponse
  property_count: 2
  slug: amazon-bedrock-list-inference-profiles-response
- name: ListIngestionJobsRequest
  property_count: 6
  slug: amazon-bedrock-list-ingestion-jobs-request
- name: ListIngestionJobsResponse
  property_count: 2
  slug: amazon-bedrock-list-ingestion-jobs-response
- name: ListInvocationStepsRequest
  property_count: 4
  slug: amazon-bedrock-list-invocation-steps-request
- name: ListInvocationStepsResponse
  property_count: 2
  slug: amazon-bedrock-list-invocation-steps-response
- name: ListInvocationsRequest
  property_count: 3
  slug: amazon-bedrock-list-invocations-request
- name: ListInvocationsResponse
  property_count: 2
  slug: amazon-bedrock-list-invocations-response
- name: ListKnowledgeBaseDocumentsRequest
  property_count: 4
  slug: amazon-bedrock-list-knowledge-base-documents-request
- name: ListKnowledgeBaseDocumentsResponse
  property_count: 2
  slug: amazon-bedrock-list-knowledge-base-documents-response
- name: ListMarketplaceModelEndpointsRequest
  property_count: 3
  slug: amazon-bedrock-list-marketplace-model-endpoints-request
- name: ListMarketplaceModelEndpointsResponse
  property_count: 2
  slug: amazon-bedrock-list-marketplace-model-endpoints-response
- name: ListMemoriesInput
  property_count: 2
  slug: amazon-bedrock-list-memories-input
- name: ListMemoriesOutput
  property_count: 2
  slug: amazon-bedrock-list-memories-output
- name: ListMemoryRecordsInput
  property_count: 7
  slug: amazon-bedrock-list-memory-records-input
- name: ListModelCopyJobsRequest
  property_count: 10
  slug: amazon-bedrock-list-model-copy-jobs-request
- name: ListModelCopyJobsResponse
  property_count: 2
  slug: amazon-bedrock-list-model-copy-jobs-response
- name: ListModelImportJobsRequest
  property_count: 8
  slug: amazon-bedrock-list-model-import-jobs-request
- name: ListModelImportJobsResponse
  property_count: 2
  slug: amazon-bedrock-list-model-import-jobs-response
- name: ListModelInvocationJobsRequest
  property_count: 8
  slug: amazon-bedrock-list-model-invocation-jobs-request
- name: ListPolicyEnginesResponse
  property_count: 2
  slug: amazon-bedrock-list-policy-engines-response
- name: ListPolicyGenerationsRequest
  property_count: 3
  slug: amazon-bedrock-list-policy-generations-request
- name: ListPolicyGenerationsResponse
  property_count: 2
  slug: amazon-bedrock-list-policy-generations-response
- name: ListPromptRoutersRequest
  property_count: 3
  slug: amazon-bedrock-list-prompt-routers-request
- name: ListPromptRoutersResponse
  property_count: 2
  slug: amazon-bedrock-list-prompt-routers-response
- name: ListPromptsRequest
  property_count: 3
  slug: amazon-bedrock-list-prompts-request
- name: ListProvisionedModelThroughputsRequest
  property_count: 9
  slug: amazon-bedrock-list-provisioned-model-throughputs-request
- name: ListProvisionedModelThroughputsResponse
  property_count: 2
  slug: amazon-bedrock-list-provisioned-model-throughputs-response
- name: Amazon Bedrock Foundation Model
  property_count: 10
  slug: amazon-bedrock-model
- name: PrepareAgentResponse
  property_count: 4
  slug: amazon-bedrock-prepare-agent-response
- name: ProcessPaymentResponse
  property_count: 9
  slug: amazon-bedrock-process-payment-response
- name: PutEnforcedGuardrailConfigurationRequest
  property_count: 2
  slug: amazon-bedrock-put-enforced-guardrail-configuration-request
- name: PutEnforcedGuardrailConfigurationResponse
  property_count: 3
  slug: amazon-bedrock-put-enforced-guardrail-configuration-response
- name: PutInvocationStepRequest
  property_count: 5
  slug: amazon-bedrock-put-invocation-step-request
- name: PutInvocationStepResponse
  property_count: 1
  slug: amazon-bedrock-put-invocation-step-response
- name: PutModelInvocationLoggingConfigurationRequest
  property_count: 1
  slug: amazon-bedrock-put-model-invocation-logging-configuration-request
- name: PutModelInvocationLoggingConfigurationResponse
  property_count: 0
  slug: amazon-bedrock-put-model-invocation-logging-configuration-response
- name: PutResourcePolicyRequest
  property_count: 2
  slug: amazon-bedrock-put-resource-policy-request
- name: StartAsyncInvokeRequest
  property_count: 5
  slug: amazon-bedrock-start-async-invoke-request
- name: StartAsyncInvokeResponse
  property_count: 1
  slug: amazon-bedrock-start-async-invoke-response
- name: StartBatchEvaluationRequest
  property_count: 10
  slug: amazon-bedrock-start-batch-evaluation-request
- name: StartBatchEvaluationResponse
  property_count: 11
  slug: amazon-bedrock-start-batch-evaluation-response
- name: StartFlowExecutionRequest
  property_count: 5
  slug: amazon-bedrock-start-flow-execution-request
- name: StartFlowExecutionResponse
  property_count: 1
  slug: amazon-bedrock-start-flow-execution-response
- name: StartIngestionJobRequest
  property_count: 4
  slug: amazon-bedrock-start-ingestion-job-request
- name: StartIngestionJobResponse
  property_count: 1
  slug: amazon-bedrock-start-ingestion-job-response
- name: StartPolicyGenerationRequest
  property_count: 5
  slug: amazon-bedrock-start-policy-generation-request
- name: StartPolicyGenerationResponse
  property_count: 10
  slug: amazon-bedrock-start-policy-generation-response
- name: StopBatchEvaluationResponse
  property_count: 4
  slug: amazon-bedrock-stop-batch-evaluation-response
- name: StopEvaluationJobRequest
  property_count: 1
  slug: amazon-bedrock-stop-evaluation-job-request
- name: StopFlowExecutionRequest
  property_count: 3
  slug: amazon-bedrock-stop-flow-execution-request
- name: StopFlowExecutionResponse
  property_count: 2
  slug: amazon-bedrock-stop-flow-execution-response
- name: StopIngestionJobRequest
  property_count: 3
  slug: amazon-bedrock-stop-ingestion-job-request
- name: StopModelInvocationJobRequest
  property_count: 1
  slug: amazon-bedrock-stop-model-invocation-job-request
- name: UpdateABTestRequest
  property_count: 9
  slug: amazon-bedrock-update-abtest-request
- name: UpdateABTestResponse
  property_count: 5
  slug: amazon-bedrock-update-abtest-response
- name: UpdateAgentActionGroupRequest
  property_count: 11
  slug: amazon-bedrock-update-agent-action-group-request
- name: UpdateAgentAliasRequest
  property_count: 6
  slug: amazon-bedrock-update-agent-alias-request
- name: UpdateAgentCollaboratorRequest
  property_count: 7
  slug: amazon-bedrock-update-agent-collaborator-request
- name: UpdateAgentRequest
  property_count: 14
  slug: amazon-bedrock-update-agent-request
- name: UpdateAutomatedReasoningPolicyRequest
  property_count: 4
  slug: amazon-bedrock-update-automated-reasoning-policy-request
- name: UpdateAutomatedReasoningPolicyResponse
  property_count: 4
  slug: amazon-bedrock-update-automated-reasoning-policy-response
- name: UpdateAutomatedReasoningPolicyTestCaseRequest
  property_count: 8
  slug: amazon-bedrock-update-automated-reasoning-policy-test-case-request
- name: UpdateBlueprintRequest
  property_count: 4
  slug: amazon-bedrock-update-blueprint-request
- name: UpdateCapacityProviderInput
  property_count: 3
  slug: amazon-bedrock-update-capacity-provider-input
- name: UpdateCapacityProviderOutput
  property_count: 6
  slug: amazon-bedrock-update-capacity-provider-output
- name: UpdateConfigurationBundleRequest
  property_count: 10
  slug: amazon-bedrock-update-configuration-bundle-request
- name: UpdateConfigurationBundleResponse
  property_count: 4
  slug: amazon-bedrock-update-configuration-bundle-response
- name: UpdateConsentPortalResponse
  property_count: 12
  slug: amazon-bedrock-update-consent-portal-response
- name: UpdateDataAutomationLibraryRequest
  property_count: 3
  slug: amazon-bedrock-update-data-automation-library-request
- name: UpdateDataAutomationProjectRequest
  property_count: 8
  slug: amazon-bedrock-update-data-automation-project-request
- name: UpdateDataAutomationProjectResponse
  property_count: 3
  slug: amazon-bedrock-update-data-automation-project-response
- name: UpdateDatasetExamplesRequest
  property_count: 2
  slug: amazon-bedrock-update-dataset-examples-request
- name: UpdateDatasetExamplesResponse
  property_count: 5
  slug: amazon-bedrock-update-dataset-examples-response
- name: UpdateDatasetRequest
  property_count: 3
  slug: amazon-bedrock-update-dataset-request
- name: UpdateDatasetResponse
  property_count: 3
  slug: amazon-bedrock-update-dataset-response
- name: UpdateEvaluatorRequest
  property_count: 6
  slug: amazon-bedrock-update-evaluator-request
- name: UpdateEvaluatorResponse
  property_count: 4
  slug: amazon-bedrock-update-evaluator-response
- name: UpdateFlowAliasRequest
  property_count: 6
  slug: amazon-bedrock-update-flow-alias-request
- name: UpdateFlowAliasResponse
  property_count: 9
  slug: amazon-bedrock-update-flow-alias-response
- name: UpdateFlowRequest
  property_count: 6
  slug: amazon-bedrock-update-flow-request
- name: UpdateFlowResponse
  property_count: 11
  slug: amazon-bedrock-update-flow-response
- name: UpdateGatewayRateLimitResponse
  property_count: 8
  slug: amazon-bedrock-update-gateway-rate-limit-response
- name: UpdateGatewayRequest
  property_count: 15
  slug: amazon-bedrock-update-gateway-request
- name: UpdateGatewayResponse
  property_count: 23
  slug: amazon-bedrock-update-gateway-response
- name: UpdateGuardrailRequest
  property_count: 13
  slug: amazon-bedrock-update-guardrail-request
- name: UpdateHarnessEndpointRequest
  property_count: 5
  slug: amazon-bedrock-update-harness-endpoint-request
- name: UpdateHarnessRequest
  property_count: 18
  slug: amazon-bedrock-update-harness-request
- name: UpdateMarketplaceModelEndpointRequest
  property_count: 3
  slug: amazon-bedrock-update-marketplace-model-endpoint-request
- name: UpdateMemoryInput
  property_count: 9
  slug: amazon-bedrock-update-memory-input
- name: UpdateOauth2CredentialProviderResponse
  property_count: 11
  slug: amazon-bedrock-update-oauth2-credential-provider-response
- name: UpdateOnlineEvaluationConfigRequest
  property_count: 11
  slug: amazon-bedrock-update-online-evaluation-config-request
- name: UpdateOnlineEvaluationConfigResponse
  property_count: 6
  slug: amazon-bedrock-update-online-evaluation-config-response
- name: UpdatePaymentConnectorRequest
  property_count: 6
  slug: amazon-bedrock-update-payment-connector-request
- name: UpdatePaymentConnectorResponse
  property_count: 8
  slug: amazon-bedrock-update-payment-connector-response
- name: UpdatePaymentManagerRequest
  property_count: 7
  slug: amazon-bedrock-update-payment-manager-request
- name: UpdatePaymentManagerResponse
  property_count: 9
  slug: amazon-bedrock-update-payment-manager-response
- name: UpdatePolicyEngineResponse
  property_count: 9
  slug: amazon-bedrock-update-policy-engine-response
- name: UpdatePolicyRequest
  property_count: 6
  slug: amazon-bedrock-update-policy-request
- name: UpdatePolicyResponse
  property_count: 11
  slug: amazon-bedrock-update-policy-response
- name: UpdatePromptRequest
  property_count: 6
  slug: amazon-bedrock-update-prompt-request
- name: UpdatePromptResponse
  property_count: 10
  slug: amazon-bedrock-update-prompt-response
- name: UpdateProvisionedModelThroughputRequest
  property_count: 3
  slug: amazon-bedrock-update-provisioned-model-throughput-request
json_structures:
- name: Bedrock Resource Structure
  property_count: 0
  slug: bedrock-resource-structure
jsonld:
- class_count: 20
  name: Amazon Bedrock Context
  property_count: 8
  slug: amazon-bedrock-context
layout: provider
mcp_servers:
- description: MCP server; 2 tools listed.
  name: Amazon Bedrock Knowledge Base Retrieval MCP Server
  slug: amazon-bedrock-knowledge-base-retrieval-mcp-server
modified: '2026-05-19'
name: Amazon Bedrock
nav: Providers
network: true
overview: 'Amazon Bedrock is listed with 82 APIs on the [APIs.io](https://apis.io/) network, including Converse API, Custom Models API, Foundation Models API, and 79 more. Tagged areas include Artificial Intelligence, Amazon Web Services, Foundation Models, Generative AI, and LLM.


  The Amazon Bedrock catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Amazon Bedrock''s developer surface includes changelog, authentication, documentation, pricing, signup flow, developer portal, developer console, and 45 more developer resources.'
plans:
- name: Amazon Bedrock Plans Pricing
  plan_count: 0
  slug: amazon-bedrock-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Amazon Bedrock Rate Limits
  slug: amazon-bedrock-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Bedrock — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-bedrock-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Amazon Bedrock API Rules
  rule_count: 67
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 6
  slug: amazon-bedrock-rules
score:
  band: exemplar
  composite: 67.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 17.9
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.97
  coverage:
    artifact_dirs: 46
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 81.6
    developer_ergonomics: 65.7
    discoverability: 88.3
    operational_transparency: 61.9
  previous_composite: 67.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 79
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-bedrock/amazon-bedrock-2026-06-20T171613.png
security:
- kind: authentication
  name: Amazon Bedrock Authentication
  slug: amazon-bedrock-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Bedrock Domain Security
  slug: amazon-bedrock-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Bedrock Vulnerability Disclosure
  slug: amazon-bedrock-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Bedrock Trust Center
  slug: amazon-bedrock-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 3
skills:
- name: amazon-bedrock-converse
  slug: amazon-bedrock-converse
  url: https://artifacts.apis.io/amazon-bedrock/skills/amazon-bedrock-converse.md
- name: amazon-bedrock-knowledge-base-query
  slug: amazon-bedrock-knowledge-base-query
  url: https://artifacts.apis.io/amazon-bedrock/skills/amazon-bedrock-knowledge-base-query.md
- name: amazon-bedrock-model-customization
  slug: amazon-bedrock-model-customization
  url: https://artifacts.apis.io/amazon-bedrock/skills/amazon-bedrock-model-customization.md
slug: amazon-bedrock
tags:
- Artificial Intelligence
- Amazon Web Services
- Foundation Models
- Generative AI
- LLM
- Machine Learning
- RAG
- Agents
- Responsible AI
- Model Serving
website: https://aws.amazon.com/bedrock/
---
