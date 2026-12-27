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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/hd/security/hd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hd.care/
- group: company
  title: ''
  type: Blog
  url: https://hdmall.co.th/blog/
- group: operate
  title: ''
  type: Support
  url: https://page.line.me/sfm1102x
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hdmall.co.th/policy/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hdmall.co.th/c/privacy-policy-hdmall
- group: agent
  href: https://artifacts.apis.io/hd/llms/hd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hd-llms.txt
created: '2026-07-17'
description: HD is an AI-native healthcare marketplace and patient-navigation platform for emerging Southeast Asia, headquartered in Bangkok, Thailand. Its consumer surface, HDmall, is a health, dental, aesthetics, and surgery marketplace that lets patients compare transparent pricing and book online across 30,000+ services from 3,000+ clinics and hospitals in Thailand (hdmall.co.th) and Indonesia (hdmall.id). AI-powered navigation turns patient symptoms into personalized, safety-checked care recommendations, and HDcare adds human-led, AI-assisted concierge support for complex surgical cases. The platform has navigated over 500,000 patients. HD is a consumer-facing healthtech operator with no public developer API or portal; the strongest machine-readable surface it publishes today is an llms.txt guiding LLMs to its canonical content. HD is a portfolio company of Partech, added to the API Evangelist network for enrichment tracking.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hd.png
layout: provider
modified: '2026-07-19'
name: HD
nav: Providers
network: true
overview: 'HD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Tech, Marketplace, and Patient Navigation.


  HD''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.41
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 7.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hd/hd-2026-07-25T220815.png
security:
- kind: domain-security
  name: HD Domain Security
  slug: hd-domain-security
  summary_line: TLSv1.3
slug: hd
tags:
- Company
- Healthcare
- Health Tech
- Marketplace
- Patient Navigation
- Telehealth
- Southeast Asia
- Thailand
- Indonesia
- Surgery
website: https://www.hd.care/
---
