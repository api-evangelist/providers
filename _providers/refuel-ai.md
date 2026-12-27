---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - https://www.refuel.ai/get-started
  - plans/refuel-ai-plans-pricing.yml
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 0
  name: Refuel Agentic Access
  operation_count: 109
  slug: refuel-ai-agentic-access
  summary_line: 109 operations · 62 acting
api_count: 3
apis:
- description: Autolabel is the open-source Python library (pip install refuel-autolabel) to label, clean, and enrich text datasets with any LLM (OpenAI, Anthropic, Google, HuggingFace, vLLM, Refuel-hosted). It is a
  name: Refuel Autolabel (Open Source)
  slug: refuel-autolabel-oss
- baseURL: https://cloud-api.refuel.ai
  baseurl_source: declared
  description: The documented realtime application label surface — the endpoint Refuel's own catalog page publishes as `POST https://cloud-api.refuel.ai/applications/{applicationName}/label`, with the concrete reque
  name: Refuel Applications API
  phrasing_intents:
  - id: get_team_applications_applications_get
    intent: List all applications
    question: Which applications exist in my team?
  - id: get_application_applications__application_id__get
    intent: Get an application
    question: What are the details of one application?
  - id: delete_application_applications__application_id__delete
    intent: Delete an application
    question: How do I delete an application?
  - id: online_label_applications__application_id__label_post
    intent: Label data with an application
    question: How do I send text to an application for labeling?
  - id: get_application_item_applications__application_id__items__item_id__get
    intent: Get an item in an application
    question: What does one labeled item in an application contain?
  - id: get_items_from_application_applications__application_id__items_get
    intent: List items in an application
    question: Which items have been labeled in an application?
  - id: application_feedback_applications__application_id__items__item_id__label_post
    intent: Give feedback on an application item
    question: How do I send feedback on a labeled item?
  - id: get_application_usage_applications__application_id__usage_get
    intent: Get application usage
    question: How much has an application been used?
  phrasing_ops: 9
  slug: refuel-ai-applications-api
- baseURL: https://github.com/refuel-ai/autolabel
  baseurl_source: declared
  description: The Access API from Refuel — 4 operation(s) for access.
  name: Refuel Access API
  phrasing_intents:
  - id: request_llm_access_access_llm_post
    intent: Request access to the LLM
    question: How do I get an API key to use the LLM?
  - id: handle_llm_slack_interactions_access_llm_interactions_post
    intent: Approve or reject an LLM access request
    question: What happens when an admin approves an LLM access request?
  - id: request_product_access_access_product_post
    intent: Request access to the product
    question: How do I get access to the product?
  - id: handle_product_slack_interactions_access_product_interactions_post
    intent: Approve or reject a product access request
    question: What happens when an admin approves a product access request?
  phrasing_ops: 4
  slug: refuel-ai-access-api
- baseURL: https://github.com/refuel-ai/autolabel
  baseurl_source: declared
  description: The Csp Reports API from Refuel — 1 operation(s) for csp reports.
  name: Refuel Csp Reports API
  phrasing_intents:
  - id: csp_reports_csp_reports_post
    intent: Request a CSP report
    question: How do I request a content security policy report?
  phrasing_ops: 1
  slug: refuel-ai-csp-reports-api
- baseURL: https://github.com/refuel-ai/autolabel
  baseurl_source: declared
  description: The Datasets API from Refuel — 13 operation(s) for datasets.
  name: Refuel Datasets API
  phrasing_intents:
  - id: get_presigned_url_datasets_url_post
    intent: Get a presigned URL for a dataset
    question: How do I get a presigned URL to upload a dataset file?
  - id: infer_schema_datasets_infer_schema_post
    intent: Infer a dataset's schema
    question: Can Refuel infer the schema of a dataset file I upload?
  - id: ingest_dataset_datasets_ingest_post
    intent: Ingest a dataset from an S3 path
    question: How do I ingest a dataset from an S3 path into a project?
  - id: get_datasets_datasets_get
    intent: List datasets in a project
    question: Which datasets exist in my project?
  - id: get_items_from_dataset_datasets__dataset_id__get
    intent: List items in a dataset
    question: How do I list the items in a dataset?
  - id: delete_dataset_datasets__dataset_id__delete
    intent: Delete a dataset
    question: How do I delete a dataset I no longer need?
  - id: update_dataset_datasets__dataset_id__patch
    intent: Rename or reschedule a dataset
    question: Can I rename a dataset?
  - id: get_dataset_projects_datasets__dataset_id__projects_get
    intent: List projects a dataset belongs to
    question: Which projects is a dataset linked to?
  phrasing_ops: 17
  slug: refuel-ai-datasets-api
- baseURL: https://github.com/refuel-ai/autolabel
  baseurl_source: declared
  description: The Finetuned Models API from Refuel — 1 operation(s) for finetuned models.
  name: Refuel Finetuned Models API
  phrasing_intents:
  - id: get_finetuned_model_from_id_finetuned_models__model_id__get
    intent: Check a finetuned model's training status
    question: Has my finetuned model finished training?
  - id: delete_finetuned_model_from_id_finetuned_models__model_id__delete
    intent: Delete a finetuned model
    question: How do I delete a finetuned model I no longer need?
  - id: update_finetuned_model_finetuned_models__model_id__patch
    intent: Update a finetuned model
    question: Can I change the availability status of a finetuned model?
  phrasing_ops: 3
  slug: refuel-ai-finetuned-models-api
- baseURL: https://github.com/refuel-ai/autolabel
  baseurl_source: declared
  description: The Integrations API from Refuel — 2 operation(s) for integrations.
  name: Refuel Integrations API
  phrasing_intents:
  - id: get_integrations_integrations_get
    intent: List integrations
    question: Which integrations are connected to my account?
  - id: get_integration_integrations__integration_id__get
    intent: Get one integration
    question: How do I look up a single integration by ID?
  - id: update_integration_integrations__integration_id__patch
    intent: Update an integration
    question: Can I change the settings of an existing integration?
  phrasing_ops: 3
  slug: refuel-ai-integrations-api
- baseURL: https://github.com/refuel-ai/autolabel
  baseurl_source: declared
  description: The Labs API from Refuel — 2 operation(s) for labs.
  name: Refuel Labs API
  phrasing_intents:
  - id: label_labs_label_post
    intent: Label a comparison with a model
    question: How do I get a model to label a comparison?
  - id: collect_feedback_labs_feedback_post
    intent: Collect human feedback on a model's labels
    question: How do I collect human feedback on a model's labels?
  phrasing_ops: 2
  slug: refuel-ai-labs-api
- baseURL: https://github.com/refuel-ai/autolabel
  baseurl_source: declared
  description: The Models API from Refuel — 1 operation(s) for models.
  name: Refuel Models API
  phrasing_intents:
  - id: get_models_models_get
    intent: List models available to my team
    question: Which AI models can my team use?
  phrasing_ops: 1
  slug: refuel-ai-models-api
- baseURL: https://github.com/refuel-ai/autolabel
  baseurl_source: declared
  description: The Projects API from Refuel — 6 operation(s) for projects.
  name: Refuel Projects API
  phrasing_intents:
  - id: get_projects_projects_get
    intent: List projects
    question: Which projects do I have access to?
  - id: create_project_projects_post
    intent: Create a project
    question: How do I create a new project?
  - id: get_project_projects__project_id__get
    intent: Get a project
    question: What are the details of one project?
  - id: delete_project_projects__project_id__delete
    intent: Delete a project
    question: How do I delete a project?
  - id: ingest_dataset_v2_projects__project_id__datasets_post
    intent: Ingest a dataset into a project
    question: How do I load a CSV file into a project?
  - id: get_tasks_projects__project_id__tasks_get
    intent: List tasks in a project
    question: What tasks are in a project?
  - id: create_task_projects__project_id__tasks_post
    intent: Create a task in a project
    question: How do I add a new task to a project?
  - id: get_applications_projects__project_id__applications_get
    intent: List applications in a project
    question: Which applications exist in a project?
  phrasing_ops: 11
  slug: refuel-ai-projects-api
- baseURL: https://github.com/refuel-ai/autolabel
  baseurl_source: declared
  description: The Schema API from Refuel — 1 operation(s) for schema.
  name: Refuel Schema API
  phrasing_intents:
  - id: validate_schema_schema_post
    intent: Validate a schema string and return an example
    question: Is this JSON Schema valid, and can I get an example of valid data?
  phrasing_ops: 1
  slug: refuel-ai-schema-api
- baseURL: https://github.com/refuel-ai/autolabel
  baseurl_source: declared
  description: The Tasks API from Refuel — 28 operation(s) for tasks.
  name: Refuel Tasks API
  phrasing_intents:
  - id: get_team_tasks_tasks_get
    intent: List all tasks in a team
    question: What tasks are assigned to my team?
  - id: get_task_tasks__task_id__get
    intent: Get a single task
    question: What are the details of one task?
  - id: edit_task_tasks__task_id__post
    intent: Edit properties of an existing task
    question: Can I change the properties of a task I already created?
  - id: delete_task_tasks__task_id__delete
    intent: Delete a task and its resources
    question: How do I delete a task and everything attached to it?
  - id: get_task_models_tasks__task_id__models_get
    intent: List models available for a task
    question: Which models can I run on a task?
  - id: delete_subtask_tasks__task_id__subtasks__subtask_id__delete
    intent: Delete a subtask
    question: How do I remove one subtask from a task?
  - id: delete_transform_tasks__task_id__transforms__transform_id__delete
    intent: Delete a transform from a task
    question: How do I remove a data transform from a task?
  - id: get_items_from_task_run_tasks__task_id__datasets__dataset_id__get
    intent: Get items from a task run
    question: What items did a task run produce on a dataset?
  phrasing_ops: 42
  slug: refuel-ai-tasks-api
- baseURL: https://github.com/refuel-ai/autolabel
  baseurl_source: declared
  description: The Team API from Refuel — 2 operation(s) for team.
  name: Refuel Team API
  phrasing_intents:
  - id: get_presigned_url_team_sign_url_get
    intent: Get a presigned URL for team signing
    question: How do I get a presigned link to sign a team document?
  - id: get_team_team_get
    intent: Get my team details
    question: What team details are stored for my account?
  - id: update_team_team_post
    intent: Update my team settings
    question: How do I rotate my team's API key?
  phrasing_ops: 3
  slug: refuel-ai-team-api
- baseURL: https://github.com/refuel-ai/autolabel
  baseurl_source: declared
  description: The Teams API from Refuel — 1 operation(s) for teams.
  name: Refuel Teams API
  phrasing_intents:
  - id: get_teams_teams_get
    intent: List teams
    question: Which teams exist in my Refuel account?
  phrasing_ops: 1
  slug: refuel-ai-teams-api
- baseURL: https://github.com/refuel-ai/autolabel
  baseurl_source: declared
  description: The Usage API from Refuel — 1 operation(s) for usage.
  name: Refuel Usage API
  phrasing_intents:
  - id: get_team_usage_usage_get
    intent: Get team token usage
    question: How much token usage has my team had this month?
  phrasing_ops: 1
  slug: refuel-ai-usage-api
- baseURL: https://github.com/refuel-ai/autolabel
  baseurl_source: declared
  description: The User API from Refuel — 1 operation(s) for user.
  name: Refuel User API
  phrasing_intents:
  - id: get_authenticated_user_user_get
    intent: Get my user profile
    question: What name and team is set on my user profile?
  - id: update_authenticated_user_user_patch
    intent: Update my user profile
    question: How do I change the name shown on my user profile?
  phrasing_ops: 2
  slug: refuel-ai-user-api
- baseURL: https://github.com/refuel-ai/autolabel
  baseurl_source: declared
  description: The Users API from Refuel — 3 operation(s) for users.
  name: Refuel Users API
  phrasing_intents:
  - id: get_users_users_get
    intent: List users
    question: Who are the users in my Refuel account?
  - id: invite_users_users_post
    intent: Invite a user
    question: How do I invite a new person to my account?
  - id: get_user_users__user_id__get
    intent: Get a user
    question: What are the details of one user?
  - id: update_user_users__user_id__patch
    intent: Update a user
    question: How do I change a user's name or permissions?
  - id: create_user_users__user_email__post
    intent: Create a user
    question: How do I create a user account for someone?
  phrasing_ops: 5
  slug: refuel-ai-users-api
- baseURL: https://github.com/refuel-ai/autolabel
  baseurl_source: declared
  description: The Webhook API from Refuel — 1 operation(s) for webhook.
  name: Refuel Webhook API
  phrasing_intents:
  - id: process_event_webhook_events_post
    intent: Process a webhook event
    question: How do I send a webhook event to Refuel?
  phrasing_ops: 1
  slug: refuel-ai-webhook-api
- baseURL: https://github.com/refuel-ai/autolabel
  baseurl_source: declared
  description: The Webhooks API from Refuel — 1 operation(s) for webhooks.
  name: Refuel Webhooks API
  phrasing_intents:
  - id: process_webhook_event_webhooks__webhook_id__events_post
    intent: Process an incoming webhook event
    question: How do I send an incoming webhook event to Refuel?
  phrasing_ops: 1
  slug: refuel-ai-webhooks-api
- baseURL: https://github.com/refuel-ai/autolabel
  baseurl_source: declared
  description: The FastAPI API from Refuel — 1 operation(s) for fastapi.
  name: Refuel Fast API
  phrasing_intents:
  - id: read_root__get
    intent: Read the API root
    question: Is the Refuel AI Fast API up and running?
  phrasing_ops: 1
  slug: refuel-ai-fastapi-api
artifact_total: 37
asyncapis:
- description: ''
  name: Refuel Ai Events
  slug: refuel-ai-events
collections:
- collection_type: open
  name: Refuel Cloud Applications API
  slug: open-refuel-ai-applications-api
- collection_type: open
  name: Refuel Cloud API
  slug: open-refuel-ai
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.refuel.ai/get-started
- group: other
  href: https://artifacts.apis.io/refuel-ai/capabilities/refuel-ai-capability-edges.yml
  title: Refuel Business Capability Map
  type: CapabilityMap
  url: capabilities/refuel-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/refuel-ai/overlays/refuel-ai-cloud-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/refuel-ai-cloud-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/refuel-ai/agentic-access/refuel-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/refuel-ai-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/refuel-ai/mcp/refuel-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/refuel-ai-mcp.yml
- group: build
  href: https://artifacts.apis.io/refuel-ai/mcp/refuel-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/refuel-ai-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/refuel-ai/a2a/refuel-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/refuel-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/refuel-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/refuel-ai/llms/refuel-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/refuel-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/refuel-ai/well-known/refuel-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/refuel-ai-well-known.yml
- group: build
  href: https://artifacts.apis.io/refuel-ai/packages/refuel-ai-packages.yml
  title: ''
  type: Packages
  url: packages/refuel-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/refuel-ai/packages/refuel-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/refuel-ai-packages.yml
- group: design
  href: https://artifacts.apis.io/refuel-ai/conventions/refuel-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/refuel-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/refuel-ai/data-model/refuel-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/refuel-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/refuel-ai/errors/refuel-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/refuel-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/refuel-ai/lifecycle/refuel-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/refuel-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/refuel-ai/conformance/refuel-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/refuel-ai-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.refuel.ai/security
- group: start
  href: https://artifacts.apis.io/refuel-ai/sandbox/refuel-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/refuel-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/refuel-ai/security/refuel-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/refuel-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/refuel-ai/security/refuel-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/refuel-ai-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.refuel.ai/security
- group: auth
  href: https://artifacts.apis.io/refuel-ai/security/refuel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/refuel-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/refuel-ai/authentication/refuel-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/refuel-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/refuel-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/refuel-ai
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/refuelai
- group: company
  title: ''
  type: Website
  url: https://www.refuel.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.refuel.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.refuel.ai
- group: docs
  title: ''
  type: APIReference
  url: https://cloud-api.refuel.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.refuel.ai/quickstart
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/uEdr8nrMGm
- group: company
  title: ''
  type: Blog
  url: https://www.refuel.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.refuel.ai/get-started
- group: start
  title: ''
  type: Login
  url: https://app.refuel.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.refuel.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.refuel.ai/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/refuel-ai/plans/refuel-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/refuel-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/refuel-ai/rate-limits/refuel-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/refuel-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/refuel-ai/finops/refuel-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/refuel-ai-finops.yml
created: '2026-06-21'
description: Refuel is an AI data-labeling and data-enrichment platform that uses large language models to label, clean, structure and enrich enterprise datasets. Refuel Cloud exposes a REST API at cloud-api.refuel.ai covering projects, datasets, tasks and task runs, taxonomies, seedsets and evalsets, confidence calibration, Refuel LLM-2 finetuning, and deployed applications whose realtime label endpoint transforms new rows on demand. The open-source autolabel library lets teams run the same LLM labeling workflows in their own environment against OpenAI, Anthropic, Google, HuggingFace, vLLM or Refuel-hosted models. Refuel.ai was acquired by Together AI in May 2025; the platform continues to operate and its API is still live.
finops:
- has_sources: true
  method: derived
  name: Refuel Finops
  primary_unit: ''
  service_category: ''
  slug: refuel-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/refuel-ai.png
layout: provider
mcp_servers:
- description: 'Refuel serves a live, anonymous, remote MCP endpoint at https://docs.refuel.ai/mcp. It is a DOCUMENTATION server, not a Refuel Cloud API server: the three tools search and read the docs corpus and fil'
  name: Refuel.ai
  slug: refuel-ai
modified: '2026-09-16'
name: Refuel
nav: Providers
network: true
overview: 'Refuel publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Applications API, Access API, Csp Reports API, and 17 more. Tagged areas include Artificial Intelligence, LLM, Data Labeling, Data Enrichment, and Autolabel.


  The Refuel catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Refuel''s developer surface includes pricing, sandbox, authentication, documentation, API reference, getting-started guide, support, and 34 more developer resources.'
plans:
- name: Refuel Plans Pricing
  plan_count: 3
  slug: refuel-ai-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: Refuel Rate Limits
  slug: refuel-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Refuel API Rules
  rule_count: 51
  severity_counts:
    error: 36
    hint: 0
    info: 5
    warn: 10
  slug: refuel-ai-rules
score:
  band: strong
  composite: 60.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.58
      facet: regulatory
      mean: 15.1
      score: 32.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.91
  coverage:
    artifact_dirs: 35
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 56.6
    developer_ergonomics: 69.2
    discoverability: 80.0
    operational_transparency: 33.3
  previous_composite: 60.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 94.7
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/refuel-ai/refuel-ai-2026-08-17T080415.png
security:
- kind: authentication
  name: Refuel Authentication
  slug: refuel-ai-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Refuel Domain Security
  slug: refuel-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Refuel Vulnerability Disclosure
  slug: refuel-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Refuel Trust Center
  slug: refuel-ai-trust-center
  summary_line: SOC 2, GDPR
skill_count: 4
skills:
- name: refuel-finetune-model
  slug: refuel-ai-finetune-model
  url: https://artifacts.apis.io/refuel-ai/skills/refuel-ai-finetune-model.md
- name: refuel-ingest-dataset
  slug: refuel-ai-ingest-dataset
  url: https://artifacts.apis.io/refuel-ai/skills/refuel-ai-ingest-dataset.md
- name: refuel-label-with-application
  slug: refuel-ai-label-with-application
  url: https://artifacts.apis.io/refuel-ai/skills/refuel-ai-label-with-application.md
- name: refuel-run-task-and-export
  slug: refuel-ai-run-task-and-export
  url: https://artifacts.apis.io/refuel-ai/skills/refuel-ai-run-task-and-export.md
slug: refuel-ai
tags:
- Artificial Intelligence
- LLM
- Data Labeling
- Data Enrichment
- Autolabel
- Machine Learning
- Data Quality
- Training Data
- Fine-Tuning
- Data Transformation
- Entity Resolution
- Content Moderation
- A2A
website: https://www.refuel.ai
---
