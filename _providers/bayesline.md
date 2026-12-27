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
- description: Public API documented at Bayesline docs, providing analytics endpoints.
  name: Bayesline Public API
  slug: bayesline-public-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bayesline/hosts/bayesline-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bayesline-hosts.yml
- group: other
  href: https://artifacts.apis.io/bayesline/vendors/bayesline-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bayesline-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bayesline.com/latest/quickstart.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bayesline.com/
- group: auth
  href: https://artifacts.apis.io/bayesline/security/bayesline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bayesline-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bayesline.com
coverage:
  checked: '2026-12-10'
  detail: The main site renders only a JavaScript shell and the docs provide no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://bayesline.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-10'
description: Bayesline provides highly customizable and blazingly fast analytics solutions for asset managers, enabling real-time data processing, advanced risk modeling, and portfolio optimization. Their platform integrates seamlessly with existing financial data pipelines, offering scalable cloud-native infrastructure and robust security features. Founded with support from Y Combinator, Bayesline aims to empower investment firms with cutting-edge analytics tools that accelerate decision-making and improve performance across diverse asset classes.
layout: provider
modified: '2026-12-10'
name: Bayesline
nav: Providers
network: true
overview: 'Bayesline is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Finance, Asset Management, and Cloud.


  Bayesline''s developer surface includes getting-started guide, documentation, and 4 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 9.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 7.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bayesline Domain Security
  slug: bayesline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bayesline
tags:
- Company
- Analytics
- Finance
- Asset Management
- Cloud
website: https://bayesline.com
---
