---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/october/plans/october-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/october-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/october/llms/october-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/october-llms.txt
- group: auth
  href: https://artifacts.apis.io/october/well-known/october-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/october-help-security.txt
- group: agent
  href: https://artifacts.apis.io/october/well-known/october-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/october-well-known.yml
- group: other
  href: https://artifacts.apis.io/october/hosts/october-hosts.yml
  title: ''
  type: Hosts
  url: hosts/october-hosts.yml
- group: other
  href: https://artifacts.apis.io/october/vendors/october-vendors.yml
  title: ''
  type: Vendors
  url: vendors/october-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://october.eu/security/
- group: start
  title: ''
  type: GettingStarted
  url: http://help.october.eu/en/articles/3563777-getting-started-with-october
- group: auth
  href: https://artifacts.apis.io/october/security/october-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/october-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://october.eu
- group: company
  title: ''
  type: Blog
  url: https://october.eu/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://october.eu/pricing-conditions/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://october.eu/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://october.eu/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://help.october.eu/en/
- group: docs
  title: ''
  type: Documentation
  url: https://october.eu/help/en/
created: '2026-12-14'
description: October is a European crowdlending platform that connects lenders with borrowers across the EU. It offers a marketplace for retail and institutional investors to fund loans, provides detailed loan statistics, and ensures regulatory compliance through its partnership with EvenFi. The service includes a borrower portal, lender resources, and a range of educational materials to support responsible lending practices.
image: https://october.eu/wp-content/uploads/2020/10/illustration-questions.svg
layout: provider
modified: '2026-12-14'
name: October
nav: Providers
network: true
overview: 'October is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Crowdlending, Finance, Marketplace, EU, and Lending.


  October''s developer surface includes getting-started guide, engineering blog, pricing, support, documentation, and 11 more developer resources.'
plans:
- name: October Plans Pricing
  plan_count: 4
  slug: october-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    base: 23.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.95
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: October Domain Security
  slug: october-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: october
tags:
- Crowdlending
- Finance
- Marketplace
- EU
- Lending
website: https://october.eu
---
