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
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Visitt provides AI‑driven property management and operations software for commercial real‑estate owners and managers.
  name: Visitt API
  slug: visitt-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/visittio/llms/visittio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/visittio-llms.txt
- group: auth
  href: https://artifacts.apis.io/visittio/well-known/visittio-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/visittio-help-security.txt
- group: agent
  href: https://artifacts.apis.io/visittio/well-known/visittio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/visittio-well-known.yml
- group: other
  href: https://artifacts.apis.io/visittio/hosts/visittio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/visittio-hosts.yml
- group: other
  href: https://artifacts.apis.io/visittio/vendors/visittio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/visittio-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://visitt.io/terms
- group: operate
  title: ''
  type: Support
  url: https://help.visitt.io/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://visitt.io/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://visitt.io/newsroom
- group: company
  title: ''
  type: Blog
  url: https://visitt.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: http://help.visitt.io/en/articles/9414363-amenities-setup-booking-management-and-reservation-rules
- group: docs
  title: ''
  type: Documentation
  url: https://help.visitt.io/
- group: auth
  href: https://artifacts.apis.io/visittio/security/visittio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/visittio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://visitt.io
created: '2026-12-24'
description: Visittio provides AI‑driven property management and operations software for commercial real‑estate (CRE) owners and managers. The platform automates work orders, inspections, preventive maintenance, tenant communications, reporting, and more, leveraging artificial intelligence to streamline building operations and improve efficiency across portfolios.
image: https://cdn.prod.website-files.com/613a28a7a476b57e9a37bde8/67e67bfec774424953bea94e_Twitter%20post%20-%201.min.jpg
layout: provider
modified: '2026-12-24'
name: Visittio
nav: Providers
network: true
overview: 'Visittio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Property Management, Commercial Real Estate, Artificial Intelligence, and Operations Software.


  Visittio''s developer surface includes support, engineering blog, getting-started guide, documentation, and 10 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 17.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.68
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Visittio Domain Security
  slug: visittio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: visittio
tags:
- Company
- Property Management
- Commercial Real Estate
- Artificial Intelligence
- Operations Software
website: https://visitt.io
---
