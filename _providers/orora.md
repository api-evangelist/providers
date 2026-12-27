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
- group: other
  href: https://artifacts.apis.io/orora/hosts/orora-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orora-hosts.yml
- group: auth
  href: https://artifacts.apis.io/orora/security/orora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orora-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ororagroup.com/
- group: company
  title: ''
  type: About
  url: https://www.ororagroup.com/about
- group: company
  title: ''
  type: Newsroom
  url: https://www.ororagroup.com/news
- group: operate
  title: ''
  type: Contact
  url: https://www.ororagroup.com/contact-us
- group: company
  title: ''
  type: Careers
  url: https://www.ororagroup.com/careers
- group: company
  title: ''
  type: Investors
  url: https://www.ororagroup.com/investors
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ororagroup.com/about/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ororagroup.com/about/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/orora-group-limited
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCM1WN6Ro-cwHb46rZpg4IPA
- group: commercial
  href: https://artifacts.apis.io/orora/terms/orora-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/orora-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/orora/privacy/orora-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/orora-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/orora/eligibility/orora-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/orora-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/orora/data-license/orora-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/orora-data-license.yml
created: '2026-10-22'
description: 'Orora (Orora Group Limited, ASX: ORA) is an Australian-listed packaging company that describes itself as the global leader in sustainable glass and aluminium packaging, partnering with major drinks brands. Its roughly 4,500-person team runs 17 sites across Australia, North America, Europe and the UAE, covering design, manufacturing and decoration of glass bottles and aluminium beverage cans. Orora does not publish a public developer portal or API; this profile was surfaced from the australia-apidays-2026 harvest.'
image: https://www.ororagroup.com/images/fb-default.jpg
layout: provider
modified: '2026-10-22'
name: Orora
nav: Providers
network: true
overview: 'Orora is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Packaging, Manufacturing, Glass, and Aluminium Cans.


  Orora''s developer surface includes YouTube channel and 15 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.14
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orora Domain Security
  slug: orora-domain-security
  summary_line: TLSv1.3 · DMARC
slug: orora
tags:
- Company
- Packaging
- Manufacturing
- Glass
- Aluminium Cans
- Beverages
- Sustainability
- Australia
- ASX Listed
website: https://www.ororagroup.com/
---
