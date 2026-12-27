---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://speero.net/blog/feed
- group: company
  title: ''
  type: Website
  url: https://speero.net
- group: company
  title: ''
  type: About
  url: https://speero.net/about-us/
- group: company
  title: ''
  type: Blog
  url: https://speero.net/blog/
- group: start
  title: ''
  type: Login
  url: https://speero.net/customer-login/
- group: operate
  title: ''
  type: Support
  url: https://wa.me/966920031983
- group: commercial
  title: ''
  type: TermsOfService
  url: https://speero.net/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://speero.net/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/speero/llms/speero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/speero-llms.txt
- group: agent
  href: https://artifacts.apis.io/speero/well-known/speero-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/speero-well-known.yml
- group: other
  href: https://artifacts.apis.io/speero/well-known/speero-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/speero-api-catalog.json
- group: auth
  href: https://artifacts.apis.io/speero/well-known/speero-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/speero-security.txt
- group: auth
  href: https://artifacts.apis.io/speero/security/speero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/speero-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/speero/security/speero-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/speero-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/speero/security/speero-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/speero-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/speero/terms/speero-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/speero-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/speero/privacy/speero-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/speero-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/speero/eligibility/speero-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/speero-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://speero.net/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Speero (سبيرو) is Saudi Arabia's online marketplace for authentic automotive spare parts, accessories, and professional vehicle services. The platform helps car owners find OEM and aftermarket parts for their specific make and model across all major categories (engine, brakes, suspension, lighting, AC, exhaust, and more) and book maintenance, detailing, paint and dent repair, tinting, and tire care at trusted workshops across the Kingdom. It supports browse-by-vehicle, installment payment options, and WhatsApp-based customer support. Speero is a 500 Global portfolio company. It is a consumer marketplace and publishes no public developer API, but it does expose a machine-discovery surface (llms.txt, RFC 9116 security.txt, and an RFC 9727 api-catalog linkset).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/speero.png
layout: provider
modified: '2026-10-06'
name: Speero
nav: Providers
network: true
overview: 'Speero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Marketplace, E-Commerce, and Spare Parts.


  Speero''s developer surface includes engineering blog, support, and 17 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    base: 17.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.45
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 18.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/speero/speero-2026-09-02T160409.png
security:
- kind: domain-security
  name: Speero Domain Security
  slug: speero-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Speero Vulnerability Disclosure
  slug: speero-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: speero
tags:
- Company
- Automotive
- Marketplace
- E-Commerce
- Spare Parts
- Vehicle Services
- Auto Parts
- Saudi Arabia
website: https://speero.net
---
