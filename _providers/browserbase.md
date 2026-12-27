---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 1
  name: Browserbase Agentic Access
  operation_count: 66
  slug: browserbase-agentic-access
  summary_line: 66 operations · 28 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.browserbase.com
  baseurl_source: declared
  description: The Extensions API from Browserbase — 2 operation(s) for extensions.
  name: Browserbase Extensions API
  phrasing_intents:
  - id: Extensions_upload
    intent: Upload a browser extension
    question: How do I upload a browser extension so it can be used in Browserbase?
  - id: Extensions_get
    intent: Get a browser extension
    question: What does a particular extension on my account contain?
  - id: Extensions_delete
    intent: Delete a browser extension
    question: How do I remove an extension I uploaded?
  phrasing_ops: 3
  slug: browserbase-extensions-api
- baseURL: https://api.browserbase.com
  baseurl_source: declared
  description: The Projects API from Browserbase — 3 operation(s) for projects.
  name: Browserbase Projects API
  phrasing_intents:
  - id: Projects_list
    intent: List my Browserbase projects
    question: Which Browserbase projects do I have?
  - id: Projects_get
    intent: Get a Browserbase project
    question: How do I look up one Browserbase project by id?
  - id: Projects_usage
    intent: Get a project's usage
    question: How many tokens has a project used?
  phrasing_ops: 3
  slug: browserbase-projects-api
- baseURL: https://api.browserbase.com
  baseurl_source: declared
  description: The Sessions API from Browserbase — 6 operation(s) for sessions.
  name: Browserbase Sessions API
  phrasing_intents:
  - id: Sessions_list
    intent: List browser sessions
    question: Which browser sessions are currently running?
  - id: Sessions_create
    intent: Create a browser session
    question: How do I start a new browser session?
  - id: Sessions_get
    intent: Get a browser session
    question: What is the current status of a browser session?
  - id: Sessions_update
    intent: Request a session complete
    question: How do I tell a session to finish early?
  - id: Sessions_getDebug
    intent: Get live view URLs for a session
    question: Can I get live view URLs for debugging a session?
  - id: Sessions_getLogs
    intent: Get a session's logs
    question: Where can I read the logs from a browser session?
  - id: Sessions_createRecordingDownloads
    intent: Request session recording downloads
    question: How do I get MP4 downloads of each page a session recorded?
  - id: Sessions_listRecordingDownloads
    intent: List session recording download status
    question: Which pages of a session recording are ready to download?
  phrasing_ops: 11
  slug: browserbase-sessions-api
- baseURL: https://api.browserbase.com
  baseurl_source: declared
  description: The Agents API from Browserbase — 7 operation(s) for agents.
  name: Browserbase Agents API
  phrasing_intents:
  - id: Agents_create
    intent: Create a reusable agent
    question: How do I save a reusable agent with a system prompt?
  - id: Agents_list
    intent: List my reusable agents
    question: Which reusable agents have I saved in Browserbase?
  - id: AgentRuns_create
    intent: Run an agent on a task
    question: How do I get an agent to search the web and fill a form for me?
  - id: AgentRuns_list
    intent: List my agent runs
    question: What runs have my agents completed?
  - id: AgentRuns_get
    intent: Get an agent run
    question: What is the current status of an agent run?
  - id: AgentRuns_messages
    intent: List messages from an agent run
    question: What did the agent say during a run?
  - id: AgentRuns_resume
    intent: Resume a paused agent run
    question: How do I answer a verification code the agent asked for?
  - id: AgentRuns_stop
    intent: Stop an in-progress agent run
    question: How do I cancel an agent run that is still running?
  phrasing_ops: 11
  slug: browserbase-agents-api
- baseURL: https://api.browserbase.com
  baseurl_source: declared
  description: The Certificates API from Browserbase — 2 operation(s) for certificates.
  name: Browserbase Certificates API
  phrasing_intents:
  - id: Certificates_upload
    intent: Upload a certificate file
    question: How do I upload a certificate to use with my browser sessions?
  - id: Certificates_list
    intent: List my uploaded certificates
    question: Which certificates have I uploaded to Browserbase?
  - id: Certificates_get
    intent: Get a certificate
    question: How do I view one certificate I uploaded?
  - id: Certificates_delete
    intent: Delete a certificate
    question: How do I remove a certificate I no longer need?
  phrasing_ops: 4
  slug: browserbase-certificates-api
- baseURL: https://api.browserbase.com
  baseurl_source: declared
  description: The Downloads API from Browserbase — 2 operation(s) for downloads.
  name: Browserbase Downloads API
  phrasing_intents:
  - id: Downloads_list
    intent: List downloads from a session
    question: Which files has my browser session downloaded?
  - id: Downloads_get
    intent: Get a completed browser session download
    question: Where do I download the file my browser session recorded?
  - id: Downloads_delete
    intent: Delete a download file
    question: How do I remove a downloaded file from storage?
  phrasing_ops: 3
  slug: browserbase-downloads-api
- baseURL: https://api.browserbase.com
  baseurl_source: declared
  description: The Fetch API from Browserbase — 1 operation(s) for fetch.
  name: Browserbase Fetch API
  phrasing_intents:
  - id: Fetch_create
    intent: Fetch a web page and its headers
    question: How do I scrape a web page and return its raw content?
  phrasing_ops: 1
  slug: browserbase-fetch-api
- baseURL: https://api.browserbase.com
  baseurl_source: declared
  description: The Functions API from Browserbase — 13 operation(s) for functions.
  name: Browserbase Functions API
  phrasing_intents:
  - id: Functions_list
    intent: List my functions
    question: Which functions have I created in Browserbase?
  - id: FunctionBuilds_list
    intent: List function builds
    question: What builds have been run for my functions?
  - id: FunctionBuilds_get
    intent: Get a function build
    question: What happened in a specific function build?
  - id: FunctionBuilds_getLogs
    intent: Get a function build's logs
    question: Can I read the logs from a function build?
  - id: Invocations_get
    intent: Get a function invocation
    question: What was the result of a specific function invocation?
  - id: Invocations_getLogs
    intent: Get the logs for a function invocation
    question: What did my browser function call log during its run?
  - id: FunctionVersions_get
    intent: Get a function version
    question: What does a particular function version contain?
  - id: FunctionVersions_listInvocations
    intent: List invocations of a function version
    question: Which invocations used a given function version?
  phrasing_ops: 14
  slug: browserbase-functions-api
- baseURL: https://api.browserbase.com
  baseurl_source: declared
  description: The Search API from Browserbase — 1 operation(s) for search.
  name: Browserbase Search API
  phrasing_intents:
  - id: Search_web
    intent: Search the web and return structured results
    question: How do I search the web and get structured results back?
  phrasing_ops: 1
  slug: browserbase-search-api
- baseURL: https://api.browserbase.com
  baseurl_source: declared
  description: The Secrets API from Browserbase — 3 operation(s) for secrets.
  name: Browserbase Secrets API
  phrasing_intents:
  - id: Secrets_list
    intent: List project secrets
    question: Which secrets are stored in my Browserbase project?
  - id: Secrets_create
    intent: Store a sealed secret
    question: How do I store a secret value that is encrypted before sending?
  - id: Secrets_getKeypair
    intent: Get the project's sealed secret keypair
    question: Where do I get the public key to seal a secret value?
  - id: Secrets_get
    intent: Get a secret
    question: How do I fetch a stored secret by its id?
  - id: Secrets_delete
    intent: Delete a secret
    question: How do I remove a secret from my project?
  - id: Secrets_update
    intent: Replace a secret's value
    question: How do I rotate a secret's value without changing its name?
  phrasing_ops: 6
  slug: browserbase-secrets-api
- baseURL: https://api.browserbase.com
  baseurl_source: declared
  description: The Webhooks API from Browserbase — 3 operation(s) for webhooks.
  name: Browserbase Webhooks API
  phrasing_intents:
  - id: Webhooks_create
    intent: Register an HTTPS endpoint for events
    question: How do I get Browserbase events delivered to my own HTTPS endpoint?
  - id: Webhooks_list
    intent: List project webhooks
    question: Which HTTPS endpoints am I receiving Browserbase events at?
  - id: Webhooks_get
    intent: Get a webhook's endpoint and event types
    question: What URL and event types does a given webhook use?
  - id: Webhooks_update
    intent: Change a webhook's endpoint or event types
    question: Can I point an existing webhook at a different HTTPS endpoint?
  - id: Webhooks_delete
    intent: Delete a webhook
    question: How do I stop Browserbase from delivering events to an endpoint?
  - id: Webhooks_rotateSecret
    intent: Rotate a webhook's signing secret
    question: How do I rotate the signing secret on a webhook?
  phrasing_ops: 6
  slug: browserbase-webhooks-api
- baseURL: https://api.browserbase.com
  baseurl_source: declared
  description: The Contexts API from Browserbase, for contexts.
  name: Browserbase Contexts API
  phrasing_intents:
  - id: Contexts_create
    intent: Create a browser context
    question: How do I create a new browser context for my automation?
  - id: Contexts_get
    intent: Get a browser context
    question: What are the details of a specific browser context?
  - id: Contexts_delete
    intent: Delete a browser context
    question: How do I delete a browser context I no longer need?
  phrasing_ops: 3
  slug: browserbase-contexts-api
- baseURL: https://api.browserbase.com
  baseurl_source: declared
  description: The Labels API from Browserbase, for labels.
  name: Browserbase Labels API
  slug: browserbase-labels-api
- baseURL: https://api.browserbase.com
  baseurl_source: declared
  description: The Navigation Policies API from Browserbase, for navigation policies.
  name: Browserbase Navigation Policies API
  slug: browserbase-navigation-policies-api
artifact_total: 70
asyncapis:
- description: ''
  name: Browserbase Webhooks
  slug: browserbase-webhooks
collections:
- collection_type: open
  name: Browserbase Contexts API
  slug: open-browserbase-contexts-api
- collection_type: open
  name: Browserbase Contexts Extensions API
  slug: open-browserbase-extensions-api
- collection_type: open
  name: Browserbase Contexts Projects API
  slug: open-browserbase-projects-api
- collection_type: open
  name: Browserbase Contexts Sessions API
  slug: open-browserbase-sessions-api
- collection_type: open
  name: Browserbase API
  slug: open-browserbase
common:
- group: start
  title: ''
  type: Login
  url: https://www.browserbase.com/sign-in
- group: design
  href: https://artifacts.apis.io/browserbase/rules/browserbase-rules.yml
  title: ''
  type: Spectral
  url: rules/browserbase-rules.yml
- group: design
  href: https://artifacts.apis.io/browserbase/rules/browserbase-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/browserbase-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/browserbase/json-ld/browserbase-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/browserbase-context.jsonld
- group: agent
  href: https://artifacts.apis.io/browserbase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/browserbase/asyncapi/browserbase-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/browserbase-webhooks.yml
- group: design
  href: https://artifacts.apis.io/browserbase/data-model/browserbase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/browserbase-data-model.yml
- group: build
  href: https://artifacts.apis.io/browserbase/cli/browserbase-cli.yml
  title: ''
  type: CLI
  url: cli/browserbase-cli.yml
- group: design
  href: https://artifacts.apis.io/browserbase/conventions/browserbase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/browserbase-conventions.yml
- group: auth
  href: https://artifacts.apis.io/browserbase/security/browserbase-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/browserbase-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/browserbase/errors/browserbase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/browserbase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/browserbase/conformance/browserbase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/browserbase-conformance.yml
- group: other
  href: https://artifacts.apis.io/browserbase/overlays/browserbase-agents-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/browserbase-agents-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/browserbase/llms/browserbase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/browserbase-llms.txt
- group: other
  href: https://artifacts.apis.io/browserbase/a2a/browserbase-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/browserbase-a2a.yml
- group: auth
  href: https://artifacts.apis.io/browserbase/well-known/browserbase-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/browserbase-security.txt
- group: auth
  href: https://artifacts.apis.io/browserbase/well-known/browserbase-browserbase-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/browserbase-browserbase-security.txt
- group: agent
  href: https://artifacts.apis.io/browserbase/well-known/browserbase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/browserbase-well-known.yml
- group: other
  href: https://artifacts.apis.io/browserbase/hosts/browserbase-hosts.yml
  title: ''
  type: Hosts
  url: hosts/browserbase-hosts.yml
- group: build
  href: https://artifacts.apis.io/browserbase/integrations/browserbase-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/browserbase-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/browserbase/vendors/browserbase-vendors.yml
  title: ''
  type: Vendors
  url: vendors/browserbase-vendors.yml
- group: build
  href: https://artifacts.apis.io/browserbase/packages/browserbase-packages.yml
  title: ''
  type: Packages
  url: packages/browserbase-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.browserbase.com/welcome/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.browserbase.com\
- group: other
  href: https://artifacts.apis.io/browserbase/capabilities/browserbase-capability-edges.yml
  title: Browserbase Business Capability Map
  type: CapabilityMap
  url: capabilities/browserbase-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/browserbase/overview
- group: commercial
  href: https://artifacts.apis.io/browserbase/plans/browserbase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/browserbase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/browserbase/rate-limits/browserbase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/browserbase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/browserbase/finops/browserbase-finops.yml
  title: ''
  type: FinOps
  url: finops/browserbase-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/browserbase/mcp-server-browserbase/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/browserbase/mcp-server-browserbase/releases
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/browserbase/mcp-server-browserbase/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/browserbase/agentic-access/browserbase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/browserbase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/browserbase/security/browserbase-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/browserbase-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/browserbase/security/browserbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/browserbase-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/browserbase/authentication/browserbase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/browserbase-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.browserbase.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.browserbase.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.browserbase.com/reference/introduction
- group: company
  title: ''
  type: Blog
  url: https://www.browserbase.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/browserbase
- group: commercial
  title: ''
  type: Pricing
  url: https://www.browserbase.com/pricing
- group: other
  title: ''
  type: Enterprise
  url: https://www.browserbase.com/enterprise
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.browserbase.com/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.browserbase.com
- group: start
  title: ''
  type: Signup
  url: https://www.browserbase.com/sign-up
- group: company
  title: ''
  type: Careers
  url: https://www.browserbase.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.browserbase.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.browserbase.com/privacy-policy
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.browserbase.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/browserbase/terms/browserbase-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/browserbase-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/browserbase/privacy/browserbase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/browserbase-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/browserbase/eligibility/browserbase-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/browserbase-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/browserbase/ai-preferences/browserbase-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/browserbase-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/browserbase/data-license/browserbase-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/browserbase-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/browserbase/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/browserbase/browse-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/browserbase/cookbook
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/browserbase/bb-plugin
created: '2026-05-23'
description: Browserbase is a browser-agent platform that provides managed, headless Chromium browsers and supporting web primitives for AI agents and automation workloads. Customers use a single API key to spin up sessions, fetch and search the web, persist context, route LLM calls, and observe agent behavior across replays and logs. The company maintains the popular open-source Stagehand SDK, a Director UI for agent design, a Browse CLI, and an MCP server. Target customers are AI startups, agent developers, RPA teams, and enterprises running production web automation, with SOC 2 Type II and HIPAA options. Billing is usage-based with a free tier and paid plans on the pricing page.
examples:
- key_count: 2
  name: Browserbase Create Context Example
  slug: browserbase-create-context-example
- key_count: 2
  name: Browserbase Create Session Example
  slug: browserbase-create-session-example
- key_count: 2
  name: Browserbase Get Session Debug Example
  slug: browserbase-get-session-debug-example
- key_count: 2
  name: Browserbase Get Session Example
  slug: browserbase-get-session-example
- key_count: 2
  name: Browserbase List Projects Example
  slug: browserbase-list-projects-example
finops:
- has_sources: true
  method: derived
  name: Browserbase Finops
  primary_unit: subscription
  service_category: ''
  slug: browserbase-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/browserbase.png
json_schemas:
- name: ActRequest
  property_count: 4
  slug: browserbase-act-request
- name: AgentExecuteRequest
  property_count: 5
  slug: browserbase-agent-execute-request
- name: AgentRun
  property_count: 13
  slug: browserbase-agent-run
- name: Agent
  property_count: 6
  slug: browserbase-agent
- name: BrowserbaseProxyConfig
  property_count: 3
  slug: browserbase-browserbase-proxy-config
- name: Certificate
  property_count: 4
  slug: browserbase-certificate
- name: ContextCookie
  property_count: 8
  slug: browserbase-context-cookie
- name: Browserbase Context
  property_count: 8
  slug: browserbase-context
- name: Download
  property_count: 7
  slug: browserbase-download
- name: ExternalProxyConfig
  property_count: 5
  slug: browserbase-external-proxy-config
- name: ExtractRequest
  property_count: 5
  slug: browserbase-extract-request
- name: FunctionBuild
  property_count: 11
  slug: browserbase-function-build
- name: Function
  property_count: 5
  slug: browserbase-function
- name: FunctionVersion
  property_count: 8
  slug: browserbase-function-version
- name: Invocation
  property_count: 14
  slug: browserbase-invocation
- name: Label
  property_count: 5
  slug: browserbase-label
- name: NavigateRequest
  property_count: 4
  slug: browserbase-navigate-request
- name: NavigationPolicy
  property_count: 12
  slug: browserbase-navigation-policy
- name: NoneProxyConfig
  property_count: 2
  slug: browserbase-none-proxy-config
- name: ObserveRequest
  property_count: 4
  slug: browserbase-observe-request
- name: Browserbase Project
  property_count: 7
  slug: browserbase-project
- name: Secret
  property_count: 2
  slug: browserbase-secret
- name: SecretsKeypair
  property_count: 2
  slug: browserbase-secrets-keypair
- name: Browserbase Session
  property_count: 0
  slug: browserbase-session
- name: SessionStartRequest
  property_count: 11
  slug: browserbase-session-start-request
- name: Webhook
  property_count: 6
  slug: browserbase-webhook
json_structures:
- name: Browserbase Context Structure
  property_count: 6
  slug: browserbase-context-structure
- name: Browserbase Project Structure
  property_count: 7
  slug: browserbase-project-structure
- name: Browserbase Session Structure
  property_count: 12
  slug: browserbase-session-structure
jsonld:
- class_count: 0
  name: Browserbase Context
  property_count: 5
  slug: browserbase-context
layout: provider
modified: '2026-05-25'
name: Browserbase
nav: Providers
network: true
overview: 'Browserbase publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Extensions API, Projects API, Sessions API, and 11 more. Tagged areas include Browser Automation, Browser Infrastructure, AI Agents, Web Scraping, and Stagehand.


  The Browserbase catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Browserbase''s developer surface includes CLI, getting-started guide, authentication, documentation, API reference, engineering blog, pricing, and 52 more developer resources.'
plans:
- name: Browserbase Plans Pricing
  plan_count: 4
  slug: browserbase-plans-pricing
- name: Browserbase Price Estimates
  plan_count: 0
  slug: browserbase-price-estimates
random_paper: 23
rate_limits:
- limit_count: 2
  name: Browserbase Rate Limits
  slug: browserbase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Browserbase — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: browserbase-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Browserbase API Rules
  rule_count: 10
  severity_counts:
    error: 2
    hint: 0
    info: 3
    warn: 5
  slug: browserbase-rules
score:
  band: strong
  composite: 65.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: base
      contribution: -4.27
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.06
  coverage:
    artifact_dirs: 48
    catalog_earned: 80.0
    catalog_earned_first_party: 12.0
    catalog_gap: 35.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 72.8
    developer_ergonomics: 70.3
    discoverability: 78.6
    operational_transparency: 54.8
  open_source:
    applies: true
    score: 25.0
  previous_composite: 65.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 92.9
      total: 14
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/browserbase/browserbase-2026-06-20T173725.png
security:
- kind: authentication
  name: Browserbase Authentication
  slug: browserbase-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Browserbase Domain Security
  slug: browserbase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Browserbase Vulnerability Disclosure
  slug: browserbase-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: browserbase-invoke-function
  slug: browserbase-invoke-function
  url: https://artifacts.apis.io/browserbase/skills/browserbase-invoke-function.md
- name: browserbase-run-agent
  slug: browserbase-run-agent
  url: https://artifacts.apis.io/browserbase/skills/browserbase-run-agent.md
- name: browserbase-sessions-create-and-retrieve
  slug: browserbase-sessions-create-and-retrieve
  url: https://artifacts.apis.io/browserbase/skills/browserbase-sessions-create-and-retrieve.md
- name: browserbase-upload-get-delete-extension
  slug: browserbase-upload-get-delete-extension
  url: https://artifacts.apis.io/browserbase/skills/browserbase-upload-get-delete-extension.md
- name: browserbase-webhook-management
  slug: browserbase-webhook-management
  url: https://artifacts.apis.io/browserbase/skills/browserbase-webhook-management.md
slug: browserbase
tags:
- Browser Automation
- Browser Infrastructure
- AI Agents
- Web Scraping
- Stagehand
- Playwright
- Puppeteer
- Web Search
- Web Fetch
- Model Gateway
- MCP
- Session Recording
- Agent Identity
website: https://www.browserbase.com
---
