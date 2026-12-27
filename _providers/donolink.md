---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 2
  name: DonoLink Agentic Access
  operation_count: 10
  slug: donolink-agentic-access
  summary_line: 10 operations · 5 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://donolink.nl/api/v1
  baseurl_source: declared
  description: The Activity API from DonoLink — 1 operation(s) for activity.
  name: DonoLink Activity API
  slug: donolink-activity-api
- baseURL: https://donolink.nl/api/v1
  baseurl_source: declared
  description: The Alerts API from DonoLink — 3 operation(s) for alerts.
  name: DonoLink Alerts API
  slug: donolink-alerts-api
- baseURL: https://donolink.nl/api/v1
  baseurl_source: declared
  description: The Bot API from DonoLink — 2 operation(s) for bot.
  name: DonoLink Bot API
  slug: donolink-bot-api
- baseURL: https://donolink.nl/api/v1
  baseurl_source: declared
  description: The Me API from DonoLink — 1 operation(s) for me.
  name: DonoLink Me API
  slug: donolink-me-api
- baseURL: https://donolink.nl/api/v1
  baseurl_source: declared
  description: The Stats API from DonoLink — 1 operation(s) for stats.
  name: DonoLink Stats API
  slug: donolink-stats-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/donolink/capabilities/donolink-capability-edges.yml
  title: DonoLink Business Capability Map
  type: CapabilityMap
  url: capabilities/donolink-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/donolink/agentic-access/donolink-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/donolink-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/donolink/plans/donolink-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/donolink-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/donolink/rules/donolink-rules.yml
  title: ''
  type: Spectral
  url: rules/donolink-rules.yml
- group: design
  href: https://artifacts.apis.io/donolink/json-ld/donolink-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/donolink-context.jsonld
- group: design
  href: https://artifacts.apis.io/donolink/vocabulary/donolink-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/donolink-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/donolink/data-model/donolink-data-model.yml
  title: ''
  type: DataModel
  url: data-model/donolink-data-model.yml
- group: auth
  href: https://artifacts.apis.io/donolink/security/donolink-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/donolink-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/donolink/errors/donolink-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/donolink-problem-types.yml
- group: design
  href: https://artifacts.apis.io/donolink/conformance/donolink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/donolink-conformance.yml
- group: agent
  href: https://artifacts.apis.io/donolink/llms/donolink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/donolink-llms.txt
- group: other
  href: https://artifacts.apis.io/donolink/a2a/donolink-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/donolink-a2a.yml
- group: auth
  href: https://artifacts.apis.io/donolink/well-known/donolink-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/donolink-security.txt
- group: auth
  href: https://artifacts.apis.io/donolink/well-known/donolink-partners-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/donolink-partners-security.txt
- group: auth
  href: https://artifacts.apis.io/donolink/well-known/donolink-donolink-us-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/donolink-donolink-us-security.txt
- group: auth
  href: https://artifacts.apis.io/donolink/well-known/donolink-donolink-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/donolink-donolink-security.txt
- group: auth
  href: https://artifacts.apis.io/donolink/well-known/donolink-donolink-nl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/donolink-donolink-nl-security.txt
- group: auth
  href: https://artifacts.apis.io/donolink/well-known/donolink-donolink-fr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/donolink-donolink-fr-security.txt
- group: auth
  href: https://artifacts.apis.io/donolink/well-known/donolink-donolink-es-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/donolink-donolink-es-security.txt
- group: auth
  href: https://artifacts.apis.io/donolink/well-known/donolink-donolink-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/donolink-donolink-co-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/donolink/well-known/donolink-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/donolink-well-known.yml
- group: other
  href: https://artifacts.apis.io/donolink/hosts/donolink-hosts.yml
  title: ''
  type: Hosts
  url: hosts/donolink-hosts.yml
- group: other
  href: https://artifacts.apis.io/donolink/vendors/donolink-vendors.yml
  title: ''
  type: Vendors
  url: vendors/donolink-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://donolink.eu/terms
- group: operate
  title: ''
  type: Support
  url: https://donolink.eu/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://donolink.eu/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://donolink.eu/pricing
- group: start
  title: ''
  type: Login
  url: https://donolink.eu/login
- group: company
  title: ''
  type: Blog
  url: https://donolink.eu/blog/twitch-clips-to-tiktok
- group: auth
  href: https://artifacts.apis.io/donolink/authentication/donolink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/donolink-authentication.yml
- group: auth
  href: https://artifacts.apis.io/donolink/security/donolink-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/donolink-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/donolink/security/donolink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/donolink-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://donolink.eu
- group: docs
  title: ''
  type: Documentation
  url: https://donolink.nl/en/developers
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://donolink.eu/.well-known/agent-skills/index.json
created: '2026-11-25'
description: DonoLink provides a donation platform for streamers in Europe, offering a unified donation link, OBS alerts, Twitch panel maker, and other tools. Streamers can receive donations, alerts, and overlays directly on their streams, with features like activity feeds, historical stream events, and integration via a REST API. The service includes free OBS alerts, a Twitch panel maker, and supports multiple languages across Europe.
image: https://donolink.eu/api/og/markt?country=eu&lang=en
json_schemas:
- name: Activity
  property_count: 11
  slug: donolink-activity
- name: AlertsWachtrijRequest
  property_count: 2
  slug: donolink-alerts-wachtrij-request
- name: BotMusicState
  property_count: 12
  slug: donolink-bot-music-state
- name: BotMusicUpdate
  property_count: 3
  slug: donolink-bot-music-update
- name: BotUpdate
  property_count: 2
  slug: donolink-bot-update
- name: StatsTotaalResponse
  property_count: 4
  slug: donolink-stats-totaal-response
jsonld:
- class_count: 19
  name: Donolink Context
  property_count: 76
  slug: donolink-context
layout: provider
modified: '2026-11-25'
name: DonoLink
nav: Providers
network: true
overview: 'DonoLink publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Activity API, Alerts API, Bot API, and 2 more. Tagged areas include Company, Streaming, Donations, and Europe.


  The DonoLink catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DonoLink''s developer surface includes support, pricing, engineering blog, authentication, documentation, and 30 more developer resources.'
plans:
- name: DonoLink Plans Pricing
  plan_count: 1
  slug: donolink-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: DonoLink API Rules
  rule_count: 53
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 5
  slug: donolink-rules
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.55
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 70.8
    developer_ergonomics: 34.2
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DonoLink Authentication
  slug: donolink-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: DonoLink Domain Security
  slug: donolink-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: DonoLink Vulnerability Disclosure
  slug: donolink-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: donolink
tags:
- Company
- Streaming
- Donations
- Europe
website: https://donolink.eu
---
