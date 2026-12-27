---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/trumarxdatapartnersinc/hosts/trumarxdatapartnersinc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trumarxdatapartnersinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/trumarxdatapartnersinc/vendors/trumarxdatapartnersinc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trumarxdatapartnersinc-vendors.yml
- group: start
  href: https://comet.trumarx.com/transaction-client/login/login.iface
  title: ''
  type: Login
  url: https://comet.trumarx.com/transaction-client/login/login.iface?__hstc=21858660.6c1a9ffabf3afbbcce6fe7b8149a5d87.1762986519010.1762986519010.1762986519010.1&__hssc=21858660.4.1762986519010&__hsfp=2124359430
- group: auth
  href: https://artifacts.apis.io/trumarxdatapartnersinc/security/trumarxdatapartnersinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trumarxdatapartnersinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trumarx.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.trumarx.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.trumarx.com/news-and-events
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trumarx.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trumarx.com/privacy-policy
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://blog.trumarx.com/mcp
  - status: 403
    url: https://comet.trumarx.com/mcp
  - status: 403
    url: https://connect.trumarx.com/mcp
  - status: 200
    url: https://trumarx.com
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: TruMarx Data Partners, Inc. (TDP) is an energy markets technology company whose current management originated at GlobalView Software Inc. before forming TDP in 2007. The company operates CG Hub, a marketplace for certified natural gas, LNG and RNG/biomethane transactions designed in association with methane-abatement non-profit MIQ to improve emissions transparency and liquidity, and COMET, an Energy Transaction as a Service (ETaaS) marketplace used by producers, marketers and end buyers across 17 standard energy asset classes. Headquartered in Newark, Delaware with offices in the USA, Europe and Asia.
image: https://static1.squarespace.com/static/5bae53c54d546e312aa6b3f4/t/68763f66ccae970701df43f0/1752579942677/200x200+Logo.png?format=1500w
layout: provider
modified: '2026-12-25'
name: TruMarx Data Partners
nav: Providers
network: true
overview: 'TruMarx Data Partners is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Commodities, Natural Gas, LNG, and Biomethane.


  TruMarx Data Partners'' developer surface includes engineering blog and 8 more developer resources.'
plans:
- name: TruMarx Data Partners Plans Pricing
  plan_count: 0
  slug: trumarxdatapartnersinc-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: TruMarx Data Partners Rate Limits
  slug: trumarxdatapartnersinc-rate-limits
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 11.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.39
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TruMarx Data Partners Domain Security
  slug: trumarxdatapartnersinc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trumarxdatapartnersinc
tags:
- Energy
- Commodities
- Natural Gas
- LNG
- Biomethane
- Carbon Credits
- Marketplace
- ESG
- Methane
- Trading
website: https://www.trumarx.com/
---
