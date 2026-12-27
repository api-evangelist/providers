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
- group: agent
  href: https://artifacts.apis.io/convertinsights/llms/convertinsights-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/convertinsights-llms.txt
- group: other
  href: https://artifacts.apis.io/convertinsights/hosts/convertinsights-hosts.yml
  title: ''
  type: Hosts
  url: hosts/convertinsights-hosts.yml
- group: other
  href: https://artifacts.apis.io/convertinsights/vendors/convertinsights-vendors.yml
  title: ''
  type: Vendors
  url: vendors/convertinsights-vendors.yml
- group: auth
  href: https://artifacts.apis.io/convertinsights/security/convertinsights-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convertinsights-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://conversioninsights.com
coverage:
  checked: '2026-10-10'
  detail: The company provides AI advisory services and does not expose a developer program or public API.
  evidence:
  - status: 200
    url: https://conversioninsights.com
  reason: not-a-software-company
  state: none
created: '2026-10-10'
description: Conversion Insights is a strategic AI advisory firm that helps businesses accelerate growth through digital customer acquisition and real‑time intelligence. Their platform combines AI‑driven paid media, conversion optimization, data integration, CRM, and content strategies to fill marketing pipelines, while offering dashboards, anomaly detection, and actionable alerts that turn data into immediate business decisions.
image: https://www.conversioninsights.com/og-image.png
layout: provider
modified: '2026-10-10'
name: Convertinsights
nav: Providers
network: true
overview: Convertinsights is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Advisory, Marketing, and Analytics.
random_paper: 2
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.59
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.6
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/convertinsights/convertinsights-2026-11-03T125236.png
security:
- kind: domain-security
  name: Convertinsights Domain Security
  slug: convertinsights-domain-security
  summary_line: TLSv1.3 · HSTS
slug: convertinsights
tags:
- Company
- Artificial Intelligence
- Advisory
- Marketing
- Analytics
- Conversion
website: https://conversioninsights.com
---
