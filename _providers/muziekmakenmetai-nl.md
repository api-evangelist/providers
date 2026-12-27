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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Muziek maken met AI Agentic Access
  operation_count: 5
  slug: muziekmakenmetai-nl-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://muziekmakenmetai.nl/api/v1
  baseurl_source: declared
  description: The Account API from Muziek maken met AI — 1 operation(s) for account.
  name: Muziek maken met AI Account API
  slug: muziekmakenmetai-nl-account-api
- baseURL: https://muziekmakenmetai.nl/api/v1
  baseurl_source: declared
  description: The Capabilities API from Muziek maken met AI — 1 operation(s) for capabilities.
  name: Muziek maken met AI Capabilities API
  slug: muziekmakenmetai-nl-capabilities-api
- baseURL: https://muziekmakenmetai.nl/api/v1
  baseurl_source: declared
  description: The Music API from Muziek maken met AI — 2 operation(s) for music.
  name: Muziek maken met AI Music API
  slug: muziekmakenmetai-nl-music-api
- baseURL: https://muziekmakenmetai.nl/api/v1
  baseurl_source: declared
  description: The Webhook API from Muziek maken met AI — 1 operation(s) for webhook.
  name: Muziek maken met AI Webhook API
  slug: muziekmakenmetai-nl-webhook-api
artifact_total: 14
asyncapis:
- description: ''
  name: Muziekmakenmetai Nl Webhooks
  slug: muziekmakenmetai-nl-webhooks
common:
- group: other
  href: https://artifacts.apis.io/muziekmakenmetai-nl/capabilities/muziekmakenmetai-nl-capability-edges.yml
  title: Muziek maken met AI Business Capability Map
  type: CapabilityMap
  url: capabilities/muziekmakenmetai-nl-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/muziekmakenmetai-nl/agentic-access/muziekmakenmetai-nl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/muziekmakenmetai-nl-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/muziekmakenmetai-nl/rules/muziekmakenmetai-nl-rules.yml
  title: ''
  type: Spectral
  url: rules/muziekmakenmetai-nl-rules.yml
- group: design
  href: https://artifacts.apis.io/muziekmakenmetai-nl/json-ld/muziekmakenmetai-nl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/muziekmakenmetai-nl-context.jsonld
- group: design
  href: https://artifacts.apis.io/muziekmakenmetai-nl/vocabulary/muziekmakenmetai-nl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/muziekmakenmetai-nl-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/muziekmakenmetai-nl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/muziekmakenmetai-nl/asyncapi/muziekmakenmetai-nl-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/muziekmakenmetai-nl-webhooks.yml
- group: design
  href: https://artifacts.apis.io/muziekmakenmetai-nl/data-model/muziekmakenmetai-nl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/muziekmakenmetai-nl-data-model.yml
- group: design
  href: https://artifacts.apis.io/muziekmakenmetai-nl/conventions/muziekmakenmetai-nl-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/muziekmakenmetai-nl-conventions.yml
- group: design
  href: https://artifacts.apis.io/muziekmakenmetai-nl/conventions/muziekmakenmetai-nl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/muziekmakenmetai-nl-conventions.yml
- group: design
  href: https://artifacts.apis.io/muziekmakenmetai-nl/errors/muziekmakenmetai-nl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/muziekmakenmetai-nl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/muziekmakenmetai-nl/conformance/muziekmakenmetai-nl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/muziekmakenmetai-nl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/muziekmakenmetai-nl/llms/muziekmakenmetai-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/muziekmakenmetai-nl-llms.txt
- group: agent
  href: https://artifacts.apis.io/muziekmakenmetai-nl/well-known/muziekmakenmetai-nl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/muziekmakenmetai-nl-well-known.yml
- group: other
  href: https://artifacts.apis.io/muziekmakenmetai-nl/hosts/muziekmakenmetai-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/muziekmakenmetai-nl-hosts.yml
- group: other
  href: https://artifacts.apis.io/muziekmakenmetai-nl/vendors/muziekmakenmetai-nl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/muziekmakenmetai-nl-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://muziekmakenmetai.nl/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://muziekmakenmetai.nl/privacy/
- group: start
  title: ''
  type: Login
  url: https://muziekmakenmetai.nl/accounts/login/
- group: company
  title: ''
  type: Blog
  url: https://muziekmakenmetai.nl/blog/
- group: auth
  href: https://artifacts.apis.io/muziekmakenmetai-nl/authentication/muziekmakenmetai-nl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/muziekmakenmetai-nl-authentication.yml
- group: auth
  href: https://artifacts.apis.io/muziekmakenmetai-nl/security/muziekmakenmetai-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/muziekmakenmetai-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://muziekmakenmetai.nl/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://muziekmakenmetai.nl/developers/portal/
- group: docs
  title: ''
  type: Documentation
  url: https://muziekmakenmetai.nl/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://muziekmakenmetai.nl/api/v1/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://muziekmakenmetai.nl/credits/prijzen/
created: '2026-11-18'
description: MuziekMakenMetAI.nl biedt een AI‑gedreven platform waarmee gebruikers in enkele minuten een persoonlijk lied kunnen laten genereren voor diverse gelegenheden zoals verjaardagen, bruiloften, bedrijfs‑evenementen of als cadeau. Met een eenvoudige web‑interface en een ontwikkelaars‑portal kunnen klanten via een API prompts indienen, de voortgang volgen en de geproduceerde audio‑bestanden ophalen. Het platform ondersteunt meerdere talen, biedt een gratis startoptie en verschillende prijs‑ en credit‑modellen voor intensief gebruik.
image: https://muziekmakenmetai.nl/static/img/hero-warm-gift-music.69164b0c8a20.jpg
json_schemas:
- name: Account
  property_count: 7
  slug: muziekmakenmetai-nl-account
- name: GenerationInput
  property_count: 16
  slug: muziekmakenmetai-nl-generation-input
- name: Generation
  property_count: 7
  slug: muziekmakenmetai-nl-generation
- name: WebhookEndpoint
  property_count: 3
  slug: muziekmakenmetai-nl-webhook-endpoint
jsonld:
- class_count: 6
  name: Muziekmakenmetai Nl Context
  property_count: 33
  slug: muziekmakenmetai-nl-context
layout: provider
modified: '2026-11-18'
name: Muziek maken met AI
nav: Providers
network: true
overview: 'Muziek maken met AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Capabilities API, Music API, and 1 more. Tagged areas include Artificial Intelligence, Music, Generation, and Netherlands.


  The Muziek maken met AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Muziek maken met AI''s developer surface includes support, engineering blog, authentication, documentation, API reference, pricing, and 21 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Muziek maken met AI API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: muziekmakenmetai-nl-rules
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 15.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.76
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 66.8
    developer_ergonomics: 50.5
    discoverability: 64.3
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Muziek maken met AI Authentication
  slug: muziekmakenmetai-nl-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Muziek maken met AI Domain Security
  slug: muziekmakenmetai-nl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: muziekmakenmetai-nl
tags:
- Artificial Intelligence
- Music
- Generation
- Netherlands
website: https://muziekmakenmetai.nl/
---
