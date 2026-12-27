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
- group: other
  href: https://artifacts.apis.io/remine/hosts/remine-hosts.yml
  title: ''
  type: Hosts
  url: hosts/remine-hosts.yml
- group: other
  href: https://artifacts.apis.io/remine/vendors/remine-vendors.yml
  title: ''
  type: Vendors
  url: vendors/remine-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.remine.com/
- group: auth
  href: https://artifacts.apis.io/remine/security/remine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://remine.com/
- group: operate
  title: ''
  type: Support
  url: https://support.remine.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://mortgage.remine.com/signup
- group: company
  title: ''
  type: Partner
  url: https://remine.com/mlss-associations
- group: commercial
  title: ''
  type: TermsOfService
  url: https://remine.com/tos-privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/remine
- group: commercial
  href: https://artifacts.apis.io/remine/terms/remine-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/remine-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/remine/eligibility/remine-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/remine-eligibility.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://blog.remine.com/mcp
  - status: 403
    url: https://help.remine.com/mcp
  - status: 403
    url: https://info.remine.com/mcp
  - status: 200
    url: https://remine.com/
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: Remine is a Bellingham, Washington-based real estate data and prospecting platform delivered to agents, lenders, MLSs and REALTOR associations, often as an MLS member benefit. It combines property, owner, tax and mortgage data (including distressed deals, rate and loan duration) with predictive likely-to-sell analytics, nationwide map search and lead contact information, alongside Remine Pro and Remine Docs (document storage, sharing and e-signature). Remine publishes no public API, developer documentation or machine-readable contract; product help is in its Zendesk support center.
image: https://remine.com/wp-content/uploads/2025/12/remine-og.jpg
layout: provider
modified: '2026-10-13'
name: Remine
nav: Providers
network: true
overview: 'Remine is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Property Data, Mortgage Data, and Lead Generation.


  Remine''s developer surface includes documentation, support, signup flow, and 9 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.42
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 20.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/remine/remine-2026-11-03T142139.png
security:
- kind: domain-security
  name: Remine Domain Security
  slug: remine-domain-security
  summary_line: TLSv1.3 · DMARC
slug: remine
tags:
- Company
- Real Estate
- Property Data
- Mortgage Data
- Lead Generation
- Predictive Analytics
- MLS
website: https://remine.com/
---
