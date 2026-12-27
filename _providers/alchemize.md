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
api_count: 1
apis:
- description: 'Programmatic access to Alchemize customs-brokerage and trade-compliance workflows for importers (shipment status, communications, and compliance data), advertised alongside EDI and portal access. The '
  name: Alchemize API
  slug: alchemize-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://tryalchemize.com/blog/
- group: auth
  href: https://artifacts.apis.io/alchemize/security/alchemize-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alchemize-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryalchemize.com
- group: other
  title: ''
  type: Company
  url: https://www.ycombinator.com/companies/alchemize
created: '2026-07-17'
description: Alchemize is an AI-enabled customs brokerage that automates import compliance workflows for importers. The Y Combinator (Spring 2026) company pairs licensed customs expertise with artificial intelligence to answer regulatory and tariff questions in minutes rather than days, reduce manual data-entry errors before shipments reach the port, and give importers a single view of every shipment, status, and communication via API, EDI, or web portal. Founded by Robert Hou (previously Confido, YC) and Samuel Fu (previously Netflix), Alchemize targets inefficiency in the $30B+ customs brokerage industry with an AI-native compliance and trade-operations platform.
image: https://tryalchemize.com/alchemize_logo.png
layout: provider
modified: '2026-10-06'
name: Alchemize
nav: Providers
network: true
overview: 'Alchemize is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customs Brokerage, Trade Compliance, Supply Chain, and Logistics.


  Alchemize''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 7.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.12
  coverage:
    artifact_dirs: 5
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 5.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alchemize/alchemize-2026-07-25T195545.png
security:
- kind: domain-security
  name: Alchemize Domain Security
  slug: alchemize-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alchemize
tags:
- Company
- Customs Brokerage
- Trade Compliance
- Supply Chain
- Logistics
- Import Export
- Artificial Intelligence
- EDI
- Y Combinator
website: https://tryalchemize.com
---
