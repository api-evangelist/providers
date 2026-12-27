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
- group: other
  href: https://artifacts.apis.io/definity/hosts/definity-hosts.yml
  title: ''
  type: Hosts
  url: hosts/definity-hosts.yml
- group: other
  href: https://artifacts.apis.io/definity/vendors/definity-vendors.yml
  title: ''
  type: Vendors
  url: vendors/definity-vendors.yml
- group: auth
  href: https://artifacts.apis.io/definity/security/definity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/definity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.definity.com/English/overview/default.aspx
- group: company
  title: ''
  type: AboutUs
  url: https://www.definityfinancial.com/English/about-us/default.aspx
- group: company
  title: ''
  type: Investors
  url: https://www.definityfinancial.com/English/investors/default.aspx
- group: company
  title: ''
  type: Newsroom
  url: https://www.definityfinancial.com/English/newsroom/default.aspx
- group: other
  title: ''
  type: Sustainability
  url: https://www.definityfinancial.com/English/sustainability/default.aspx
- group: company
  title: ''
  type: Careers
  url: https://www.definityfinancial.com/English/careers/default.aspx
- group: operate
  title: ''
  type: ContactUs
  url: https://www.definityfinancial.com/English/contact-us/default.aspx
created: '2026-10-22'
description: Definity provides financial services technology solutions, offering a platform for managing and analyzing investment data, risk, and compliance. The company focuses on delivering robust tools for asset managers, enabling data integration, reporting, and workflow automation across the investment lifecycle. Their services aim to improve decision-making efficiency and regulatory adherence for financial institutions.
layout: provider
modified: '2026-10-22'
name: Definity
nav: Providers
network: true
overview: Definity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Technology, Investment, Data Analytics, and Compliance.
random_paper: 20
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.71
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 2.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Definity Domain Security
  slug: definity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: definity
tags:
- Finance
- Technology
- Investment
- Data Analytics
- Compliance
website: https://www.definity.com/English/overview/default.aspx
---
