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
  href: https://artifacts.apis.io/champion-iron/hosts/champion-iron-hosts.yml
  title: ''
  type: Hosts
  url: hosts/champion-iron-hosts.yml
- group: other
  href: https://artifacts.apis.io/champion-iron/vendors/champion-iron-vendors.yml
  title: ''
  type: Vendors
  url: vendors/champion-iron-vendors.yml
- group: auth
  href: https://artifacts.apis.io/champion-iron/security/champion-iron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/champion-iron-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.championiron.com/
- group: company
  title: ''
  type: Newsroom
  url: https://newsroom.championiron.com/
- group: company
  title: ''
  type: Investors
  url: https://www.championiron.com/investors/
- group: operate
  title: ''
  type: Support
  url: https://www.championiron.com/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://www.championiron.com/frequently-asked-questions/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.championiron.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.championiron.com/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.championiron.com/cookie-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/1809213
- group: commercial
  href: https://artifacts.apis.io/champion-iron/terms/champion-iron-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/champion-iron-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/champion-iron/privacy/champion-iron-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/champion-iron-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/champion-iron/eligibility/champion-iron-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/champion-iron-eligibility.yml
created: '2026-10-21'
description: 'Champion Iron Limited (TSX: CIA, ASX: CIA, OTCQX: CIAFF) is a high-purity iron ore producer with operations in Canada and Norway. Through its subsidiary Quebec Iron Ore Inc. it owns and operates the Bloom Lake Mining Complex near Fermont, Québec, an open-pit operation with two concentration plants (15M wmt/yr nameplate capacity) that produces low-contaminant, direct-reduction-grade iron ore concentrate shipped by rail to Sept-Îles. It also operates Rana Gruber in Mo i Rana, Norway, and holds growth projects including Kamistiatusset (Kami) in Newfoundland and Labrador. Head office is in Rozelle, NSW, Australia, with Canadian offices in Montréal, Toronto and Québec City. The company publishes no public API, developer portal or API documentation.'
image: https://www.championiron.com/wp-content/uploads/2017/04/champion-iron.png
layout: provider
modified: '2026-10-21'
name: Champion Iron
nav: Providers
network: true
overview: 'Champion Iron is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mining, Iron Ore, Metals, and Natural Resources.


  Champion Iron''s developer surface includes support, FAQ, and 13 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 11.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.0
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/champion-iron/champion-iron-2026-11-03T123819.png
security:
- kind: domain-security
  name: Champion Iron Domain Security
  slug: champion-iron-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: champion-iron
tags:
- Company
- Mining
- Iron Ore
- Metals
- Natural Resources
- Steel Supply Chain
- Canada
- Australia
website: https://www.championiron.com/
---
