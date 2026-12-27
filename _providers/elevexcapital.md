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
- group: agent
  href: https://artifacts.apis.io/elevexcapital/llms/elevexcapital-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elevexcapital-llms.txt
- group: other
  href: https://artifacts.apis.io/elevexcapital/hosts/elevexcapital-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elevexcapital-hosts.yml
- group: other
  href: https://artifacts.apis.io/elevexcapital/vendors/elevexcapital-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elevexcapital-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.elevexcapital.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.elevexcapital.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://capvex.elevexcapital.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.elevexcapital.com/blog
- group: auth
  href: https://artifacts.apis.io/elevexcapital/security/elevexcapital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elevexcapital-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.elevexcapital.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://elevexcapital.com
  reason: no-developer-program
  state: none
created: '2026-12-13'
description: Elevex Capital provides equipment financing and leasing solutions tailored to business outcomes, offering application‑only financing up to $1,000,000 with rapid credit decisions. Their services include equipment loans, various lease structures, and white‑label financing platforms for equipment sellers, banks, and capital‑market partners. The company serves U.S. businesses across industries such as agriculture, automotive repair, aviation, construction, and healthcare, aiming to increase conversions and enhance customer journeys through customizable payment solutions.
image: https://www.elevexcapital.com/og.png
layout: provider
modified: '2026-12-13'
name: Elevex Capital
nav: Providers
network: true
overview: 'Elevex Capital is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Equipment, Leasing, B2B, and US.


  Elevex Capital''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.6
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Elevex Capital Domain Security
  slug: elevexcapital-domain-security
  summary_line: TLSv1.3 · DMARC
slug: elevexcapital
tags:
- Finance
- Equipment
- Leasing
- B2B
- US
website: https://www.elevexcapital.com
---
