---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
api_count: 1
apis:
- description: Motley NYC provides data APIs for NYC schools, neighborhoods, and admissions as described in their documentation.
  name: Motley NYC API
  slug: motley-nyc-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/motley-nyc/plans/motley-nyc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/motley-nyc-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/motley-nyc/llms/motley-nyc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/motley-nyc-llms.txt
- group: other
  href: https://artifacts.apis.io/motley-nyc/hosts/motley-nyc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/motley-nyc-hosts.yml
- group: other
  href: https://artifacts.apis.io/motley-nyc/vendors/motley-nyc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/motley-nyc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://motley.nyc/terms
- group: operate
  title: ''
  type: Support
  url: https://motley.nyc/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://motley.nyc/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://motley.nyc/pricing
- group: start
  title: ''
  type: Login
  url: https://motley.nyc/auth/sign-in
- group: start
  title: ''
  type: GettingStarted
  url: https://motley.nyc/help/getting-started
- group: auth
  href: https://artifacts.apis.io/motley-nyc/security/motley-nyc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motley-nyc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://motley.nyc/
- group: auth
  href: https://artifacts.apis.io/motley-nyc/security/motley-nyc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motley-nyc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://motley.nyc/
created: '2026-11-18'
description: Motley NYC is the family intelligence platform for New York City, helping parents research neighborhoods and schools. It provides data on 197 residential neighborhoods, public, charter and private schools, admissions, safety, transit, and cost, with sources and scoring formulas published. The platform aims to simplify choosing the right school and community for families.
image: https://motley.nyc/opengraph-image?042b6b1ed2fe6c3e
layout: provider
modified: '2026-11-18'
name: Motley NYC
nav: Providers
network: true
overview: 'Motley NYC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Data, Families, NYC, and Real Estate.


  Motley NYC''s developer surface includes support, pricing, getting-started guide, and 11 more developer resources.'
plans:
- name: Motley NYC Plans Pricing
  plan_count: 2
  slug: motley-nyc-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 20.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.01
  coverage:
    artifact_dirs: 8
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.0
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
  name: Motley NYC Domain Security
  slug: motley-nyc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: motley-nyc
tags:
- Education
- Data
- Families
- NYC
- Real Estate
website: https://motley.nyc/
---
