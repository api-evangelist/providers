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
- group: company
  title: ''
  type: Website
  url: https://www.bloomenergy.com
- group: company
  title: ''
  type: Blog
  url: https://www.bloomenergy.com/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://www.bloomenergy.com/newsroom/
- group: operate
  title: ''
  type: Support
  url: https://www.bloomenergy.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomenergy.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomenergy.com/legal/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.bloomenergy.com/overview/default.aspx
- group: auth
  href: https://artifacts.apis.io/bloom-energy/security/bloom-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloom-energy-domain-security.yml
- group: other
  href: https://artifacts.apis.io/bloom-energy/privacy/bloom-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bloom-energy-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/bloom-energy/data-license/bloom-energy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloom-energy-data-license.yml
created: '2026-07-17'
description: 'Bloom Energy Corporation (NYSE: BE) is a San Jose, California hardtech company that designs and manufactures solid-oxide fuel cell "Energy Server" platforms which generate electricity on-site from natural gas, biogas, or hydrogen through an electrochemical process rather than combustion. Its modular systems deliver resilient, always-on power for data centers, manufacturing, healthcare, utilities, and critical infrastructure, can be deployed in roughly 90 days, and scale from single units to hundreds of megawatts. Bloom also builds high-temperature solid-oxide electrolyzers for low-cost hydrogen production. The company is tracked in the API Evangelist network as a hardtech portfolio company; it publishes no public developer API surface at this time.'
image: https://www.bloomenergy.com/wp-content/uploads/white-Logo.svg
layout: provider
modified: '2026-07-18'
name: Bloom Energy
nav: Providers
network: true
overview: 'Bloom Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardtech, Energy, Fuel Cells, and Clean Energy.


  Bloom Energy''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 11.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.18
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 11.2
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
screenshot: https://apis.io/screenshots/bloom-energy/bloom-energy-2026-07-25T203355.png
security:
- kind: domain-security
  name: Bloom Energy Domain Security
  slug: bloom-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bloom-energy
tags:
- Company
- Hardtech
- Energy
- Fuel Cells
- Clean Energy
- Hydrogen
- Data Center Power
- Electrolyzer
website: https://www.bloomenergy.com
---
