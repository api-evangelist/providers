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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Eggoz Nutrition
  name: Eggoz GraphQL API
  slug: eggoz-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/eggoz/llms/eggoz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eggoz-llms.txt
- group: agent
  href: https://artifacts.apis.io/eggoz/well-known/eggoz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eggoz-well-known.yml
- group: other
  href: https://artifacts.apis.io/eggoz/hosts/eggoz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eggoz-hosts.yml
- group: other
  href: https://artifacts.apis.io/eggoz/vendors/eggoz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eggoz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/eggoz/security/eggoz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eggoz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eggoz.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.eggoz.com/pages/about-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eggoz.com/pages/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eggoz.com/pages/privacy-policy-new
- group: company
  title: ''
  type: Blog
  url: https://www.eggoz.com/blogs/egg-facts
created: '2026-11-30'
description: Eggoz Nutrition provides farm-fresh, traceable eggs sourced from Indian farmers, emphasizing high-quality protein and transparent supply chains. Their mission is to deliver nutritious, responsibly produced eggs while supporting farmer partners with technology and fair market access, aiming for a protein‑positive India.
image: http://www.eggoz.com/cdn/shop/files/Eggoz_Logo_Blk_1.png?height=628&pad_color=ffffff&v=1789731803&width=1200
layout: provider
modified: '2026-11-30'
name: Eggoz Nutrition
nav: Providers
network: true
overview: 'Eggoz Nutrition is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Food, Nutrition, and Traceability.


  Eggoz Nutrition''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.05
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Eggoz Nutrition Domain Security
  slug: eggoz-domain-security
  summary_line: TLSv1.3 · HSTS
slug: eggoz
tags:
- Company
- Agriculture
- Food
- Nutrition
- Traceability
website: https://www.eggoz.com/
---
