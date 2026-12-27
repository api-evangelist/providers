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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 2
  name: Amazon CodeCatalyst Agentic Access
  operation_count: 38
  slug: amazon-codecatalyst-agentic-access
  summary_line: 38 operations · 20 acting · 2 human-in-the-loop
api_count: 7
apis:
- baseURL: https://codecatalyst.global.api.aws
  baseurl_source: declared
  description: The Session API from Amazon CodeCatalyst — 1 operation(s) for session.
  name: Amazon CodeCatalyst Session API
  phrasing_intents:
  - id: VerifySession
    intent: Check my CodeCatalyst login session
    question: Is my CodeCatalyst session still valid?
  - id: ListDevEnvironmentSessions
    intent: List active sessions on a dev environment
    question: Which users are currently connected to my dev environment?
  - id: StartDevEnvironmentSession
    intent: Start a session on a dev environment
    question: How do I open a new session on a dev environment?
  - id: StopDevEnvironmentSession
    intent: Stop a session on a dev environment
    question: How do I end a session on a dev environment?
  phrasing_ops: 4
  slug: amazon-codecatalyst-session-api
- baseURL: https://codecatalyst.global.api.aws
  baseurl_source: declared
  description: The Spaces API from Amazon CodeCatalyst — 18 operation(s) for spaces.
  name: Amazon CodeCatalyst Spaces API
  phrasing_intents:
  - id: GetSpace
    intent: Get a CodeCatalyst space
    question: What are the details of a CodeCatalyst space?
  - id: UpdateSpace
    intent: Update a CodeCatalyst space
    question: Can I change the description of a CodeCatalyst space?
  - id: DeleteSpace
    intent: Delete a CodeCatalyst space
    question: How do I delete a CodeCatalyst space?
  - id: ListSpaces
    intent: List spaces in CodeCatalyst
    question: How do I list the developer spaces in my account?
  - id: ListDevEnvironmentSessions
    intent: List active sessions of a Dev Environment
    question: Which users are currently connected to a Dev Environment?
  - id: StartDevEnvironmentSession
    intent: Start a session on a Dev Environment
    question: How do I open a new session on a Dev Environment?
  - id: StopDevEnvironmentSession
    intent: Stop a Dev Environment session
    question: How do I end a user's session on a Dev Environment?
  - id: ListDevEnvironments
    intent: List Dev Environments in a project
    question: What Dev Environments exist in a project?
  phrasing_ops: 28
  slug: amazon-codecatalyst-spaces-api
- baseURL: https://codecatalyst.global.api.aws
  baseurl_source: declared
  description: The Codecatalyst Devenvironments API from Amazon CodeCatalyst — 3 operation(s) for codecatalyst devenvironments.
  name: Amazon CodeCatalyst Codecatalyst Devenvironments API
  phrasing_intents:
  - id: ListDevEnvironments
    intent: List a project's dev environments
    question: Which development environments exist in my CodeCatalyst project?
  - id: CreateDevEnvironment
    intent: Create a dev environment
    question: How do I spin up a new development environment in a project?
  - id: GetDevEnvironment
    intent: Get a dev environment
    question: What instance type and IDE is a particular dev environment using?
  - id: UpdateDevEnvironment
    intent: Update a dev environment
    question: Can I change the instance type of a running dev environment?
  - id: DeleteDevEnvironment
    intent: Delete a dev environment
    question: How do I tear down a dev environment I no longer need?
  phrasing_ops: 5
  slug: amazon-codecatalyst-devenvironments-api
- baseURL: https://codecatalyst.global.api.aws
  baseurl_source: declared
  description: The Codecatalyst Operations API from Amazon CodeCatalyst — 9 operation(s) for codecatalyst operations.
  name: Amazon CodeCatalyst Codecatalyst Operations API
  phrasing_intents:
  - id: GetWorkflow
    intent: Get a workflow in a project
    question: How do I see the details of one workflow in a CodeCatalyst project?
  - id: ListWorkflows
    intent: List workflows in a project
    question: Which workflows are defined in a CodeCatalyst project?
  phrasing_ops: 2
  slug: amazon-codecatalyst-operations-api
- baseURL: https://codecatalyst.global.api.aws
  baseurl_source: declared
  description: The Codecatalyst Workflowruns API from Amazon CodeCatalyst — 2 operation(s) for codecatalyst workflowruns.
  name: Amazon CodeCatalyst Codecatalyst Workflowruns API
  phrasing_intents:
  - id: StartWorkflowRun
    intent: Start a workflow run
    question: How do I kick off a CodeCatalyst workflow run?
  - id: ListWorkflowRuns
    intent: List a workflow's runs
    question: Which runs have been executed for a workflow?
  - id: GetWorkflowRun
    intent: Get a workflow run
    question: What status and logs does one workflow run have?
  phrasing_ops: 3
  slug: amazon-codecatalyst-workflowruns-api
- baseURL: http://codecatalyst.global.api.aws
  baseurl_source: declared
  description: The Access Tokens API from Amazon CodeCatalyst — 2 operation(s) for access tokens.
  name: Amazon CodeCatalyst Access Tokens API
  phrasing_intents:
  - id: CreateAccessToken
    intent: Create a personal access token
    question: How do I generate a personal access token for my IDE?
  - id: ListAccessTokens
    intent: List my personal access tokens
    question: Which personal access tokens have I created?
  - id: DeleteAccessToken
    intent: Delete a personal access token
    question: How do I revoke a personal access token I no longer use?
  phrasing_ops: 3
  slug: amazon-codecatalyst-access-tokens-api
- baseURL: http://codecatalyst.global.api.aws
  baseurl_source: declared
  description: The User Details API from Amazon CodeCatalyst — 1 operation(s) for user details.
  name: Amazon CodeCatalyst User Details API
  phrasing_intents:
  - id: GetUserDetails
    intent: Get a user's details
    question: What details are stored for a user in CodeCatalyst?
  phrasing_ops: 1
  slug: amazon-codecatalyst-user-details-api
artifact_total: 479
collections:
- collection_type: postman
  name: Amazon CodeCatalyst AccessTokens API
  slug: postman-amazon-codecatalyst-accesstokens-api
- collection_type: postman
  name: Amazon CodeCatalyst AccessTokens Session API
  slug: postman-amazon-codecatalyst-session-api
- collection_type: postman
  name: Amazon CodeCatalyst AccessTokens Spaces API
  slug: postman-amazon-codecatalyst-spaces-api
- collection_type: postman
  name: Amazon CodeCatalyst AccessTokens UserDetails API
  slug: postman-amazon-codecatalyst-userdetails-api
- collection_type: open
  name: Amazon CodeCatalyst AccessTokens API
  slug: open-amazon-codecatalyst-accesstokens-api
- collection_type: open
  name: Amazon CodeCatalyst AccessTokens Session API
  slug: open-amazon-codecatalyst-session-api
- collection_type: open
  name: Amazon CodeCatalyst AccessTokens Spaces API
  slug: open-amazon-codecatalyst-spaces-api
- collection_type: open
  name: Amazon CodeCatalyst AccessTokens UserDetails API
  slug: open-amazon-codecatalyst-userdetails-api
common:
- group: build
  href: https://artifacts.apis.io/amazon-codecatalyst/integrations/amazon-codecatalyst-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-codecatalyst-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/amazon-codecatalyst/rate-limits/amazon-codecatalyst-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-codecatalyst-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-codecatalyst/plans/amazon-codecatalyst-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-codecatalyst-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/amazon-codecatalyst/rules/amazon-codecatalyst-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-codecatalyst-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-codecatalyst/rules/amazon-codecatalyst-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-codecatalyst-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-codecatalyst/rules/amazon-codecatalyst-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-codecatalyst-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-codecatalyst/vocabulary/amazon-codecatalyst-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-codecatalyst-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-codecatalyst/data-model/amazon-codecatalyst-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-codecatalyst-data-model.yml
- group: operate
  href: https://artifacts.apis.io/amazon-codecatalyst/changelog/amazon-codecatalyst-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-codecatalyst-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-codecatalyst/conventions/amazon-codecatalyst-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-codecatalyst-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-codecatalyst/conventions/amazon-codecatalyst-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-codecatalyst-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  href: https://artifacts.apis.io/amazon-codecatalyst/lifecycle/amazon-codecatalyst-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/amazon-codecatalyst-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/amazon-codecatalyst/hosts/amazon-codecatalyst-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-codecatalyst-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-codecatalyst/vendors/amazon-codecatalyst-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-codecatalyst-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-codecatalyst/packages/amazon-codecatalyst-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-codecatalyst-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://console.aws.amazon.com/support/home/?nc1=f_dr
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: other
  href: https://artifacts.apis.io/amazon-codecatalyst/capabilities/amazon-codecatalyst-capability-edges.yml
  title: Amazon CodeCatalyst Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-codecatalyst-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/codecatalyst/
- group: agent
  href: https://artifacts.apis.io/amazon-codecatalyst/mcp/amazon-codecatalyst-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/amazon-codecatalyst-mcp.yml
- group: other
  href: https://artifacts.apis.io/amazon-codecatalyst/overlays/amazon-codecatalyst-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-codecatalyst-openapi-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-codecatalyst/overview
- group: agent
  href: https://artifacts.apis.io/amazon-codecatalyst/agentic-access/amazon-codecatalyst-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-codecatalyst-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codecatalyst/security/amazon-codecatalyst-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-codecatalyst-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codecatalyst/security/amazon-codecatalyst-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-codecatalyst-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codecatalyst/security/amazon-codecatalyst-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-codecatalyst-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codecatalyst/authentication/amazon-codecatalyst-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-codecatalyst-authentication.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/codecatalyst/latest/userguide/getting-started-overview.html
- group: auth
  title: ''
  type: Authentication
  url: https://docs.aws.amazon.com/codecatalyst/latest/userguide/tokens-overview.html
- group: commercial
  title: ''
  type: Pricing
  url: https://codecatalyst.aws/explore/pricing
- group: start
  title: ''
  type: Console
  url: https://codecatalyst.aws/
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/codecatalyst/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/codecatalyst/latest/userguide/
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
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/devops/
- group: company
  title: ''
  type: BlogRSS
  url: https://aws.amazon.com/blogs/devops/tag/amazon-codecatalyst/feed/
- group: start
  title: ''
  type: SignUp
  url: https://codecatalyst.aws/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: design
  href: https://artifacts.apis.io/amazon-codecatalyst/rules/amazon-codecatalyst-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-codecatalyst-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-codecatalyst/vocabulary/amazon-codecatalyst-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-codecatalyst-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-codecatalyst/json-ld/amazon-codecatalyst-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-codecatalyst-context.jsonld
- group: build
  href: https://artifacts.apis.io/amazon-codecatalyst/packages/amazon-codecatalyst-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-codecatalyst-packages.yml
- group: agent
  href: https://artifacts.apis.io/amazon-codecatalyst/well-known/amazon-codecatalyst-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-codecatalyst-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codecatalyst/well-known/amazon-codecatalyst-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-codecatalyst-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-codecatalyst/llms/amazon-codecatalyst-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-codecatalyst-llms.txt
- group: design
  href: https://artifacts.apis.io/amazon-codecatalyst/lifecycle/amazon-codecatalyst-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-codecatalyst-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-codecatalyst/terms/amazon-codecatalyst-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-codecatalyst-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-codecatalyst/compliance/amazon-codecatalyst-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-codecatalyst-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-codecatalyst/eligibility/amazon-codecatalyst-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-codecatalyst-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-codecatalyst/ai-preferences/amazon-codecatalyst-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-codecatalyst-ai-preferences.yml
created: '2026-03-16'
description: Amazon CodeCatalyst is a unified software development service that helps teams collaborate more effectively on software projects. It provides integrated tools for source code management, CI/CD workflows, issue tracking, and cloud-based development environments (Dev Environments). Teams can use CodeCatalyst to accelerate development velocity, standardize workflows, and integrate natively with AWS services and third-party tools.
examples:
- key_count: 3
  name: Amazon CodeCatalyst Access Token Summary Example
  slug: amazon-codecatalyst-access-token-summary-example
- key_count: 2
  name: Amazon CodeCatalyst Create Access Token Request Example
  slug: amazon-codecatalyst-create-access-token-request-example
- key_count: 4
  name: Amazon CodeCatalyst Create Access Token Response Example
  slug: amazon-codecatalyst-create-access-token-response-example
- key_count: 7
  name: Amazon CodeCatalyst Create Dev Environment Request Example
  slug: amazon-codecatalyst-create-dev-environment-request-example
- key_count: 3
  name: Amazon CodeCatalyst Create Dev Environment Response Example
  slug: amazon-codecatalyst-create-dev-environment-response-example
- key_count: 2
  name: Amazon CodeCatalyst Create Project Request Example
  slug: amazon-codecatalyst-create-project-request-example
- key_count: 4
  name: Amazon CodeCatalyst Create Project Response Example
  slug: amazon-codecatalyst-create-project-response-example
- key_count: 1
  name: Amazon CodeCatalyst Create Source Repository Branch Request Example
  slug: amazon-codecatalyst-create-source-repository-branch-request-example
- key_count: 4
  name: Amazon CodeCatalyst Create Source Repository Branch Response Example
  slug: amazon-codecatalyst-create-source-repository-branch-response-example
- key_count: 1
  name: Amazon CodeCatalyst Create Source Repository Request Example
  slug: amazon-codecatalyst-create-source-repository-request-example
- key_count: 4
  name: Amazon CodeCatalyst Create Source Repository Response Example
  slug: amazon-codecatalyst-create-source-repository-response-example
- key_count: 0
  name: Amazon CodeCatalyst Delete Access Token Request Example
  slug: amazon-codecatalyst-delete-access-token-request-example
- key_count: 0
  name: Amazon CodeCatalyst Delete Access Token Response Example
  slug: amazon-codecatalyst-delete-access-token-response-example
- key_count: 0
  name: Amazon CodeCatalyst Delete Dev Environment Request Example
  slug: amazon-codecatalyst-delete-dev-environment-request-example
- key_count: 3
  name: Amazon CodeCatalyst Delete Dev Environment Response Example
  slug: amazon-codecatalyst-delete-dev-environment-response-example
- key_count: 0
  name: Amazon CodeCatalyst Delete Project Request Example
  slug: amazon-codecatalyst-delete-project-request-example
- key_count: 3
  name: Amazon CodeCatalyst Delete Project Response Example
  slug: amazon-codecatalyst-delete-project-response-example
- key_count: 0
  name: Amazon CodeCatalyst Delete Source Repository Request Example
  slug: amazon-codecatalyst-delete-source-repository-request-example
- key_count: 3
  name: Amazon CodeCatalyst Delete Source Repository Response Example
  slug: amazon-codecatalyst-delete-source-repository-response-example
- key_count: 0
  name: Amazon CodeCatalyst Delete Space Request Example
  slug: amazon-codecatalyst-delete-space-request-example
- key_count: 2
  name: Amazon CodeCatalyst Delete Space Response Example
  slug: amazon-codecatalyst-delete-space-response-example
- key_count: 2
  name: Amazon CodeCatalyst Dev Environment Access Details Example
  slug: amazon-codecatalyst-dev-environment-access-details-example
- key_count: 2
  name: Amazon CodeCatalyst Dev Environment Repository Summary Example
  slug: amazon-codecatalyst-dev-environment-repository-summary-example
- key_count: 2
  name: Amazon CodeCatalyst Dev Environment Session Configuration Example
  slug: amazon-codecatalyst-dev-environment-session-configuration-example
- key_count: 5
  name: Amazon CodeCatalyst Dev Environment Session Summary Example
  slug: amazon-codecatalyst-dev-environment-session-summary-example
- key_count: 8
  name: Amazon CodeCatalyst Dev Environment Summary Example
  slug: amazon-codecatalyst-dev-environment-summary-example
- key_count: 2
  name: Amazon CodeCatalyst Email Address Example
  slug: amazon-codecatalyst-email-address-example
- key_count: 8
  name: Amazon CodeCatalyst Event Log Entry Example
  slug: amazon-codecatalyst-event-log-entry-example
- key_count: 2
  name: Amazon CodeCatalyst Event Payload Example
  slug: amazon-codecatalyst-event-payload-example
- key_count: 2
  name: Amazon CodeCatalyst Execute Command Session Configuration Example
  slug: amazon-codecatalyst-execute-command-session-configuration-example
- key_count: 3
  name: Amazon CodeCatalyst Filter Example
  slug: amazon-codecatalyst-filter-example
- key_count: 0
  name: Amazon CodeCatalyst Get Dev Environment Request Example
  slug: amazon-codecatalyst-get-dev-environment-request-example
- key_count: 8
  name: Amazon CodeCatalyst Get Dev Environment Response Example
  slug: amazon-codecatalyst-get-dev-environment-response-example
- key_count: 0
  name: Amazon CodeCatalyst Get Project Request Example
  slug: amazon-codecatalyst-get-project-request-example
- key_count: 4
  name: Amazon CodeCatalyst Get Project Response Example
  slug: amazon-codecatalyst-get-project-response-example
- key_count: 0
  name: Amazon CodeCatalyst Get Source Repository Clone Urls Request Example
  slug: amazon-codecatalyst-get-source-repository-clone-urls-request-example
- key_count: 1
  name: Amazon CodeCatalyst Get Source Repository Clone Urls Response Example
  slug: amazon-codecatalyst-get-source-repository-clone-urls-response-example
- key_count: 0
  name: Amazon CodeCatalyst Get Source Repository Request Example
  slug: amazon-codecatalyst-get-source-repository-request-example
- key_count: 6
  name: Amazon CodeCatalyst Get Source Repository Response Example
  slug: amazon-codecatalyst-get-source-repository-response-example
- key_count: 0
  name: Amazon CodeCatalyst Get Space Request Example
  slug: amazon-codecatalyst-get-space-request-example
- key_count: 4
  name: Amazon CodeCatalyst Get Space Response Example
  slug: amazon-codecatalyst-get-space-response-example
- key_count: 0
  name: Amazon CodeCatalyst Get Subscription Request Example
  slug: amazon-codecatalyst-get-subscription-request-example
- key_count: 2
  name: Amazon CodeCatalyst Get Subscription Response Example
  slug: amazon-codecatalyst-get-subscription-response-example
- key_count: 0
  name: Amazon CodeCatalyst Get User Details Request Example
  slug: amazon-codecatalyst-get-user-details-request-example
- key_count: 5
  name: Amazon CodeCatalyst Get User Details Response Example
  slug: amazon-codecatalyst-get-user-details-response-example
- key_count: 2
  name: Amazon CodeCatalyst Ide Configuration Example
  slug: amazon-codecatalyst-ide-configuration-example
- key_count: 2
  name: Amazon CodeCatalyst Ide Example
  slug: amazon-codecatalyst-ide-example
- key_count: 2
  name: Amazon CodeCatalyst List Access Tokens Request Example
  slug: amazon-codecatalyst-list-access-tokens-request-example
- key_count: 2
  name: Amazon CodeCatalyst List Access Tokens Response Example
  slug: amazon-codecatalyst-list-access-tokens-response-example
- key_count: 2
  name: Amazon CodeCatalyst List Dev Environment Sessions Request Example
  slug: amazon-codecatalyst-list-dev-environment-sessions-request-example
- key_count: 2
  name: Amazon CodeCatalyst List Dev Environment Sessions Response Example
  slug: amazon-codecatalyst-list-dev-environment-sessions-response-example
- key_count: 3
  name: Amazon CodeCatalyst List Dev Environments Request Example
  slug: amazon-codecatalyst-list-dev-environments-request-example
- key_count: 2
  name: Amazon CodeCatalyst List Dev Environments Response Example
  slug: amazon-codecatalyst-list-dev-environments-response-example
- key_count: 5
  name: Amazon CodeCatalyst List Event Logs Request Example
  slug: amazon-codecatalyst-list-event-logs-request-example
- key_count: 2
  name: Amazon CodeCatalyst List Event Logs Response Example
  slug: amazon-codecatalyst-list-event-logs-response-example
- key_count: 3
  name: Amazon CodeCatalyst List Projects Request Example
  slug: amazon-codecatalyst-list-projects-request-example
- key_count: 2
  name: Amazon CodeCatalyst List Projects Response Example
  slug: amazon-codecatalyst-list-projects-response-example
- key_count: 5
  name: Amazon CodeCatalyst List Source Repositories Item Example
  slug: amazon-codecatalyst-list-source-repositories-item-example
- key_count: 2
  name: Amazon CodeCatalyst List Source Repositories Request Example
  slug: amazon-codecatalyst-list-source-repositories-request-example
- key_count: 2
  name: Amazon CodeCatalyst List Source Repositories Response Example
  slug: amazon-codecatalyst-list-source-repositories-response-example
- key_count: 4
  name: Amazon CodeCatalyst List Source Repository Branches Item Example
  slug: amazon-codecatalyst-list-source-repository-branches-item-example
- key_count: 2
  name: Amazon CodeCatalyst List Source Repository Branches Request Example
  slug: amazon-codecatalyst-list-source-repository-branches-request-example
- key_count: 2
  name: Amazon CodeCatalyst List Source Repository Branches Response Example
  slug: amazon-codecatalyst-list-source-repository-branches-response-example
- key_count: 1
  name: Amazon CodeCatalyst List Spaces Request Example
  slug: amazon-codecatalyst-list-spaces-request-example
- key_count: 2
  name: Amazon CodeCatalyst List Spaces Response Example
  slug: amazon-codecatalyst-list-spaces-response-example
- key_count: 1
  name: Amazon CodeCatalyst Persistent Storage Configuration Example
  slug: amazon-codecatalyst-persistent-storage-configuration-example
- key_count: 1
  name: Amazon CodeCatalyst Persistent Storage Example
  slug: amazon-codecatalyst-persistent-storage-example
- key_count: 2
  name: Amazon CodeCatalyst Project Information Example
  slug: amazon-codecatalyst-project-information-example
- key_count: 3
  name: Amazon CodeCatalyst Project List Filter Example
  slug: amazon-codecatalyst-project-list-filter-example
- key_count: 3
  name: Amazon CodeCatalyst Project Summary Example
  slug: amazon-codecatalyst-project-summary-example
- key_count: 2
  name: Amazon CodeCatalyst Repository Input Example
  slug: amazon-codecatalyst-repository-input-example
- key_count: 4
  name: Amazon CodeCatalyst Space Summary Example
  slug: amazon-codecatalyst-space-summary-example
- key_count: 3
  name: Amazon CodeCatalyst Start Dev Environment Request Example
  slug: amazon-codecatalyst-start-dev-environment-request-example
- key_count: 4
  name: Amazon CodeCatalyst Start Dev Environment Response Example
  slug: amazon-codecatalyst-start-dev-environment-response-example
- key_count: 1
  name: Amazon CodeCatalyst Start Dev Environment Session Request Example
  slug: amazon-codecatalyst-start-dev-environment-session-request-example
- key_count: 5
  name: Amazon CodeCatalyst Start Dev Environment Session Response Example
  slug: amazon-codecatalyst-start-dev-environment-session-response-example
- key_count: 0
  name: Amazon CodeCatalyst Stop Dev Environment Request Example
  slug: amazon-codecatalyst-stop-dev-environment-request-example
- key_count: 4
  name: Amazon CodeCatalyst Stop Dev Environment Response Example
  slug: amazon-codecatalyst-stop-dev-environment-response-example
- key_count: 0
  name: Amazon CodeCatalyst Stop Dev Environment Session Request Example
  slug: amazon-codecatalyst-stop-dev-environment-session-request-example
- key_count: 4
  name: Amazon CodeCatalyst Stop Dev Environment Session Response Example
  slug: amazon-codecatalyst-stop-dev-environment-session-response-example
- key_count: 5
  name: Amazon CodeCatalyst Update Dev Environment Request Example
  slug: amazon-codecatalyst-update-dev-environment-request-example
- key_count: 8
  name: Amazon CodeCatalyst Update Dev Environment Response Example
  slug: amazon-codecatalyst-update-dev-environment-response-example
- key_count: 1
  name: Amazon CodeCatalyst Update Project Request Example
  slug: amazon-codecatalyst-update-project-request-example
- key_count: 4
  name: Amazon CodeCatalyst Update Project Response Example
  slug: amazon-codecatalyst-update-project-response-example
- key_count: 1
  name: Amazon CodeCatalyst Update Space Request Example
  slug: amazon-codecatalyst-update-space-request-example
- key_count: 3
  name: Amazon CodeCatalyst Update Space Response Example
  slug: amazon-codecatalyst-update-space-response-example
- key_count: 4
  name: Amazon CodeCatalyst User Identity Example
  slug: amazon-codecatalyst-user-identity-example
- key_count: 1
  name: Amazon CodeCatalyst Verify Session Response Example
  slug: amazon-codecatalyst-verify-session-response-example
features:
- description: Cloud-based development environments pre-configured with your project code and tools enabling instant onboarding and eliminating local setup friction.
  name: Dev Environments
- description: Built-in Git repositories for hosting and managing source code with branching, pull requests, and code review capabilities.
  name: Source Repositories
- description: Visual workflow builder for creating automated build, test, and deployment pipelines with native AWS service integrations.
  name: CI/CD Workflows
- description: Integrated issue tracking and project boards for organizing work, tracking bugs, and managing feature development alongside code.
  name: Project Management
- description: Organizational units for grouping projects and managing team membership, billing, and resource access across an organization.
  name: Spaces
- description: Connect to GitHub repositories, Jira, Slack, and other third-party tools to incorporate CodeCatalyst into existing development workflows.
  name: Third-Party Integrations
finops:
- has_sources: true
  method: derived
  name: Amazon CodeCatalyst Finops
  primary_unit: subscription
  service_category: ''
  slug: amazon-codecatalyst-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-codecatalyst.png
integrations:
- description: Connect GitHub repositories to CodeCatalyst projects and sync code.
  name: GitHub
- description: Link CodeCatalyst issues with Jira for unified project tracking.
  name: Jira
- description: Receive CodeCatalyst notifications and workflow status updates in Slack.
  name: Slack
- description: AI coding assistance integrated into Dev Environments and code reviews.
  name: Amazon Q Developer
- description: Deploy serverless functions as part of CodeCatalyst CI/CD workflows.
  name: AWS Lambda
- description: Deploy containerized applications to ECS from CodeCatalyst pipelines.
  name: Amazon ECS
- description: Deploy infrastructure as code using CloudFormation actions in workflows.
  name: AWS CloudFormation
json_schemas:
- name: AccessTokenId
  property_count: 0
  slug: amazon-codecatalyst-access-token-id
- name: AccessTokenName
  property_count: 0
  slug: amazon-codecatalyst-access-token-name
- name: AccessTokenSecret
  property_count: 0
  slug: amazon-codecatalyst-access-token-secret
- name: AccessTokenSummaries
  property_count: 0
  slug: amazon-codecatalyst-access-token-summaries
- name: AccessTokenSummary
  property_count: 3
  slug: amazon-codecatalyst-access-token-summary
- name: Boolean
  property_count: 0
  slug: amazon-codecatalyst-boolean
- name: ClientToken
  property_count: 0
  slug: amazon-codecatalyst-client-token
- name: ComparisonOperator
  property_count: 0
  slug: amazon-codecatalyst-comparison-operator
- name: CreateAccessTokenRequest
  property_count: 2
  slug: amazon-codecatalyst-create-access-token-request
- name: CreateAccessTokenResponse
  property_count: 4
  slug: amazon-codecatalyst-create-access-token-response
- name: CreateDevEnvironmentRequestAliasString
  property_count: 0
  slug: amazon-codecatalyst-create-dev-environment-request-alias-string
- name: CreateDevEnvironmentRequest
  property_count: 7
  slug: amazon-codecatalyst-create-dev-environment-request
- name: CreateDevEnvironmentResponse
  property_count: 3
  slug: amazon-codecatalyst-create-dev-environment-response
- name: CreateProjectRequest
  property_count: 2
  slug: amazon-codecatalyst-create-project-request
- name: CreateProjectResponse
  property_count: 4
  slug: amazon-codecatalyst-create-project-response
- name: CreateSourceRepositoryBranchRequest
  property_count: 1
  slug: amazon-codecatalyst-create-source-repository-branch-request
- name: CreateSourceRepositoryBranchResponse
  property_count: 4
  slug: amazon-codecatalyst-create-source-repository-branch-response
- name: CreateSourceRepositoryRequest
  property_count: 1
  slug: amazon-codecatalyst-create-source-repository-request
- name: CreateSourceRepositoryResponse
  property_count: 4
  slug: amazon-codecatalyst-create-source-repository-response
- name: DeleteAccessTokenRequest
  property_count: 0
  slug: amazon-codecatalyst-delete-access-token-request
- name: DeleteAccessTokenResponse
  property_count: 0
  slug: amazon-codecatalyst-delete-access-token-response
- name: DeleteDevEnvironmentRequest
  property_count: 0
  slug: amazon-codecatalyst-delete-dev-environment-request
- name: DeleteDevEnvironmentResponse
  property_count: 3
  slug: amazon-codecatalyst-delete-dev-environment-response
- name: DeleteProjectRequest
  property_count: 0
  slug: amazon-codecatalyst-delete-project-request
- name: DeleteProjectResponse
  property_count: 3
  slug: amazon-codecatalyst-delete-project-response
- name: DeleteSourceRepositoryRequest
  property_count: 0
  slug: amazon-codecatalyst-delete-source-repository-request
- name: DeleteSourceRepositoryResponse
  property_count: 3
  slug: amazon-codecatalyst-delete-source-repository-response
- name: DeleteSpaceRequest
  property_count: 0
  slug: amazon-codecatalyst-delete-space-request
- name: DeleteSpaceResponse
  property_count: 2
  slug: amazon-codecatalyst-delete-space-response
- name: DevEnvironmentAccessDetails
  property_count: 2
  slug: amazon-codecatalyst-dev-environment-access-details
- name: DevEnvironmentRepositorySummaries
  property_count: 0
  slug: amazon-codecatalyst-dev-environment-repository-summaries
- name: DevEnvironmentRepositorySummary
  property_count: 2
  slug: amazon-codecatalyst-dev-environment-repository-summary
- name: DevEnvironmentSessionConfiguration
  property_count: 2
  slug: amazon-codecatalyst-dev-environment-session-configuration
- name: DevEnvironmentSessionSummaryIdString
  property_count: 0
  slug: amazon-codecatalyst-dev-environment-session-summary-id-string
- name: DevEnvironmentSessionSummary
  property_count: 5
  slug: amazon-codecatalyst-dev-environment-session-summary
- name: DevEnvironmentSessionType
  property_count: 0
  slug: amazon-codecatalyst-dev-environment-session-type
- name: DevEnvironmentSessionsSummaryList
  property_count: 0
  slug: amazon-codecatalyst-dev-environment-sessions-summary-list
- name: DevEnvironmentStatus
  property_count: 0
  slug: amazon-codecatalyst-dev-environment-status
- name: DevEnvironmentSummaryAliasString
  property_count: 0
  slug: amazon-codecatalyst-dev-environment-summary-alias-string
- name: DevEnvironmentSummaryCreatorIdString
  property_count: 0
  slug: amazon-codecatalyst-dev-environment-summary-creator-id-string
- name: DevEnvironmentSummaryList
  property_count: 0
  slug: amazon-codecatalyst-dev-environment-summary-list
- name: DevEnvironmentSummary
  property_count: 13
  slug: amazon-codecatalyst-dev-environment-summary
- name: EmailAddress
  property_count: 2
  slug: amazon-codecatalyst-email-address
- name: EventLogEntries
  property_count: 0
  slug: amazon-codecatalyst-event-log-entries
- name: EventLogEntry
  property_count: 15
  slug: amazon-codecatalyst-event-log-entry
- name: EventPayload
  property_count: 2
  slug: amazon-codecatalyst-event-payload
- name: ExecuteCommandSessionConfigurationArgumentsMemberString
  property_count: 0
  slug: amazon-codecatalyst-execute-command-session-configuration-arguments-member-string
- name: ExecuteCommandSessionConfigurationArguments
  property_count: 0
  slug: amazon-codecatalyst-execute-command-session-configuration-arguments
- name: ExecuteCommandSessionConfigurationCommandString
  property_count: 0
  slug: amazon-codecatalyst-execute-command-session-configuration-command-string
- name: ExecuteCommandSessionConfiguration
  property_count: 2
  slug: amazon-codecatalyst-execute-command-session-configuration
- name: FilterKey
  property_count: 0
  slug: amazon-codecatalyst-filter-key
- name: Filter
  property_count: 3
  slug: amazon-codecatalyst-filter
- name: Filters
  property_count: 0
  slug: amazon-codecatalyst-filters
- name: GetDevEnvironmentRequest
  property_count: 0
  slug: amazon-codecatalyst-get-dev-environment-request
- name: GetDevEnvironmentResponseAliasString
  property_count: 0
  slug: amazon-codecatalyst-get-dev-environment-response-alias-string
- name: GetDevEnvironmentResponseCreatorIdString
  property_count: 0
  slug: amazon-codecatalyst-get-dev-environment-response-creator-id-string
- name: GetDevEnvironmentResponse
  property_count: 13
  slug: amazon-codecatalyst-get-dev-environment-response
- name: GetProjectRequest
  property_count: 0
  slug: amazon-codecatalyst-get-project-request
- name: GetProjectResponse
  property_count: 4
  slug: amazon-codecatalyst-get-project-response
- name: GetSourceRepositoryCloneUrlsRequest
  property_count: 0
  slug: amazon-codecatalyst-get-source-repository-clone-urls-request
- name: GetSourceRepositoryCloneUrlsResponse
  property_count: 1
  slug: amazon-codecatalyst-get-source-repository-clone-urls-response
- name: GetSourceRepositoryRequest
  property_count: 0
  slug: amazon-codecatalyst-get-source-repository-request
- name: GetSourceRepositoryResponse
  property_count: 6
  slug: amazon-codecatalyst-get-source-repository-response
- name: GetSpaceRequest
  property_count: 0
  slug: amazon-codecatalyst-get-space-request
- name: GetSpaceResponse
  property_count: 4
  slug: amazon-codecatalyst-get-space-response
- name: GetSubscriptionRequest
  property_count: 0
  slug: amazon-codecatalyst-get-subscription-request
- name: GetSubscriptionResponse
  property_count: 2
  slug: amazon-codecatalyst-get-subscription-response
- name: GetUserDetailsRequestIdString
  property_count: 0
  slug: amazon-codecatalyst-get-user-details-request-id-string
- name: GetUserDetailsRequest
  property_count: 0
  slug: amazon-codecatalyst-get-user-details-request
- name: GetUserDetailsRequestUserNameString
  property_count: 0
  slug: amazon-codecatalyst-get-user-details-request-user-name-string
- name: GetUserDetailsResponse
  property_count: 5
  slug: amazon-codecatalyst-get-user-details-response
- name: GetWorkflowResponse
  property_count: 11
  slug: amazon-codecatalyst-get-workflow-response
- name: GetWorkflowRunRequest
  property_count: 3
  slug: amazon-codecatalyst-get-workflow-run-request
- name: GetWorkflowRunResponse
  property_count: 9
  slug: amazon-codecatalyst-get-workflow-run-response
- name: IdeConfigurationList
  property_count: 0
  slug: amazon-codecatalyst-ide-configuration-list
- name: IdeConfigurationNameString
  property_count: 0
  slug: amazon-codecatalyst-ide-configuration-name-string
- name: IdeConfigurationRuntimeString
  property_count: 0
  slug: amazon-codecatalyst-ide-configuration-runtime-string
- name: IdeConfiguration
  property_count: 2
  slug: amazon-codecatalyst-ide-configuration
- name: IdeNameString
  property_count: 0
  slug: amazon-codecatalyst-ide-name-string
- name: IdeRuntimeString
  property_count: 0
  slug: amazon-codecatalyst-ide-runtime-string
- name: Ide
  property_count: 2
  slug: amazon-codecatalyst-ide
- name: Ides
  property_count: 0
  slug: amazon-codecatalyst-ides
- name: InactivityTimeoutMinutes
  property_count: 0
  slug: amazon-codecatalyst-inactivity-timeout-minutes
- name: InstanceType
  property_count: 0
  slug: amazon-codecatalyst-instance-type
- name: ListAccessTokensRequestMaxResultsInteger
  property_count: 0
  slug: amazon-codecatalyst-list-access-tokens-request-max-results-integer
- name: ListAccessTokensRequestNextTokenString
  property_count: 0
  slug: amazon-codecatalyst-list-access-tokens-request-next-token-string
- name: ListAccessTokensRequest
  property_count: 2
  slug: amazon-codecatalyst-list-access-tokens-request
- name: ListAccessTokensResponse
  property_count: 2
  slug: amazon-codecatalyst-list-access-tokens-response
- name: ListDevEnvironmentSessionsRequestMaxResultsInteger
  property_count: 0
  slug: amazon-codecatalyst-list-dev-environment-sessions-request-max-results-integer
- name: ListDevEnvironmentSessionsRequestNextTokenString
  property_count: 0
  slug: amazon-codecatalyst-list-dev-environment-sessions-request-next-token-string
- name: ListDevEnvironmentSessionsRequest
  property_count: 2
  slug: amazon-codecatalyst-list-dev-environment-sessions-request
- name: ListDevEnvironmentSessionsResponse
  property_count: 2
  slug: amazon-codecatalyst-list-dev-environment-sessions-response
- name: ListDevEnvironmentsRequestMaxResultsInteger
  property_count: 0
  slug: amazon-codecatalyst-list-dev-environments-request-max-results-integer
- name: ListDevEnvironmentsRequestNextTokenString
  property_count: 0
  slug: amazon-codecatalyst-list-dev-environments-request-next-token-string
- name: ListDevEnvironmentsRequest
  property_count: 3
  slug: amazon-codecatalyst-list-dev-environments-request
- name: ListDevEnvironmentsResponse
  property_count: 2
  slug: amazon-codecatalyst-list-dev-environments-response
- name: ListEventLogsRequestMaxResultsInteger
  property_count: 0
  slug: amazon-codecatalyst-list-event-logs-request-max-results-integer
- name: ListEventLogsRequestNextTokenString
  property_count: 0
  slug: amazon-codecatalyst-list-event-logs-request-next-token-string
- name: ListEventLogsRequest
  property_count: 5
  slug: amazon-codecatalyst-list-event-logs-request
- name: ListEventLogsResponse
  property_count: 2
  slug: amazon-codecatalyst-list-event-logs-response
- name: ListProjectsRequestMaxResultsInteger
  property_count: 0
  slug: amazon-codecatalyst-list-projects-request-max-results-integer
- name: ListProjectsRequestNextTokenString
  property_count: 0
  slug: amazon-codecatalyst-list-projects-request-next-token-string
- name: ListProjectsRequest
  property_count: 3
  slug: amazon-codecatalyst-list-projects-request
- name: ListProjectsResponse
  property_count: 2
  slug: amazon-codecatalyst-list-projects-response
- name: ListSourceRepositoriesItem
  property_count: 5
  slug: amazon-codecatalyst-list-source-repositories-item
- name: ListSourceRepositoriesItems
  property_count: 0
  slug: amazon-codecatalyst-list-source-repositories-items
- name: ListSourceRepositoriesRequestMaxResultsInteger
  property_count: 0
  slug: amazon-codecatalyst-list-source-repositories-request-max-results-integer
- name: ListSourceRepositoriesRequestNextTokenString
  property_count: 0
  slug: amazon-codecatalyst-list-source-repositories-request-next-token-string
- name: ListSourceRepositoriesRequest
  property_count: 2
  slug: amazon-codecatalyst-list-source-repositories-request
- name: ListSourceRepositoriesResponse
  property_count: 2
  slug: amazon-codecatalyst-list-source-repositories-response
- name: ListSourceRepositoryBranchesItem
  property_count: 4
  slug: amazon-codecatalyst-list-source-repository-branches-item
- name: ListSourceRepositoryBranchesItems
  property_count: 0
  slug: amazon-codecatalyst-list-source-repository-branches-items
- name: ListSourceRepositoryBranchesRequestMaxResultsInteger
  property_count: 0
  slug: amazon-codecatalyst-list-source-repository-branches-request-max-results-integer
- name: ListSourceRepositoryBranchesRequestNextTokenString
  property_count: 0
  slug: amazon-codecatalyst-list-source-repository-branches-request-next-token-string
- name: ListSourceRepositoryBranchesRequest
  property_count: 2
  slug: amazon-codecatalyst-list-source-repository-branches-request
- name: ListSourceRepositoryBranchesResponse
  property_count: 2
  slug: amazon-codecatalyst-list-source-repository-branches-response
- name: ListSpacesRequestNextTokenString
  property_count: 0
  slug: amazon-codecatalyst-list-spaces-request-next-token-string
- name: ListSpacesRequest
  property_count: 1
  slug: amazon-codecatalyst-list-spaces-request
- name: ListSpacesResponse
  property_count: 2
  slug: amazon-codecatalyst-list-spaces-response
- name: ListWorkflowRunsRequest
  property_count: 6
  slug: amazon-codecatalyst-list-workflow-runs-request
- name: ListWorkflowRunsResponse
  property_count: 2
  slug: amazon-codecatalyst-list-workflow-runs-response
- name: ListWorkflowsRequest
  property_count: 5
  slug: amazon-codecatalyst-list-workflows-request
- name: NameString
  property_count: 0
  slug: amazon-codecatalyst-name-string
- name: OperationType
  property_count: 0
  slug: amazon-codecatalyst-operation-type
- name: PersistentStorageConfiguration
  property_count: 1
  slug: amazon-codecatalyst-persistent-storage-configuration
- name: PersistentStorageConfigurationSizeInGiBInteger
  property_count: 0
  slug: amazon-codecatalyst-persistent-storage-configuration-size-in-gi-b-integer
- name: PersistentStorage
  property_count: 1
  slug: amazon-codecatalyst-persistent-storage
- name: PersistentStorageSizeInGiBInteger
  property_count: 0
  slug: amazon-codecatalyst-persistent-storage-size-in-gi-b-integer
- name: ProjectDescription
  property_count: 0
  slug: amazon-codecatalyst-project-description
- name: ProjectDisplayName
  property_count: 0
  slug: amazon-codecatalyst-project-display-name
- name: ProjectInformation
  property_count: 2
  slug: amazon-codecatalyst-project-information
- name: ProjectListFilter
  property_count: 3
  slug: amazon-codecatalyst-project-list-filter
- name: ProjectListFilters
  property_count: 0
  slug: amazon-codecatalyst-project-list-filters
- name: ProjectSummaries
  property_count: 0
  slug: amazon-codecatalyst-project-summaries
- name: ProjectSummary
  property_count: 3
  slug: amazon-codecatalyst-project-summary
- name: RegionString
  property_count: 0
  slug: amazon-codecatalyst-region-string
- name: RepositoriesInput
  property_count: 0
  slug: amazon-codecatalyst-repositories-input
- name: RepositoryInput
  property_count: 2
  slug: amazon-codecatalyst-repository-input
- name: SensitiveString
  property_count: 0
  slug: amazon-codecatalyst-sensitive-string
- name: SourceRepositoryBranchRefString
  property_count: 0
  slug: amazon-codecatalyst-source-repository-branch-ref-string
- name: SourceRepositoryBranchString
  property_count: 0
  slug: amazon-codecatalyst-source-repository-branch-string
- name: SourceRepositoryDescriptionString
  property_count: 0
  slug: amazon-codecatalyst-source-repository-description-string
- name: SourceRepositoryIdString
  property_count: 0
  slug: amazon-codecatalyst-source-repository-id-string
- name: SourceRepositoryNameString
  property_count: 0
  slug: amazon-codecatalyst-source-repository-name-string
- name: SpaceDescription
  property_count: 0
  slug: amazon-codecatalyst-space-description
- name: SpaceSummaries
  property_count: 0
  slug: amazon-codecatalyst-space-summaries
- name: SpaceSummary
  property_count: 4
  slug: amazon-codecatalyst-space-summary
- name: StartDevEnvironmentRequest
  property_count: 3
  slug: amazon-codecatalyst-start-dev-environment-request
- name: StartDevEnvironmentResponse
  property_count: 4
  slug: amazon-codecatalyst-start-dev-environment-response
- name: StartDevEnvironmentSessionRequest
  property_count: 1
  slug: amazon-codecatalyst-start-dev-environment-session-request
- name: StartDevEnvironmentSessionResponse
  property_count: 5
  slug: amazon-codecatalyst-start-dev-environment-session-response
- name: StartDevEnvironmentSessionResponseSessionIdString
  property_count: 0
  slug: amazon-codecatalyst-start-dev-environment-session-response-session-id-string
- name: StartWorkflowRunRequest
  property_count: 4
  slug: amazon-codecatalyst-start-workflow-run-request
- name: StartWorkflowRunResponse
  property_count: 4
  slug: amazon-codecatalyst-start-workflow-run-response
- name: StatusReason
  property_count: 0
  slug: amazon-codecatalyst-status-reason
- name: StopDevEnvironmentRequest
  property_count: 0
  slug: amazon-codecatalyst-stop-dev-environment-request
- name: StopDevEnvironmentResponse
  property_count: 4
  slug: amazon-codecatalyst-stop-dev-environment-response
- name: StopDevEnvironmentSessionRequest
  property_count: 0
  slug: amazon-codecatalyst-stop-dev-environment-session-request
- name: StopDevEnvironmentSessionRequestSessionIdString
  property_count: 0
  slug: amazon-codecatalyst-stop-dev-environment-session-request-session-id-string
- name: StopDevEnvironmentSessionResponse
  property_count: 4
  slug: amazon-codecatalyst-stop-dev-environment-session-response
- name: StopDevEnvironmentSessionResponseSessionIdString
  property_count: 0
  slug: amazon-codecatalyst-stop-dev-environment-session-response-session-id-string
- name: StringList
  property_count: 0
  slug: amazon-codecatalyst-string-list
- name: String
  property_count: 0
  slug: amazon-codecatalyst-string
- name: SyntheticTimestamp_date_time
  property_count: 0
  slug: amazon-codecatalyst-synthetic-timestamp_date_time
- name: Timestamp
  property_count: 0
  slug: amazon-codecatalyst-timestamp
- name: UpdateDevEnvironmentRequestAliasString
  property_count: 0
  slug: amazon-codecatalyst-update-dev-environment-request-alias-string
- name: UpdateDevEnvironmentRequest
  property_count: 5
  slug: amazon-codecatalyst-update-dev-environment-request
- name: UpdateDevEnvironmentResponseAliasString
  property_count: 0
  slug: amazon-codecatalyst-update-dev-environment-response-alias-string
- name: UpdateDevEnvironmentResponse
  property_count: 8
  slug: amazon-codecatalyst-update-dev-environment-response
- name: UpdateProjectRequest
  property_count: 1
  slug: amazon-codecatalyst-update-project-request
- name: UpdateProjectResponse
  property_count: 4
  slug: amazon-codecatalyst-update-project-response
- name: UpdateSpaceRequest
  property_count: 1
  slug: amazon-codecatalyst-update-space-request
- name: UpdateSpaceResponse
  property_count: 3
  slug: amazon-codecatalyst-update-space-response
- name: UserIdentity
  property_count: 4
  slug: amazon-codecatalyst-user-identity
- name: UserType
  property_count: 0
  slug: amazon-codecatalyst-user-type
- name: Uuid
  property_count: 0
  slug: amazon-codecatalyst-uuid
- name: VerifySessionResponseIdentityString
  property_count: 0
  slug: amazon-codecatalyst-verify-session-response-identity-string
- name: VerifySessionResponse
  property_count: 1
  slug: amazon-codecatalyst-verify-session-response
json_structures:
- name: Amazon CodeCatalyst Access Token Id Structure
  property_count: 0
  slug: amazon-codecatalyst-access-token-id-structure
- name: Amazon CodeCatalyst Access Token Name Structure
  property_count: 0
  slug: amazon-codecatalyst-access-token-name-structure
- name: Amazon CodeCatalyst Access Token Secret Structure
  property_count: 0
  slug: amazon-codecatalyst-access-token-secret-structure
- name: Amazon CodeCatalyst Access Token Summaries Structure
  property_count: 0
  slug: amazon-codecatalyst-access-token-summaries-structure
- name: Amazon CodeCatalyst Access Token Summary Structure
  property_count: 3
  slug: amazon-codecatalyst-access-token-summary-structure
- name: Amazon CodeCatalyst Boolean Structure
  property_count: 0
  slug: amazon-codecatalyst-boolean-structure
- name: Amazon CodeCatalyst Client Token Structure
  property_count: 0
  slug: amazon-codecatalyst-client-token-structure
- name: Amazon CodeCatalyst Comparison Operator Structure
  property_count: 0
  slug: amazon-codecatalyst-comparison-operator-structure
- name: Amazon CodeCatalyst Create Access Token Request Structure
  property_count: 2
  slug: amazon-codecatalyst-create-access-token-request-structure
- name: Amazon CodeCatalyst Create Access Token Response Structure
  property_count: 4
  slug: amazon-codecatalyst-create-access-token-response-structure
- name: Amazon CodeCatalyst Create Dev Environment Request Alias String Structure
  property_count: 0
  slug: amazon-codecatalyst-create-dev-environment-request-alias-string-structure
- name: Amazon CodeCatalyst Create Dev Environment Request Structure
  property_count: 7
  slug: amazon-codecatalyst-create-dev-environment-request-structure
- name: Amazon CodeCatalyst Create Dev Environment Response Structure
  property_count: 3
  slug: amazon-codecatalyst-create-dev-environment-response-structure
- name: Amazon CodeCatalyst Create Project Request Structure
  property_count: 2
  slug: amazon-codecatalyst-create-project-request-structure
- name: Amazon CodeCatalyst Create Project Response Structure
  property_count: 4
  slug: amazon-codecatalyst-create-project-response-structure
- name: Amazon CodeCatalyst Create Source Repository Branch Request Structure
  property_count: 1
  slug: amazon-codecatalyst-create-source-repository-branch-request-structure
- name: Amazon CodeCatalyst Create Source Repository Branch Response Structure
  property_count: 4
  slug: amazon-codecatalyst-create-source-repository-branch-response-structure
- name: Amazon CodeCatalyst Create Source Repository Request Structure
  property_count: 1
  slug: amazon-codecatalyst-create-source-repository-request-structure
- name: Amazon CodeCatalyst Create Source Repository Response Structure
  property_count: 4
  slug: amazon-codecatalyst-create-source-repository-response-structure
- name: Amazon CodeCatalyst Delete Access Token Request Structure
  property_count: 0
  slug: amazon-codecatalyst-delete-access-token-request-structure
- name: Amazon CodeCatalyst Delete Access Token Response Structure
  property_count: 0
  slug: amazon-codecatalyst-delete-access-token-response-structure
- name: Amazon CodeCatalyst Delete Dev Environment Request Structure
  property_count: 0
  slug: amazon-codecatalyst-delete-dev-environment-request-structure
- name: Amazon CodeCatalyst Delete Dev Environment Response Structure
  property_count: 3
  slug: amazon-codecatalyst-delete-dev-environment-response-structure
- name: Amazon CodeCatalyst Delete Project Request Structure
  property_count: 0
  slug: amazon-codecatalyst-delete-project-request-structure
- name: Amazon CodeCatalyst Delete Project Response Structure
  property_count: 3
  slug: amazon-codecatalyst-delete-project-response-structure
- name: Amazon CodeCatalyst Delete Source Repository Request Structure
  property_count: 0
  slug: amazon-codecatalyst-delete-source-repository-request-structure
- name: Amazon CodeCatalyst Delete Source Repository Response Structure
  property_count: 3
  slug: amazon-codecatalyst-delete-source-repository-response-structure
- name: Amazon CodeCatalyst Delete Space Request Structure
  property_count: 0
  slug: amazon-codecatalyst-delete-space-request-structure
- name: Amazon CodeCatalyst Delete Space Response Structure
  property_count: 2
  slug: amazon-codecatalyst-delete-space-response-structure
- name: Amazon CodeCatalyst Dev Environment Access Details Structure
  property_count: 2
  slug: amazon-codecatalyst-dev-environment-access-details-structure
- name: Amazon CodeCatalyst Dev Environment Repository Summaries Structure
  property_count: 0
  slug: amazon-codecatalyst-dev-environment-repository-summaries-structure
- name: Amazon CodeCatalyst Dev Environment Repository Summary Structure
  property_count: 2
  slug: amazon-codecatalyst-dev-environment-repository-summary-structure
- name: Amazon CodeCatalyst Dev Environment Session Configuration Structure
  property_count: 2
  slug: amazon-codecatalyst-dev-environment-session-configuration-structure
- name: Amazon CodeCatalyst Dev Environment Session Summary Id String Structure
  property_count: 0
  slug: amazon-codecatalyst-dev-environment-session-summary-id-string-structure
- name: Amazon CodeCatalyst Dev Environment Session Summary Structure
  property_count: 5
  slug: amazon-codecatalyst-dev-environment-session-summary-structure
- name: Amazon CodeCatalyst Dev Environment Session Type Structure
  property_count: 0
  slug: amazon-codecatalyst-dev-environment-session-type-structure
- name: Amazon CodeCatalyst Dev Environment Sessions Summary List Structure
  property_count: 0
  slug: amazon-codecatalyst-dev-environment-sessions-summary-list-structure
- name: Amazon CodeCatalyst Dev Environment Status Structure
  property_count: 0
  slug: amazon-codecatalyst-dev-environment-status-structure
- name: Amazon CodeCatalyst Dev Environment Summary Alias String Structure
  property_count: 0
  slug: amazon-codecatalyst-dev-environment-summary-alias-string-structure
- name: Amazon CodeCatalyst Dev Environment Summary Creator Id String Structure
  property_count: 0
  slug: amazon-codecatalyst-dev-environment-summary-creator-id-string-structure
- name: Amazon CodeCatalyst Dev Environment Summary List Structure
  property_count: 0
  slug: amazon-codecatalyst-dev-environment-summary-list-structure
- name: Amazon CodeCatalyst Dev Environment Summary Structure
  property_count: 13
  slug: amazon-codecatalyst-dev-environment-summary-structure
- name: Amazon CodeCatalyst Email Address Structure
  property_count: 2
  slug: amazon-codecatalyst-email-address-structure
- name: Amazon CodeCatalyst Event Log Entries Structure
  property_count: 0
  slug: amazon-codecatalyst-event-log-entries-structure
- name: Amazon CodeCatalyst Event Log Entry Structure
  property_count: 15
  slug: amazon-codecatalyst-event-log-entry-structure
- name: Amazon CodeCatalyst Event Payload Structure
  property_count: 2
  slug: amazon-codecatalyst-event-payload-structure
- name: Amazon CodeCatalyst Execute Command Session Configuration Arguments Member String Structure
  property_count: 0
  slug: amazon-codecatalyst-execute-command-session-configuration-arguments-member-string-structure
- name: Amazon CodeCatalyst Execute Command Session Configuration Arguments Structure
  property_count: 0
  slug: amazon-codecatalyst-execute-command-session-configuration-arguments-structure
- name: Amazon CodeCatalyst Execute Command Session Configuration Command String Structure
  property_count: 0
  slug: amazon-codecatalyst-execute-command-session-configuration-command-string-structure
- name: Amazon CodeCatalyst Execute Command Session Configuration Structure
  property_count: 2
  slug: amazon-codecatalyst-execute-command-session-configuration-structure
- name: Amazon CodeCatalyst Filter Key Structure
  property_count: 0
  slug: amazon-codecatalyst-filter-key-structure
- name: Amazon CodeCatalyst Filter Structure
  property_count: 3
  slug: amazon-codecatalyst-filter-structure
- name: Amazon CodeCatalyst Filters Structure
  property_count: 0
  slug: amazon-codecatalyst-filters-structure
- name: Amazon CodeCatalyst Get Dev Environment Request Structure
  property_count: 0
  slug: amazon-codecatalyst-get-dev-environment-request-structure
- name: Amazon CodeCatalyst Get Dev Environment Response Alias String Structure
  property_count: 0
  slug: amazon-codecatalyst-get-dev-environment-response-alias-string-structure
- name: Amazon CodeCatalyst Get Dev Environment Response Creator Id String Structure
  property_count: 0
  slug: amazon-codecatalyst-get-dev-environment-response-creator-id-string-structure
- name: Amazon CodeCatalyst Get Dev Environment Response Structure
  property_count: 13
  slug: amazon-codecatalyst-get-dev-environment-response-structure
- name: Amazon CodeCatalyst Get Project Request Structure
  property_count: 0
  slug: amazon-codecatalyst-get-project-request-structure
- name: Amazon CodeCatalyst Get Project Response Structure
  property_count: 4
  slug: amazon-codecatalyst-get-project-response-structure
- name: Amazon CodeCatalyst Get Source Repository Clone Urls Request Structure
  property_count: 0
  slug: amazon-codecatalyst-get-source-repository-clone-urls-request-structure
- name: Amazon CodeCatalyst Get Source Repository Clone Urls Response Structure
  property_count: 1
  slug: amazon-codecatalyst-get-source-repository-clone-urls-response-structure
- name: Amazon CodeCatalyst Get Source Repository Request Structure
  property_count: 0
  slug: amazon-codecatalyst-get-source-repository-request-structure
- name: Amazon CodeCatalyst Get Source Repository Response Structure
  property_count: 6
  slug: amazon-codecatalyst-get-source-repository-response-structure
- name: Amazon CodeCatalyst Get Space Request Structure
  property_count: 0
  slug: amazon-codecatalyst-get-space-request-structure
- name: Amazon CodeCatalyst Get Space Response Structure
  property_count: 4
  slug: amazon-codecatalyst-get-space-response-structure
- name: Amazon CodeCatalyst Get Subscription Request Structure
  property_count: 0
  slug: amazon-codecatalyst-get-subscription-request-structure
- name: Amazon CodeCatalyst Get Subscription Response Structure
  property_count: 2
  slug: amazon-codecatalyst-get-subscription-response-structure
- name: Amazon CodeCatalyst Get User Details Request Id String Structure
  property_count: 0
  slug: amazon-codecatalyst-get-user-details-request-id-string-structure
- name: Amazon CodeCatalyst Get User Details Request Structure
  property_count: 0
  slug: amazon-codecatalyst-get-user-details-request-structure
- name: Amazon CodeCatalyst Get User Details Request User Name String Structure
  property_count: 0
  slug: amazon-codecatalyst-get-user-details-request-user-name-string-structure
- name: Amazon CodeCatalyst Get User Details Response Structure
  property_count: 5
  slug: amazon-codecatalyst-get-user-details-response-structure
- name: Amazon CodeCatalyst Ide Configuration List Structure
  property_count: 0
  slug: amazon-codecatalyst-ide-configuration-list-structure
- name: Amazon CodeCatalyst Ide Configuration Name String Structure
  property_count: 0
  slug: amazon-codecatalyst-ide-configuration-name-string-structure
- name: Amazon CodeCatalyst Ide Configuration Runtime String Structure
  property_count: 0
  slug: amazon-codecatalyst-ide-configuration-runtime-string-structure
- name: Amazon CodeCatalyst Ide Configuration Structure
  property_count: 2
  slug: amazon-codecatalyst-ide-configuration-structure
- name: Amazon CodeCatalyst Ide Name String Structure
  property_count: 0
  slug: amazon-codecatalyst-ide-name-string-structure
- name: Amazon CodeCatalyst Ide Runtime String Structure
  property_count: 0
  slug: amazon-codecatalyst-ide-runtime-string-structure
- name: Amazon CodeCatalyst Ide Structure
  property_count: 2
  slug: amazon-codecatalyst-ide-structure
- name: Amazon CodeCatalyst Ides Structure
  property_count: 0
  slug: amazon-codecatalyst-ides-structure
- name: Amazon CodeCatalyst Inactivity Timeout Minutes Structure
  property_count: 0
  slug: amazon-codecatalyst-inactivity-timeout-minutes-structure
- name: Amazon CodeCatalyst Instance Type Structure
  property_count: 0
  slug: amazon-codecatalyst-instance-type-structure
- name: Amazon CodeCatalyst List Access Tokens Request Max Results Integer Structure
  property_count: 0
  slug: amazon-codecatalyst-list-access-tokens-request-max-results-integer-structure
- name: Amazon CodeCatalyst List Access Tokens Request Next Token String Structure
  property_count: 0
  slug: amazon-codecatalyst-list-access-tokens-request-next-token-string-structure
- name: Amazon CodeCatalyst List Access Tokens Request Structure
  property_count: 2
  slug: amazon-codecatalyst-list-access-tokens-request-structure
- name: Amazon CodeCatalyst List Access Tokens Response Structure
  property_count: 2
  slug: amazon-codecatalyst-list-access-tokens-response-structure
- name: Amazon CodeCatalyst List Dev Environment Sessions Request Max Results Integer Structure
  property_count: 0
  slug: amazon-codecatalyst-list-dev-environment-sessions-request-max-results-integer-structure
- name: Amazon CodeCatalyst List Dev Environment Sessions Request Next Token String Structure
  property_count: 0
  slug: amazon-codecatalyst-list-dev-environment-sessions-request-next-token-string-structure
- name: Amazon CodeCatalyst List Dev Environment Sessions Request Structure
  property_count: 2
  slug: amazon-codecatalyst-list-dev-environment-sessions-request-structure
- name: Amazon CodeCatalyst List Dev Environment Sessions Response Structure
  property_count: 2
  slug: amazon-codecatalyst-list-dev-environment-sessions-response-structure
- name: Amazon CodeCatalyst List Dev Environments Request Max Results Integer Structure
  property_count: 0
  slug: amazon-codecatalyst-list-dev-environments-request-max-results-integer-structure
- name: Amazon CodeCatalyst List Dev Environments Request Next Token String Structure
  property_count: 0
  slug: amazon-codecatalyst-list-dev-environments-request-next-token-string-structure
- name: Amazon CodeCatalyst List Dev Environments Request Structure
  property_count: 3
  slug: amazon-codecatalyst-list-dev-environments-request-structure
- name: Amazon CodeCatalyst List Dev Environments Response Structure
  property_count: 2
  slug: amazon-codecatalyst-list-dev-environments-response-structure
- name: Amazon CodeCatalyst List Event Logs Request Max Results Integer Structure
  property_count: 0
  slug: amazon-codecatalyst-list-event-logs-request-max-results-integer-structure
- name: Amazon CodeCatalyst List Event Logs Request Next Token String Structure
  property_count: 0
  slug: amazon-codecatalyst-list-event-logs-request-next-token-string-structure
- name: Amazon CodeCatalyst List Event Logs Request Structure
  property_count: 5
  slug: amazon-codecatalyst-list-event-logs-request-structure
- name: Amazon CodeCatalyst List Event Logs Response Structure
  property_count: 2
  slug: amazon-codecatalyst-list-event-logs-response-structure
- name: Amazon CodeCatalyst List Projects Request Max Results Integer Structure
  property_count: 0
  slug: amazon-codecatalyst-list-projects-request-max-results-integer-structure
- name: Amazon CodeCatalyst List Projects Request Next Token String Structure
  property_count: 0
  slug: amazon-codecatalyst-list-projects-request-next-token-string-structure
- name: Amazon CodeCatalyst List Projects Request Structure
  property_count: 3
  slug: amazon-codecatalyst-list-projects-request-structure
- name: Amazon CodeCatalyst List Projects Response Structure
  property_count: 2
  slug: amazon-codecatalyst-list-projects-response-structure
- name: Amazon CodeCatalyst List Source Repositories Item Structure
  property_count: 5
  slug: amazon-codecatalyst-list-source-repositories-item-structure
- name: Amazon CodeCatalyst List Source Repositories Items Structure
  property_count: 0
  slug: amazon-codecatalyst-list-source-repositories-items-structure
- name: Amazon CodeCatalyst List Source Repositories Request Max Results Integer Structure
  property_count: 0
  slug: amazon-codecatalyst-list-source-repositories-request-max-results-integer-structure
- name: Amazon CodeCatalyst List Source Repositories Request Next Token String Structure
  property_count: 0
  slug: amazon-codecatalyst-list-source-repositories-request-next-token-string-structure
- name: Amazon CodeCatalyst List Source Repositories Request Structure
  property_count: 2
  slug: amazon-codecatalyst-list-source-repositories-request-structure
- name: Amazon CodeCatalyst List Source Repositories Response Structure
  property_count: 2
  slug: amazon-codecatalyst-list-source-repositories-response-structure
- name: Amazon CodeCatalyst List Source Repository Branches Item Structure
  property_count: 4
  slug: amazon-codecatalyst-list-source-repository-branches-item-structure
- name: Amazon CodeCatalyst List Source Repository Branches Items Structure
  property_count: 0
  slug: amazon-codecatalyst-list-source-repository-branches-items-structure
- name: Amazon CodeCatalyst List Source Repository Branches Request Max Results Integer Structure
  property_count: 0
  slug: amazon-codecatalyst-list-source-repository-branches-request-max-results-integer-structure
- name: Amazon CodeCatalyst List Source Repository Branches Request Next Token String Structure
  property_count: 0
  slug: amazon-codecatalyst-list-source-repository-branches-request-next-token-string-structure
- name: Amazon CodeCatalyst List Source Repository Branches Request Structure
  property_count: 2
  slug: amazon-codecatalyst-list-source-repository-branches-request-structure
- name: Amazon CodeCatalyst List Source Repository Branches Response Structure
  property_count: 2
  slug: amazon-codecatalyst-list-source-repository-branches-response-structure
- name: Amazon CodeCatalyst List Spaces Request Next Token String Structure
  property_count: 0
  slug: amazon-codecatalyst-list-spaces-request-next-token-string-structure
- name: Amazon CodeCatalyst List Spaces Request Structure
  property_count: 1
  slug: amazon-codecatalyst-list-spaces-request-structure
- name: Amazon CodeCatalyst List Spaces Response Structure
  property_count: 2
  slug: amazon-codecatalyst-list-spaces-response-structure
- name: Amazon CodeCatalyst Name String Structure
  property_count: 0
  slug: amazon-codecatalyst-name-string-structure
- name: Amazon CodeCatalyst Operation Type Structure
  property_count: 0
  slug: amazon-codecatalyst-operation-type-structure
- name: Amazon CodeCatalyst Persistent Storage Configuration Size In Gi B Integer Structure
  property_count: 0
  slug: amazon-codecatalyst-persistent-storage-configuration-size-in-gi-b-integer-structure
- name: Amazon CodeCatalyst Persistent Storage Configuration Structure
  property_count: 1
  slug: amazon-codecatalyst-persistent-storage-configuration-structure
- name: Amazon CodeCatalyst Persistent Storage Size In Gi B Integer Structure
  property_count: 0
  slug: amazon-codecatalyst-persistent-storage-size-in-gi-b-integer-structure
- name: Amazon CodeCatalyst Persistent Storage Structure
  property_count: 1
  slug: amazon-codecatalyst-persistent-storage-structure
- name: Amazon CodeCatalyst Project Description Structure
  property_count: 0
  slug: amazon-codecatalyst-project-description-structure
- name: Amazon CodeCatalyst Project Display Name Structure
  property_count: 0
  slug: amazon-codecatalyst-project-display-name-structure
- name: Amazon CodeCatalyst Project Information Structure
  property_count: 2
  slug: amazon-codecatalyst-project-information-structure
- name: Amazon CodeCatalyst Project List Filter Structure
  property_count: 3
  slug: amazon-codecatalyst-project-list-filter-structure
- name: Amazon CodeCatalyst Project List Filters Structure
  property_count: 0
  slug: amazon-codecatalyst-project-list-filters-structure
- name: Amazon CodeCatalyst Project Summaries Structure
  property_count: 0
  slug: amazon-codecatalyst-project-summaries-structure
- name: Amazon CodeCatalyst Project Summary Structure
  property_count: 3
  slug: amazon-codecatalyst-project-summary-structure
- name: Amazon CodeCatalyst Region String Structure
  property_count: 0
  slug: amazon-codecatalyst-region-string-structure
- name: Amazon CodeCatalyst Repositories Input Structure
  property_count: 0
  slug: amazon-codecatalyst-repositories-input-structure
- name: Amazon CodeCatalyst Repository Input Structure
  property_count: 2
  slug: amazon-codecatalyst-repository-input-structure
- name: Amazon CodeCatalyst Sensitive String Structure
  property_count: 0
  slug: amazon-codecatalyst-sensitive-string-structure
- name: Amazon CodeCatalyst Source Repository Branch Ref String Structure
  property_count: 0
  slug: amazon-codecatalyst-source-repository-branch-ref-string-structure
- name: Amazon CodeCatalyst Source Repository Branch String Structure
  property_count: 0
  slug: amazon-codecatalyst-source-repository-branch-string-structure
- name: Amazon CodeCatalyst Source Repository Description String Structure
  property_count: 0
  slug: amazon-codecatalyst-source-repository-description-string-structure
- name: Amazon CodeCatalyst Source Repository Id String Structure
  property_count: 0
  slug: amazon-codecatalyst-source-repository-id-string-structure
- name: Amazon CodeCatalyst Source Repository Name String Structure
  property_count: 0
  slug: amazon-codecatalyst-source-repository-name-string-structure
- name: Amazon CodeCatalyst Space Description Structure
  property_count: 0
  slug: amazon-codecatalyst-space-description-structure
- name: Amazon CodeCatalyst Space Summaries Structure
  property_count: 0
  slug: amazon-codecatalyst-space-summaries-structure
- name: Amazon CodeCatalyst Space Summary Structure
  property_count: 4
  slug: amazon-codecatalyst-space-summary-structure
- name: Amazon CodeCatalyst Start Dev Environment Request Structure
  property_count: 3
  slug: amazon-codecatalyst-start-dev-environment-request-structure
- name: Amazon CodeCatalyst Start Dev Environment Response Structure
  property_count: 4
  slug: amazon-codecatalyst-start-dev-environment-response-structure
- name: Amazon CodeCatalyst Start Dev Environment Session Request Structure
  property_count: 1
  slug: amazon-codecatalyst-start-dev-environment-session-request-structure
- name: Amazon CodeCatalyst Start Dev Environment Session Response Session Id String Structure
  property_count: 0
  slug: amazon-codecatalyst-start-dev-environment-session-response-session-id-string-structure
- name: Amazon CodeCatalyst Start Dev Environment Session Response Structure
  property_count: 5
  slug: amazon-codecatalyst-start-dev-environment-session-response-structure
- name: Amazon CodeCatalyst Status Reason Structure
  property_count: 0
  slug: amazon-codecatalyst-status-reason-structure
- name: Amazon CodeCatalyst Stop Dev Environment Request Structure
  property_count: 0
  slug: amazon-codecatalyst-stop-dev-environment-request-structure
- name: Amazon CodeCatalyst Stop Dev Environment Response Structure
  property_count: 4
  slug: amazon-codecatalyst-stop-dev-environment-response-structure
- name: Amazon CodeCatalyst Stop Dev Environment Session Request Session Id String Structure
  property_count: 0
  slug: amazon-codecatalyst-stop-dev-environment-session-request-session-id-string-structure
- name: Amazon CodeCatalyst Stop Dev Environment Session Request Structure
  property_count: 0
  slug: amazon-codecatalyst-stop-dev-environment-session-request-structure
- name: Amazon CodeCatalyst Stop Dev Environment Session Response Session Id String Structure
  property_count: 0
  slug: amazon-codecatalyst-stop-dev-environment-session-response-session-id-string-structure
- name: Amazon CodeCatalyst Stop Dev Environment Session Response Structure
  property_count: 4
  slug: amazon-codecatalyst-stop-dev-environment-session-response-structure
- name: Amazon CodeCatalyst String List Structure
  property_count: 0
  slug: amazon-codecatalyst-string-list-structure
- name: Amazon CodeCatalyst String Structure
  property_count: 0
  slug: amazon-codecatalyst-string-structure
- name: Amazon CodeCatalyst Synthetic Timestamp_Date_Time Structure
  property_count: 0
  slug: amazon-codecatalyst-synthetic-timestamp_date_time-structure
- name: Amazon CodeCatalyst Timestamp Structure
  property_count: 0
  slug: amazon-codecatalyst-timestamp-structure
- name: Amazon CodeCatalyst Update Dev Environment Request Alias String Structure
  property_count: 0
  slug: amazon-codecatalyst-update-dev-environment-request-alias-string-structure
- name: Amazon CodeCatalyst Update Dev Environment Request Structure
  property_count: 5
  slug: amazon-codecatalyst-update-dev-environment-request-structure
- name: Amazon CodeCatalyst Update Dev Environment Response Alias String Structure
  property_count: 0
  slug: amazon-codecatalyst-update-dev-environment-response-alias-string-structure
- name: Amazon CodeCatalyst Update Dev Environment Response Structure
  property_count: 8
  slug: amazon-codecatalyst-update-dev-environment-response-structure
- name: Amazon CodeCatalyst Update Project Request Structure
  property_count: 1
  slug: amazon-codecatalyst-update-project-request-structure
- name: Amazon CodeCatalyst Update Project Response Structure
  property_count: 4
  slug: amazon-codecatalyst-update-project-response-structure
- name: Amazon CodeCatalyst Update Space Request Structure
  property_count: 1
  slug: amazon-codecatalyst-update-space-request-structure
- name: Amazon CodeCatalyst Update Space Response Structure
  property_count: 3
  slug: amazon-codecatalyst-update-space-response-structure
- name: Amazon CodeCatalyst User Identity Structure
  property_count: 4
  slug: amazon-codecatalyst-user-identity-structure
- name: Amazon CodeCatalyst User Type Structure
  property_count: 0
  slug: amazon-codecatalyst-user-type-structure
- name: Amazon CodeCatalyst Uuid Structure
  property_count: 0
  slug: amazon-codecatalyst-uuid-structure
- name: Amazon CodeCatalyst Verify Session Response Identity String Structure
  property_count: 0
  slug: amazon-codecatalyst-verify-session-response-identity-string-structure
- name: Amazon CodeCatalyst Verify Session Response Structure
  property_count: 1
  slug: amazon-codecatalyst-verify-session-response-structure
jsonld:
- class_count: 92
  name: Amazon Codecatalyst Context
  property_count: 74
  slug: amazon-codecatalyst-context
layout: provider
modified: '2026-09-16'
name: Amazon CodeCatalyst
nav: Providers
network: true
overview: 'Amazon CodeCatalyst is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Session API, Spaces API, Codecatalyst Devenvironments API, and 4 more. Tagged areas include Amazon, Amazon Web Services, Developer Tools, CI/CD, and Collaboration.


  The Amazon CodeCatalyst catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon CodeCatalyst''s developer surface includes changelog, support, authentication, getting-started guide, pricing, developer console, developer portal, and 47 more developer resources.'
plans:
- name: Amazon CodeCatalyst Plans Pricing
  plan_count: 3
  slug: amazon-codecatalyst-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 2
  name: Amazon CodeCatalyst Rate Limits
  slug: amazon-codecatalyst-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon CodeCatalyst — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-codecatalyst-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Amazon CodeCatalyst API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 2
  slug: amazon-codecatalyst-rules
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Amazon CodeCatalyst API Rules
  rule_count: 21
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 11
  slug: amazon-codecatalyst-spectral-rules
score:
  band: exemplar
  composite: 72.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.2
  coverage:
    artifact_dirs: 46
    catalog_earned: 92.0
    catalog_earned_first_party: 20.0
    catalog_gap: 23.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 85.2
    developer_ergonomics: 64.0
    discoverability: 80.4
    operational_transparency: 69.0
  previous_composite: 72.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-codecatalyst/amazon-codecatalyst-2026-07-25T195952.png
security:
- kind: authentication
  name: Amazon CodeCatalyst Authentication
  slug: amazon-codecatalyst-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon CodeCatalyst Domain Security
  slug: amazon-codecatalyst-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon CodeCatalyst Vulnerability Disclosure
  slug: amazon-codecatalyst-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon CodeCatalyst Trust Center
  slug: amazon-codecatalyst-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-codecatalyst
tags:
- Amazon
- Amazon Web Services
- Developer Tools
- CI/CD
- Collaboration
- DevOps
- Version Control
use_cases:
- description: Use Dev Environments to eliminate local development setup time, allowing new developers to be productive within minutes on any project.
  name: Rapid Developer Onboarding
- description: Create and enforce consistent build, test, and deployment workflows across all projects in a space, reducing inconsistency and manual pipeline maintenance.
  name: Standardized CI/CD Pipelines
- description: Enable distributed teams to collaborate on source code through integrated repositories, pull requests, and code review workflows.
  name: Collaborative Code Development
website: https://aws.amazon.com/codecatalyst/
---
