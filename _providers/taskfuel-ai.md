---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: TaskFuel Agentic Access
  operation_count: 12
  slug: taskfuel-ai-agentic-access
  summary_line: 12 operations · 4 acting
api_count: 1
apis:
- baseURL: https://app.taskfuel.ai
  baseurl_source: declared
  description: Read the authenticated account and balance.
  name: TaskFuel Account API
  slug: taskfuel-ai-account-api
- baseURL: https://app.taskfuel.ai
  baseurl_source: declared
  description: Quote or execute calls to allowed paid services.
  name: TaskFuel Calls API
  slug: taskfuel-ai-calls-api
- baseURL: https://app.taskfuel.ai
  baseurl_source: declared
  description: Pair the CLI with a user's account. The user must approve the code in a browser.
  name: TaskFuel Connection API
  slug: taskfuel-ai-connection-api
- baseURL: https://app.taskfuel.ai
  baseurl_source: declared
  description: Find allowed services and inspect their operations.
  name: TaskFuel Discovery API
  slug: taskfuel-ai-discovery-api
- baseURL: https://app.taskfuel.ai
  baseurl_source: declared
  description: Rate catalog endpoints, and send feedback about taskfuel itself.
  name: TaskFuel Feedback API
  slug: taskfuel-ai-feedback-api
- baseURL: https://app.taskfuel.ai
  baseurl_source: declared
  description: Public treasury address and funding health endpoints.
  name: TaskFuel Operations API
  slug: taskfuel-ai-operations-api
- baseURL: https://app.taskfuel.ai
  baseurl_source: declared
  description: Install the recommended taskfuel CLI.
  name: TaskFuel Setup API
  slug: taskfuel-ai-setup-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/taskfuel-ai/capabilities/taskfuel-ai-capability-edges.yml
  title: TaskFuel Business Capability Map
  type: CapabilityMap
  url: capabilities/taskfuel-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/taskfuel-ai/agentic-access/taskfuel-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/taskfuel-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/taskfuel-ai/rules/taskfuel-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/taskfuel-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/taskfuel-ai/json-ld/taskfuel-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/taskfuel-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/taskfuel-ai/vocabulary/taskfuel-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taskfuel-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/taskfuel-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/taskfuel-ai/data-model/taskfuel-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taskfuel-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/taskfuel-ai/cli/taskfuel-ai-cli.yml
  title: ''
  type: CLI
  url: cli/taskfuel-ai-cli.yml
- group: auth
  href: https://artifacts.apis.io/taskfuel-ai/authentication/taskfuel-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taskfuel-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/taskfuel-ai/errors/taskfuel-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/taskfuel-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/taskfuel-ai/conformance/taskfuel-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taskfuel-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/taskfuel-ai/llms/taskfuel-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taskfuel-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/taskfuel-ai/well-known/taskfuel-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taskfuel-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/taskfuel-ai/hosts/taskfuel-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taskfuel-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/taskfuel-ai/vendors/taskfuel-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taskfuel-ai-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bumi
- group: auth
  href: https://artifacts.apis.io/taskfuel-ai/security/taskfuel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taskfuel-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taskfuel.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://taskfuel.ai/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://taskfuel.ai/pricing/
- group: company
  title: ''
  type: Blog
  url: https://taskfuel.ai/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taskfuel.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taskfuel.ai/privacy/
created: '2026-11-25'
description: TaskFuel provides paid tool access for AI agents, enabling them to perform tasks such as image generation, email lookup, and content creation without separate subscriptions. Built on years of internet payment infrastructure, the platform offers a unified balance, catalog of tools, and easy integration via CLI, MCP, or manual setup, targeting developers and AI applications.
image: https://taskfuel.ai/assets/og.png?v=20261009
json_schemas:
- name: CallRequest
  property_count: 7
  slug: taskfuel-ai-call-request
- name: CallResult
  property_count: 11
  slug: taskfuel-ai-call-result
- name: ConnectStart
  property_count: 4
  slug: taskfuel-ai-connect-start
- name: InFlightCall
  property_count: 6
  slug: taskfuel-ai-in-flight-call
- name: Quote
  property_count: 8
  slug: taskfuel-ai-quote
- name: Treasury
  property_count: 3
  slug: taskfuel-ai-treasury
jsonld:
- class_count: 25
  name: Taskfuel Ai Context
  property_count: 70
  slug: taskfuel-ai-context
layout: provider
modified: '2026-11-25'
name: TaskFuel
nav: Providers
network: true
overview: 'TaskFuel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Calls API, Connection API, and 4 more. Tagged areas include Artificial Intelligence, Payments, Tools, Integration, and Platform.


  The TaskFuel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TaskFuel''s developer surface includes CLI, authentication, documentation, pricing, engineering blog, and 18 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: TaskFuel API Rules
  rule_count: 58
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 8
  slug: taskfuel-ai-rules
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 19.5
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.89
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 34.3
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TaskFuel Authentication
  slug: taskfuel-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TaskFuel Domain Security
  slug: taskfuel-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: taskfuel-ai-call-paid-service
  slug: taskfuel-ai-call-paid-service
  url: https://artifacts.apis.io/taskfuel-ai/skills/taskfuel-ai-call-paid-service.md
- name: taskfuel-ai-connection-establish
  slug: taskfuel-ai-connection-establish
  url: https://artifacts.apis.io/taskfuel-ai/skills/taskfuel-ai-connection-establish.md
slug: taskfuel-ai
tags:
- Artificial Intelligence
- Payments
- Tools
- Integration
- Platform
- Company
website: https://taskfuel.ai/
---
