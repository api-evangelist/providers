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
  href: https://artifacts.apis.io/campus-apartments/hosts/campus-apartments-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/campus-apartments-hosts.yml
- group: other
  href: https://artifacts.apis.io/campus-apartments/vendors/campus-apartments-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/campus-apartments-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.campusapartments.com/blog
- group: auth
  href: https://artifacts.apis.io/campus-apartments/security/campus-apartments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/campus-apartments-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.campusapts.com
- group: company
  title: ''
  type: About
  url: https://www.campusapts.com/about/
- group: other
  title: ''
  type: Properties
  url: https://www.campusapts.com/apartments/
- group: other
  title: ''
  type: Leadership
  url: https://www.campusapts.com/leadership/
- group: other
  title: ''
  type: Services
  url: https://www.campusapts.com/services/
- group: company
  title: ''
  type: News
  url: https://www.campusapts.com/news/
- group: company
  title: ''
  type: Careers
  url: https://www.campusapts.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.campusapts.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.campusapts.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.campusapts.com/terms-of-use/
- group: other
  href: https://artifacts.apis.io/campus-apartments/privacy/campus-apartments-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/campus-apartments-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.campusapts.com
  reason: no-developer-program
  state: none
created: '2026-05-23'
description: Campus Apartments is a privately held student housing developer, owner, and operator headquartered in Philadelphia, Pennsylvania. Founded in 1958, the company originally served students of the University of Pennsylvania and has grown into one of the largest privately held student housing companies based in the United States, operating over 145 properties across more than 25 states with a portfolio of roughly 70,000 beds. The firm is led by CEO David J. Adelman and operates alongside affiliated brand presence historically associated with the Campus Crest student housing portfolio. Campus Apartments does not publish a public developer API, OpenAPI documentation, SDK, or developer portal.
image: https://www.campusapts.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Campus Apartments
nav: Providers
network: true
overview: 'Campus Apartments is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Student Housing, Real Estate, Property Management, Higher Education, and Multifamily.


  Campus Apartments'' developer surface includes engineering blog, product news, and 13 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 9.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.04
  coverage:
    artifact_dirs: 11
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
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
  name: Campus Apartments Domain Security
  slug: campus-apartments-domain-security
  summary_line: TLSv1.3 · DMARC
slug: campus-apartments
tags:
- Student Housing
- Real Estate
- Property Management
- Higher Education
- Multifamily
- Privately Held
website: https://www.campusapts.com
---
