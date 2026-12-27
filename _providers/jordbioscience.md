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
  href: https://artifacts.apis.io/jordbioscience/hosts/jordbioscience-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jordbioscience-hosts.yml
- group: other
  href: https://artifacts.apis.io/jordbioscience/vendors/jordbioscience-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jordbioscience-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.jordbioscience.com/news
- group: auth
  href: https://artifacts.apis.io/jordbioscience/security/jordbioscience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jordbioscience-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jordbioscience.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.jordbioscience.com/technology
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jordbioscience.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jordbioscience.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://www.jordbioscience.com/contact
coverage:
  checked: '2026-12-05'
  detail: The provider's documentation pages are human‑readable HTML with no published OpenAPI, GraphQL, AsyncAPI, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.jordbioscience.com/technology
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Jord Bioscience pioneers microbial activator technology to enhance soil biology and crop performance. By leveraging a systems‑based approach to the soil microbiome, the company delivers consistent crop protection, higher yields, and improved nutrient efficiency for growers. Their solutions are offered as standalone products or integrated into existing agricultural input programs, aiming to transform regenerative agriculture from the ground up.
image: http://static1.squarespace.com/static/6a1749d9d55fa569a1f15526/t/6a17500f11ba7955ee430f5d/1779912719316/JordBioscience_1C_White+copy.png?format=1500w
layout: provider
modified: '2026-12-04'
name: Jordbioscience
nav: Providers
network: true
overview: 'Jordbioscience is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Biotechnology, Soil Health, Crop Science, and Company.


  Jordbioscience''s developer surface includes documentation and 8 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 10.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.62
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jordbioscience/jordbioscience-2026-12-08T222006.png
security:
- kind: domain-security
  name: Jordbioscience Domain Security
  slug: jordbioscience-domain-security
  summary_line: TLSv1.3 · HSTS
slug: jordbioscience
tags:
- Agriculture
- Biotechnology
- Soil Health
- Crop Science
- Company
website: https://www.jordbioscience.com
---
