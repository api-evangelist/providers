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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    openapi_examples: partial
    operation_distinctiveness: false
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
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Altur Agentic Access
  operation_count: 21
  slug: altur-agentic-access
  summary_line: 21 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.altur.io/api/v1.0
  baseurl_source: declared
  description: The Call API from Altur, for call.
  name: Altur Call API
  slug: altur-call-api
- baseURL: https://api.altur.io/api/v1.0
  baseurl_source: declared
  description: The Calls API from Altur, for calls.
  name: Altur Calls API
  slug: altur-calls-api
- baseURL: https://api.altur.io/api/v1.0
  baseurl_source: declared
  description: The Campaigns API from Altur, for campaigns.
  name: Altur Campaigns API
  slug: altur-campaigns-api
- baseURL: https://api.altur.io/api/v1.0
  baseurl_source: declared
  description: The Enduser API from Altur, for enduser.
  name: Altur Enduser API
  slug: altur-enduser-api
- baseURL: https://api.altur.io/api/v1.0
  baseurl_source: declared
  description: The Message API from Altur, for message.
  name: Altur Message API
  slug: altur-message-api
- baseURL: https://api.altur.io/api/v1.0
  baseurl_source: declared
  description: The Thread API from Altur, for thread.
  name: Altur Thread API
  slug: altur-thread-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/altur/agentic-access/altur-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/altur-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/altur/rate-limits/altur-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/altur-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/altur/rules/altur-rules.yml
  title: ''
  type: Spectral
  url: rules/altur-rules.yml
- group: design
  href: https://artifacts.apis.io/altur/json-ld/altur-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/altur-context.jsonld
- group: design
  href: https://artifacts.apis.io/altur/vocabulary/altur-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/altur-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/altur/data-model/altur-data-model.yml
  title: ''
  type: DataModel
  url: data-model/altur-data-model.yml
- group: design
  href: https://artifacts.apis.io/altur/conventions/altur-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/altur-conventions.yml
- group: design
  href: https://artifacts.apis.io/altur/conventions/altur-conventions.yml
  title: ''
  type: Conventions
  url: conventions/altur-conventions.yml
- group: operate
  href: https://artifacts.apis.io/altur/lifecycle/altur-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/altur-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/altur/lifecycle/altur-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/altur-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/altur/errors/altur-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/altur-error-codes.yml
- group: design
  href: https://artifacts.apis.io/altur/errors/altur-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/altur-problem-types.yml
- group: design
  href: https://artifacts.apis.io/altur/conformance/altur-conformance.yml
  title: ''
  type: Conformance
  url: conformance/altur-conformance.yml
- group: other
  href: https://artifacts.apis.io/altur/overlays/altur-operations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/altur-operations-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/altur/llms/altur-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/altur-llms.txt
- group: other
  href: https://artifacts.apis.io/altur/a2a/altur-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/altur-a2a.yml
- group: agent
  href: https://artifacts.apis.io/altur/well-known/altur-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/altur-well-known.yml
- group: other
  href: https://artifacts.apis.io/altur/hosts/altur-hosts.yml
  title: ''
  type: Hosts
  url: hosts/altur-hosts.yml
- group: other
  href: https://artifacts.apis.io/altur/vendors/altur-vendors.yml
  title: ''
  type: Vendors
  url: vendors/altur-vendors.yml
- group: build
  href: https://artifacts.apis.io/altur/packages/altur-packages.yml
  title: ''
  type: SDKs
  url: packages/altur-packages.yml
- group: build
  href: https://artifacts.apis.io/altur/packages/altur-packages.yml
  title: ''
  type: Packages
  url: packages/altur-packages.yml
- group: auth
  href: https://artifacts.apis.io/altur/authentication/altur-authentication.yml
  title: ''
  type: Authentication
  url: authentication/altur-authentication.yml
- group: auth
  href: https://artifacts.apis.io/altur/security/altur-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/altur-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.altur.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.altur.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.altur.io/en/api-reference/introduction
- group: company
  title: ''
  type: Blog
  url: https://www.altur.io/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alturio
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.altur.io/en/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.altur.io
- group: operate
  title: ''
  type: StatusPage
  url: https://status.altur.io
- group: operate
  title: ''
  type: Support
  url: https://support.altur.io
- group: auth
  title: ''
  type: Compliance
  url: https://compliance.altur.io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alturio
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.altur.io/llms.txt
created: '2026-12-09'
description: 'Altur builds voice AI agents that run debt collection and sales calls end to end: the agents place outbound phone calls, negotiate payment plans, and follow up by WhatsApp and SMS while staying compliant. Its platform lets businesses automate payment collections at scale through campaigns of AI agents, and the Altur API lets developers authenticate with an organization API key, start calls programmatically, and receive webhook events about call activity such as transfers. Altur is backed by Y Combinator.'
image: https://www.altur.io/og.jpg
json_schemas:
- name: Call
  property_count: 14
  slug: altur-call
- name: CampaignContactBatchResponse
  property_count: 3
  slug: altur-campaign-contact-batch-response
- name: CampaignCreate
  property_count: 13
  slug: altur-campaign-create
- name: CampaignUpdate
  property_count: 10
  slug: altur-campaign-update
- name: Message
  property_count: 8
  slug: altur-message
- name: Thread
  property_count: 9
  slug: altur-thread
jsonld:
- class_count: 38
  name: Altur Context
  property_count: 120
  slug: altur-context
layout: provider
modified: '2026-12-09'
name: Altur
nav: Providers
network: true
overview: 'Altur publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Call API, Calls API, Campaigns API, and 3 more. Tagged areas include Company, Voice AI, AI Agents, Debt Collection, and Payments.


  The Altur catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Altur''s developer surface includes authentication, documentation, API reference, engineering blog, support, and 30 more developer resources.'
plans:
- name: Altur Plans Pricing
  plan_count: 0
  slug: altur-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: Altur Rate Limits
  slug: altur-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Altur API Rules
  rule_count: 50
  severity_counts:
    error: 38
    hint: 0
    info: 4
    warn: 8
  slug: altur-rules
score:
  band: developing
  composite: 49.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.2
      facet: regulatory
      mean: 19.5
      score: 20.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 48.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.39
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 77.9
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Altur Authentication
  slug: altur-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Altur Domain Security
  slug: altur-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: altur
tags:
- Company
- Voice AI
- AI Agents
- Debt Collection
- Payments
- Sales
- Conversational AI
- WhatsApp
website: https://www.altur.io
---
