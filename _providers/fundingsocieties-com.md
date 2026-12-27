---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
  href: https://artifacts.apis.io/fundingsocieties-com/plans/fundingsocieties-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fundingsocieties-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/fundingsocieties-com/llms/fundingsocieties-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fundingsocieties-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/fundingsocieties-com/well-known/fundingsocieties-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fundingsocieties-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/fundingsocieties-com/well-known/fundingsocieties-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fundingsocieties-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fundingsocieties-com/hosts/fundingsocieties-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fundingsocieties-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fundingsocieties-com/vendors/fundingsocieties-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fundingsocieties-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://fundingsocieties.com.my/sign-up
- group: company
  title: ''
  type: Newsroom
  url: https://fundingsocieties.com.my/press/2024
- group: docs
  title: ''
  type: Documentation
  url: https://help.fundingsocieties.com.my/
- group: auth
  href: https://artifacts.apis.io/fundingsocieties-com/security/fundingsocieties-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fundingsocieties-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fundingsocieties.com.my
- group: company
  title: ''
  type: Blog
  url: https://blog.fundingsocieties.com.my/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fundingsocieties.com.my/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fundingsocieties.com.my/privacy-notice
- group: operate
  title: ''
  type: Support
  url: https://help.fundingsocieties.com.my/en/
created: '2026-12-13'
description: Funding Societies Malaysia is a digital financing platform offering SME and micro‑financing, term financing, invoice financing, and investment products across Malaysia. It provides tailored solutions for businesses such as car dealerships and property‑backed secured loans, as well as investment options like Guaranteed Investment Notes and Tradeview Income Fund. The company emphasizes sustainability, quick cash flow, and a digital experience for borrowers and investors.
layout: provider
modified: '2026-12-13'
name: Funding Societies Malaysia
nav: Providers
network: true
overview: 'Funding Societies Malaysia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Small Business, Investment, and Malaysia.


  Funding Societies Malaysia''s developer surface includes signup flow, documentation, engineering blog, support, and 11 more developer resources.'
plans:
- name: Funding Societies Malaysia Plans Pricing
  plan_count: 4
  slug: fundingsocieties-com-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    base: 21.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.87
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.9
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
  name: Funding Societies Malaysia Domain Security
  slug: fundingsocieties-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fundingsocieties-com
tags:
- Company
- Finance
- Small Business
- Investment
- Malaysia
website: https://fundingsocieties.com.my
---
