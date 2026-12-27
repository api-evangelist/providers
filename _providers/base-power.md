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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.basepowercompany.com
- group: company
  title: ''
  type: About
  url: https://www.basepowercompany.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.basepowercompany.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.basepowercompany.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.basepowercompany.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://account.basepowercompany.com/sign-in
- group: start
  title: ''
  type: Login
  url: https://account.basepowercompany.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.basepowercompany.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.basepowercompany.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/base-power/llms/base-power-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/base-power-llms.txt
- group: auth
  href: https://artifacts.apis.io/base-power/security/base-power-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/base-power-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/base-power/terms/base-power-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/base-power-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/base-power/privacy/base-power-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/base-power-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/base-power/eligibility/base-power-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/base-power-eligibility.yml
created: '2026-07-17'
description: 'Base Power (Base Texas REP, LLC, PUCT License #10338) is an Austin, Texas home energy company that pairs an installed home battery (40–80 kWh) with retail electricity service across Texas and Illinois. The battery powers a home automatically during outages with no manual switch and helps lower the energy bill: batteries charge when grid demand is low and send power back to the grid when demand is high (grid-balancing), and that grid revenue helps keep member energy rates low. Base can be the retail electricity provider with or without a battery, works with existing solar, and serves the Oncor, CenterPoint, AEP Texas, TNMP, CoServ, GVEC, Farmers Electric, and El Paso Electric areas in Texas plus ComEd in Illinois. Led by CEO Zach Dell and co-founder Justin Lopas; named to the TIME100 Most Influential Companies (2026); backed by Andreessen Horowitz, Lightspeed Venture Partners, Addition, Bond Capital, Ribbit Capital, and Spark Capital. This profile was enriched by the API Evangelist
  pipeline; Base publishes no public developer API.'
image: https://www.basepowercompany.com/_bpc/assets/og-default.png
layout: provider
modified: '2026-07-18'
name: Base Power
nav: Providers
network: true
overview: 'Base Power is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clean Energy, Energy, Home Battery, and Energy Storage.


  Base Power''s developer surface includes engineering blog, support, pricing, signup flow, and 10 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 16.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/base-power/base-power-2026-07-25T202417.png
security:
- kind: domain-security
  name: Base Power Domain Security
  slug: base-power-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: base-power
tags:
- Company
- Clean Energy
- Energy
- Home Battery
- Energy Storage
- Electricity
- Grid
- Retail Electric Provider
- Texas
- Illinois
website: https://www.basepowercompany.com
---
