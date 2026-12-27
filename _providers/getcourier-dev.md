---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Nuvidian AI, LLC Agentic Access
  operation_count: 20
  slug: getcourier-dev-agentic-access
  summary_line: 20 operations · 10 acting
api_count: 1
apis:
- baseURL: https://getcourier.dev
  baseurl_source: declared
  description: Credit accounts for paid usage.
  name: Nuvidian AI, LLC Accounts API
  slug: getcourier-dev-accounts-api
- baseURL: https://getcourier.dev
  baseurl_source: declared
  description: Crypto deposits that fund credits.
  name: Nuvidian AI, LLC Deposits API
  slug: getcourier-dev-deposits-api
- baseURL: https://getcourier.dev
  baseurl_source: declared
  description: Create, read and delete inboxes.
  name: Nuvidian AI, LLC Inboxes API
  slug: getcourier-dev-inboxes-api
- baseURL: https://getcourier.dev
  baseurl_source: declared
  description: Pricing and service status.
  name: Nuvidian AI, LLC Meta API
  slug: getcourier-dev-meta-api
- baseURL: https://getcourier.dev
  baseurl_source: declared
  description: The Sandbox API from Nuvidian AI, LLC — 5 operation(s) for sandbox.
  name: Nuvidian AI, LLC Sandbox API
  slug: getcourier-dev-sandbox-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/getcourier-dev/capabilities/getcourier-dev-capability-edges.yml
  title: Nuvidian AI, LLC Business Capability Map
  type: CapabilityMap
  url: capabilities/getcourier-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/getcourier-dev/agentic-access/getcourier-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getcourier-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/getcourier-dev/plans/getcourier-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getcourier-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getcourier-dev/rules/getcourier-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/getcourier-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/getcourier-dev/json-ld/getcourier-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getcourier-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/getcourier-dev/vocabulary/getcourier-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getcourier-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getcourier-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getcourier-dev/data-model/getcourier-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getcourier-dev-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://getcourier.dev/security-policy
- group: auth
  href: https://artifacts.apis.io/getcourier-dev/authentication/getcourier-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getcourier-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/getcourier-dev/errors/getcourier-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getcourier-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getcourier-dev/conformance/getcourier-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getcourier-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getcourier-dev/llms/getcourier-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getcourier-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/getcourier-dev/a2a/getcourier-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getcourier-dev-a2a.yml
- group: auth
  href: https://artifacts.apis.io/getcourier-dev/well-known/getcourier-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getcourier-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/getcourier-dev/well-known/getcourier-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getcourier-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/getcourier-dev/hosts/getcourier-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getcourier-dev-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://getcourier.dev/guides/mcp/
- group: auth
  href: https://artifacts.apis.io/getcourier-dev/security/getcourier-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getcourier-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getcourier-dev/security/getcourier-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getcourier-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getcourier.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://getcourier.dev/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://getcourier.dev/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://getcourier.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getcourier.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getcourier.dev/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://getcourier.dev/status
created: '2026-11-09'
description: Nuvidian AI, LLC provides email inboxes designed specifically for AI agents, eliminating the need for human signup or verification steps. Their service offers instant, programmatic email address creation via a simple API call, enabling agents to receive verification codes, OTPs, and magic links directly. With both free and paid tiers, the platform supports sandbox testing and production use, integrating with popular AI development tools like Claude, Cursor, Grook, LangChain, CrewAI, and more. The solution emphasizes privacy, low friction, and machine-to-machine communication, targeting developers building autonomous agents.
image: https://getcourier.dev/og-card.png
json_schemas:
- name: AgentMessage
  property_count: 11
  slug: getcourier-dev-agent-message
- name: CreateInboxRequest
  property_count: 5
  slug: getcourier-dev-create-inbox-request
- name: Deposit
  property_count: 13
  slug: getcourier-dev-deposit
- name: InboxCreated
  property_count: 13
  slug: getcourier-dev-inbox-created
- name: Pricing
  property_count: 6
  slug: getcourier-dev-pricing
- name: WaitResult
  property_count: 4
  slug: getcourier-dev-wait-result
jsonld:
- class_count: 15
  name: Getcourier Dev Context
  property_count: 69
  slug: getcourier-dev-context
layout: provider
modified: '2026-11-09'
name: Nuvidian AI, LLC
nav: Providers
network: true
overview: 'Nuvidian AI, LLC publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Accounts API, Deposits API, Inboxes API, and 2 more. Tagged areas include Email, Artificial Intelligence, Agents, Automation, and Services.


  The Nuvidian AI, LLC catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nuvidian AI, LLC''s developer surface includes authentication, getting-started guide, documentation, API reference, pricing, and 22 more developer resources.'
plans:
- name: Nuvidian AI, LLC Plans Pricing
  plan_count: 3
  slug: getcourier-dev-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Nuvidian AI, LLC API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 2
  slug: getcourier-dev-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.0
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 68.0
    developer_ergonomics: 45.8
    discoverability: 83.9
    operational_transparency: 23.8
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getcourier-dev/getcourier-dev-2026-12-08T212025.png
security:
- kind: authentication
  name: Nuvidian AI, LLC Authentication
  slug: getcourier-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nuvidian AI, LLC Domain Security
  slug: getcourier-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nuvidian AI, LLC Vulnerability Disclosure
  slug: getcourier-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: send-message
  slug: getcourier-dev-send-message
  url: https://artifacts.apis.io/getcourier-dev/skills/getcourier-dev-send-message.md
slug: getcourier-dev
tags:
- Email
- Artificial Intelligence
- Agents
- Automation
- Services
website: https://getcourier.dev/
---
