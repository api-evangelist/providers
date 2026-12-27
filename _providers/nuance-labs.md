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
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Nuance Labs Agentic Access
  operation_count: 9
  slug: nuance-labs-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.nuancelabs.ai
  baseurl_source: declared
  description: Called by your page or app with a session token (`st_…`).
  name: Nuance Labs Browser API
  slug: nuance-labs-browser-api
- baseURL: https://api.nuancelabs.ai
  baseurl_source: declared
  description: Called from your server with an API key (`nk_…`).
  name: Nuance Labs Server API
  slug: nuance-labs-server-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/nuance-labs/capabilities/nuance-labs-capability-edges.yml
  title: Nuance Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/nuance-labs-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nuance-labs/agentic-access/nuance-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nuance-labs-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nuance-labs/rate-limits/nuance-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nuance-labs-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/nuance-labs/rules/nuance-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/nuance-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/nuance-labs/json-ld/nuance-labs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nuance-labs-context.jsonld
- group: design
  href: https://artifacts.apis.io/nuance-labs/vocabulary/nuance-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nuance-labs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nuance-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nuance-labs/data-model/nuance-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nuance-labs-data-model.yml
- group: design
  href: https://artifacts.apis.io/nuance-labs/conventions/nuance-labs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nuance-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/nuance-labs/conventions/nuance-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nuance-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/nuance-labs/lifecycle/nuance-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nuance-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nuance-labs/errors/nuance-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nuance-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nuance-labs/conformance/nuance-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nuance-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nuance-labs/llms/nuance-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nuance-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/nuance-labs/vendors/nuance-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nuance-labs-vendors.yml
- group: build
  href: https://artifacts.apis.io/nuance-labs/packages/nuance-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/nuance-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/nuance-labs/packages/nuance-labs-packages.yml
  title: ''
  type: Packages
  url: packages/nuance-labs-packages.yml
- group: auth
  href: https://artifacts.apis.io/nuance-labs/authentication/nuance-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nuance-labs-authentication.yml
- group: other
  href: https://artifacts.apis.io/nuance-labs/hosts/nuance-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nuance-labs-hosts.yml
- group: auth
  href: https://artifacts.apis.io/nuance-labs/security/nuance-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuance-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nuancelabs.ai/
- group: company
  title: ''
  type: About
  url: https://www.nuancelabs.ai/about
- group: company
  title: ''
  type: Press
  url: https://www.nuancelabs.ai/press
- group: operate
  title: ''
  type: Contact
  url: https://www.nuancelabs.ai/contact
- group: company
  title: ''
  type: Careers
  url: https://www.nuancelabs.ai/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nuance-labs-ai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/nuance_ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nuancelabs.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nuancelabs.ai/reference/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nuancelabs.ai/setup
- group: start
  title: ''
  type: Login
  url: https://app.nuancelabs.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.nuancelabs.ai/developer-terms
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.nuancelabs.ai/llms.txt
created: '2026-07-17'
description: 'Nuance Labs is an AI research company based in Seattle, Washington, building a human foundation model with emotional intelligence: a real-time, full-duplex audiovisual AI persona that sees, hears, reasons, speaks and expresses simultaneously. Its developer product, Nuance Live, is an API for building your own real-time experience around a Nuance AI persona: a server mints session tokens with an API key (nk_) and a page or app creates and follows a conversation, exchanging JSON events with the session, via REST at api.nuancelabs.ai and the @nuancelabs/js-sdk npm package. Backed by Accel and Lightspeed Venture Partners.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nuance-labs.png
json_schemas:
- name: ConversationState
  property_count: 4
  slug: nuance-labs-conversation-state
- name: CreateConversationRequest
  property_count: 3
  slug: nuance-labs-create-conversation-request
- name: CreateSessionTokenRequest
  property_count: 5
  slug: nuance-labs-create-session-token-request
- name: SessionEvents
  property_count: 1
  slug: nuance-labs-session-events
- name: SessionTokenResponse
  property_count: 3
  slug: nuance-labs-session-token-response
- name: Usage
  property_count: 5
  slug: nuance-labs-usage
jsonld:
- class_count: 23
  name: Nuance Labs Context
  property_count: 50
  slug: nuance-labs-context
layout: provider
modified: '2026-11-12'
name: Nuance Labs
nav: Providers
network: true
overview: 'Nuance Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Browser API and Server API. Tagged areas include Company, Artificial Intelligence, Foundation Models, Emotional Intelligence, and Conversational AI.


  The Nuance Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nuance Labs'' developer surface includes authentication, documentation, API reference, getting-started guide, and 29 more developer resources.'
plans:
- name: Nuance Labs Plans Pricing
  plan_count: 0
  slug: nuance-labs-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 3
  name: Nuance Labs Rate Limits
  slug: nuance-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Nuance Labs API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 2
  slug: nuance-labs-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.58
      facet: regulatory
      mean: 17.9
      score: 14.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.95
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 75.6
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 44.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nuance-labs/nuance-labs-2026-08-07T185715.png
security:
- kind: authentication
  name: Nuance Labs Authentication
  slug: nuance-labs-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nuance Labs Domain Security
  slug: nuance-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: manage-capacity
  slug: nuance-labs-manage-capacity
  url: https://artifacts.apis.io/nuance-labs/skills/nuance-labs-manage-capacity.md
- name: run-a-conversation
  slug: nuance-labs-run-a-conversation
  url: https://artifacts.apis.io/nuance-labs/skills/nuance-labs-run-a-conversation.md
slug: nuance-labs
tags:
- Company
- Artificial Intelligence
- Foundation Models
- Emotional Intelligence
- Conversational AI
- Multi-Modal
- Real-Time
- Seattle
website: https://www.nuancelabs.ai/
---
