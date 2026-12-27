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
- description: Freight and logistics documentation covering API endpoints for shipments, tracking, and billing.
  name: GoComet API
  slug: gocomet-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.gocomet.com/
- group: agent
  href: https://artifacts.apis.io/gocomet/llms/gocomet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gocomet-llms.txt
- group: other
  href: https://artifacts.apis.io/gocomet/hosts/gocomet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gocomet-hosts.yml
- group: other
  href: https://artifacts.apis.io/gocomet/vendors/gocomet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gocomet-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gocomet.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gocomet.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.gocomet.com/website/files/press/gocomet-press.zip
- group: start
  title: ''
  type: Login
  url: https://www.gocomet.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.gocomet.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.gocomet.com/
- group: auth
  href: https://artifacts.apis.io/gocomet/security/gocomet-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gocomet-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gocomet/security/gocomet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gocomet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gocomet.com
created: '2026-12-02'
description: GoComet provides AI‑powered supply chain visibility and automation software, offering a platform that maps end‑to‑end logistics workflows, integrates data from ERP, TMS and partner systems, and enables autonomous AI agents to execute tasks across global trade. Founded in 2017, the company serves over 500 enterprise customers across 70+ countries, handling millions of containers and billions in trade value, with a mission to replace manual coordination with intelligent automation.
image: https://www.gocomet.com/website/static/images/meta/capture15.jpg
layout: provider
modified: '2026-12-02'
name: Gocomet
nav: Providers
network: true
overview: 'Gocomet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Supply Chain, Logistics, and Automation.


  Gocomet''s developer surface includes engineering blog, documentation, and 11 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 15.1
      score: 12.9
      weight: 0.15
    base: 17.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.84
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 16.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gocomet/gocomet-2026-12-08T212704.png
security:
- kind: domain-security
  name: Gocomet Domain Security
  slug: gocomet-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Gocomet Trust Center
  slug: gocomet-trust-center
  summary_line: SOC 2, GDPR
slug: gocomet
tags:
- Company
- Artificial Intelligence
- Supply Chain
- Logistics
- Automation
- Software-as-a-Service
website: https://www.gocomet.com
---
