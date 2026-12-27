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
  href: https://artifacts.apis.io/diplopia/hosts/diplopia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/diplopia-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.diplopia.co/privacy-policy.html
- group: company
  title: ''
  type: Blog
  url: https://www.diplopia.co/blog/frame-your-new-year.html
- group: auth
  href: https://artifacts.apis.io/diplopia/security/diplopia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diplopia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.diplopia.co
- group: other
  href: https://artifacts.apis.io/diplopia/privacy/diplopia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/diplopia-privacy-policy.yml
coverage:
  checked: '2026-10-23'
  detail: No public developer documentation or API specifications were found on the site.
  evidence:
  - status: 200
    url: https://www.diplopia.co
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: Diplopia is an optometry practice and eyewear retailer based in Richland Center, Wisconsin. The company offers comprehensive eye exams, contact lens services, dry eye treatment, diabetic eye exams, and a curated selection of artisan eyewear. Their mission emphasizes empowering vision and elevating lives through modern eye care, with a focus on community service and innovative eye health solutions.
layout: provider
modified: '2026-10-23'
name: Diplopia
nav: Providers
network: true
overview: 'Diplopia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Optometry, Eyewear, Healthcare, Retail, and Wisconsin.


  Diplopia''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 7.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.39
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 6.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/diplopia/diplopia-2026-11-03T130739.png
security:
- kind: domain-security
  name: Diplopia Domain Security
  slug: diplopia-domain-security
  summary_line: TLSv1.3 · HSTS
slug: diplopia
tags:
- Optometry
- Eyewear
- Healthcare
- Retail
- Wisconsin
website: https://www.diplopia.co
---
