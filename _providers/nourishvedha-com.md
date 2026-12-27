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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/nourishvedha-com/llms/nourishvedha-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nourishvedha-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nourishvedha-com/well-known/nourishvedha-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nourishvedha-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nourishvedha-com/hosts/nourishvedha-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nourishvedha-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nourishvedha-com/vendors/nourishvedha-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nourishvedha-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nourishvedha-com/security/nourishvedha-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nourishvedha-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nourishvedha.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nourishvedha.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nourishvedha.com/privacy
coverage:
  checked: '2026-11-19'
  detail: No public API documentation or machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.nourishvedha.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-19'
description: NourishVedha provides a hybrid digital clinic offering AI‑driven nutrition assessment, personalized care plans, and oversight by certified clinical dietitians. Based in Bangalore, India, the platform combines evidence‑based dietetics with a secure AI sandbox for macro/micro nutrient analysis, targeting high‑performance modern lifestyles. Users can explore programs, receive supervised guidance, and benefit from strict data privacy and medical‑grade security.
image: https://storage.googleapis.com/gpt-engineer-file-uploads/7fdMnPA58Oh0GsPVqn4CBSucz802/social-images/social-1781548838351-NV_Logo_Dark_BG.webp
layout: provider
modified: '2026-11-19'
name: NourishVedha
nav: Providers
network: true
overview: NourishVedha is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Nutrition, Artificial Intelligence, Health Tech, Clinical, and Bangalore.
random_paper: 20
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.22
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NourishVedha Domain Security
  slug: nourishvedha-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nourishvedha-com
tags:
- Nutrition
- Artificial Intelligence
- Health Tech
- Clinical
- Bangalore
website: https://nourishvedha.com/
---
