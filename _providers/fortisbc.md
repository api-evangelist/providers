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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/fortisbc/security/fortisbc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fortisbc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fortisbc.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fortisbc
- group: company
  title: ''
  type: Blog
  url: https://www.fortisbc.com/about-us/news-events/stories
- group: start
  title: ''
  type: Login
  url: https://accounts.fortisbc.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.fortisbc.com/accounts/open-close-or-move-your-account/my-energy-use
- group: docs
  title: ''
  type: Documentation
  url: https://www.fortisbc.com/accounts/open-close-or-move-your-account/manage-your-online-account
- group: docs
  title: ''
  type: Documentation
  url: https://www.fortisbc.com/services/commercial-industrial-services/energy-efficiency-tools-for-natural-gas-business-customers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fortisbc.com/services/commercial-industrial-services/energy-efficiency-tools-for-natural-gas-business-customers/portfolio-manager-terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fortisbc.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://outages.fortisbc.com/outages
- group: operate
  title: ''
  type: Support
  url: https://www.fortisbc.com/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FortisBC
- group: design
  href: https://artifacts.apis.io/fortisbc/conformance/fortisbc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fortisbc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fortisbc/llms/fortisbc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fortisbc-llms.txt
- group: other
  href: https://artifacts.apis.io/fortisbc/privacy/fortisbc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fortisbc-privacy-policy.yml
created: '2026-07-27'
description: 'FortisBC is a British Columbia energy utility and a subsidiary of Fortis Inc., delivering natural gas to more than 1,054,000 customers and electricity directly to close to 185,000 customers across the province''s Southern Interior, plus liquefied natural gas from the Tilbury and Mt. Hayes facilities, renewable natural gas, and EV charging. It sits at the regulated distribution tier of the value chain — the wires-and-pipes monopoly that meters the customer — under British Columbia Utilities Commission oversight, in a province with no wholesale electricity market and no consumer energy data right. Its API posture is honestly none: no developer portal, no published API, no OpenAPI, and no Green Button. British Columbia sits outside Ontario''s Green Button regulation (O. Reg. 633/21) and outside Australia''s Consumer Data Right, and the Green Button Alliance reports only "minor discussions of Green Button in British Columbia to-date". Consumer usage data is reachable only by the
  account holder through a SiteMinder-protected customer login at accounts.fortisbc.com, or — for commercial gas customers only — pushed into the US EPA''s ENERGY STAR Portfolio Manager via that platform''s data exchange, an arrangement FortisBC participates in rather than an API it publishes. No open market, grid, or system data is published. Consumer data closed, market data closed.'
image: https://www.fortisbc.com/App_Themes/Images/apple-touch-icon-152x152.png
layout: provider
modified: '2026-07-27'
name: FortisBC
nav: Providers
network: true
overview: 'FortisBC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Canada, Utilities, Electricity, and Natural Gas.


  FortisBC''s developer surface includes engineering blog, documentation, support, and 13 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.11
      facet: regulatory
      mean: 13.2
      score: 13.9
      weight: 0.15
    base: 18.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.3
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.3
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fortisbc/fortisbc-2026-08-07T165419.png
security:
- kind: domain-security
  name: FortisBC Domain Security
  slug: fortisbc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fortisbc
tags:
- Energy
- Canada
- Utilities
- Electricity
- Natural Gas
- Gas Distribution
- Smart Metering
- Renewables
- EV Charging
- LNG
website: https://www.fortisbc.com/
---
