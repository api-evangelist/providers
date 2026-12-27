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
    mcp_server: platform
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/perenti/well-known/perenti-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/perenti-well-known.yml
- group: other
  href: https://artifacts.apis.io/perenti/hosts/perenti-hosts.yml
  title: ''
  type: Hosts
  url: hosts/perenti-hosts.yml
- group: auth
  href: https://artifacts.apis.io/perenti/security/perenti-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perenti-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.perenti.com/
- group: company
  title: ''
  type: About
  url: https://www.perenti.com/about/our-story/
- group: operate
  title: ''
  type: Contact
  url: https://www.perenti.com/contact/
- group: company
  title: ''
  type: Newsroom
  url: https://www.perenti.com/news-media/
- group: company
  title: ''
  type: Careers
  url: https://www.perenti.com/careers/
- group: company
  title: ''
  type: Investors
  url: https://www.perenti.com/investors/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.perenti.com/privacy-statement/
- group: other
  title: ''
  type: Disclaimer
  url: https://www.perenti.com/disclaimer/
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/company/perenti
created: '2026-10-22'
description: 'Perenti (ASX-listed, www.perenti.com) describes itself as a leading global diversified mining services group with interests in contract mining, drilling services, mining services and technology solutions. From origins in Kalgoorlie in the 1980s it has grown into one of the largest mining services companies in the world, offering surface and underground hard-rock mining, drilling, equipment supply and procurement, and mining technology (including the idoba software business, e.g. idoba.sim and idoba.predict) with a workforce of about 10,000 across four continents. No public developer portal, API documentation or API contract was found on its site. Surfaced via the API Evangelist harvest backlog (source: australia-apidays-2026).'
image: https://www.perenti.com/wp-content/uploads/2025/09/HOME-1024x348.jpg
layout: provider
modified: '2026-10-22'
name: Perenti
nav: Providers
network: true
overview: Perenti is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mining, Mining Services, Contract Mining, and Drilling.
random_paper: 39
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 7.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.82
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 0.0
    discoverability: 53.3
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
  previous_composite: 5.8
  provenance:
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/perenti/perenti-2026-11-03T141130.png
security:
- kind: domain-security
  name: Perenti Domain Security
  slug: perenti-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: perenti
tags:
- Company
- Mining
- Mining Services
- Contract Mining
- Drilling
- Underground Mining
- Mining Technology
- Australia
website: https://www.perenti.com/
---
