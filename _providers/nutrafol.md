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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API providing access to Nutrafol data as discovered at https://nutrafol.com/graphql
  name: Nutrafol GraphQL API
  slug: nutrafol-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nutrafol/well-known/nutrafol-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nutrafol-well-known.yml
- group: other
  href: https://artifacts.apis.io/nutrafol/hosts/nutrafol-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nutrafol-hosts.yml
- group: other
  href: https://artifacts.apis.io/nutrafol/vendors/nutrafol-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nutrafol-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nutrafol.com/our/brand/support/legal/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://help.nutrafol.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nutrafol.com/our/brand/support/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.nutrafol.com/our/brand/about/press/
- group: start
  title: ''
  type: Login
  url: https://nutrafol.com/customer/account/login/
- group: company
  title: ''
  type: Blog
  url: https://nutrafol.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.nutrafol.com/
- group: auth
  href: https://artifacts.apis.io/nutrafol/security/nutrafol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nutrafol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nutrafol.com
created: '2026-12-17'
description: Nutrafol is a hair wellness company offering clinically‑backed supplements designed to improve hair growth and health. The brand emphasizes science‑driven formulations, vegan‑friendly options, and partnerships with medical professionals and athletes. It provides a range of products for men, women, and postpartum users, and shares detailed ingredient information, clinical studies, and a commitment to quality and safety.
layout: provider
modified: '2026-12-17'
name: Nutrafol
nav: Providers
network: true
overview: 'Nutrafol is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Hair Supplements, Nutraceuticals, Women''s Health, Men''s Health, and Dermatology.


  Nutrafol''s developer surface includes support, engineering blog, documentation, and 9 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 12.1
      score: 12.7
      weight: 0.15
    base: 15.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.32
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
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
  previous_composite: 15.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nutrafol Domain Security
  slug: nutrafol-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nutrafol
tags:
- Hair Supplements
- Nutraceuticals
- Women's Health
- Men's Health
- Dermatology
- Wellness
- HSA/FSA
- Clinical Studies
website: https://www.nutrafol.com
---
