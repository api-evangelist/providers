---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/adskub-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/adskub-com/llms/adskub-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adskub-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/adskub-com/well-known/adskub-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adskub-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/adskub-com/hosts/adskub-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adskub-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/adskub-com/vendors/adskub-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adskub-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adskub.com/en/phuket/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adskub.com/en/phuket/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://adskub.com/en/phuket/login
- group: docs
  title: ''
  type: Documentation
  url: https://adskub.com/en/phuket/blog/tag/guides
- group: company
  title: ''
  type: Blog
  url: https://adskub.com/en/phuket/blog
- group: auth
  href: https://artifacts.apis.io/adskub-com/security/adskub-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adskub-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adskub.com/
- group: commercial
  href: https://artifacts.apis.io/adskub-com/terms/adskub-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adskub-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adskub-com/privacy/adskub-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adskub-com-privacy-policy.yml
coverage:
  checked: '2026-11-01'
  detail: Adskub provides vehicle rental listings and does not expose a public API.
  evidence:
  - status: 200
    url: https://adskub.com/
  reason: not-a-software-company
  state: none
created: '2026-10-31'
description: AdsKub is an online classifieds platform focused on the Phuket region of Thailand, enabling users to buy, sell, and rent a wide range of items including vehicles such as cars, motorcycles, and scooters, as well as real‑estate like apartments, condos, and villas. The service provides a localized marketplace that connects buyers and sellers through a web interface, supporting multiple languages and offering image‑rich listings to facilitate transactions.
image: https://adskub.com/logo.webp
layout: provider
modified: '2026-10-31'
name: AdsKub
nav: Providers
network: true
overview: 'AdsKub is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Classifieds, Marketplace, Real Estate, Vehicles, and Thailand.


  AdsKub''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
plans:
- name: AdsKub Plans Pricing
  plan_count: 0
  slug: adskub-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: AdsKub Rate Limits
  slug: adskub-com-rate-limits
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 16.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.21
  coverage:
    artifact_dirs: 25
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.2
  provenance:
    conformance: unknown
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adskub-com/adskub-com-2026-12-08T091236.png
security:
- kind: authentication
  name: AdsKub Authentication
  slug: adskub-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AdsKub Domain Security
  slug: adskub-com-domain-security
  summary_line: TLSv1.3
slug: adskub-com
tags:
- Classifieds
- Marketplace
- Real Estate
- Vehicles
- Thailand
- Phuket
website: https://adskub.com/
---
