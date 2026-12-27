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
  href: https://artifacts.apis.io/airtrunk/hosts/airtrunk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/airtrunk-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://airtrunk.com/policies-reports/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://airtrunk.com/policies-reports/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://airtrunk.com/news/
- group: auth
  href: https://artifacts.apis.io/airtrunk/security/airtrunk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airtrunk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://airtrunk.com
coverage:
  checked: '2026-12-08'
  detail: AirTrunk provides hyperscale data centre services and does not expose a public API.
  evidence:
  - status: 200
    url: https://airtrunk.com
  reason: not-a-software-company
  state: none
created: '2026-12-07'
description: AirTrunk Operating Pty Ltd provides hyperscale data centre services across the Asia‑Pacific region, delivering secure, high‑performance infrastructure for cloud and enterprise workloads. The company designs, builds and operates large‑scale facilities that enable customers to scale their digital operations with reliability, sustainability and low latency. AirTrunk’s portfolio includes purpose‑built data centres in Australia, Japan and Singapore, offering flexible power, cooling and connectivity options to support a wide range of applications from cloud providers to large enterprises.
image: https://airtrunk.com/wp-content/uploads/2023/04/airtrunk-og.jpg
layout: provider
modified: '2026-12-07'
name: Airtrunk
nav: Providers
network: true
overview: Airtrunk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Centre, Cloud Infrastructure, Hyperscale, and Asia Pacific.
random_paper: 0
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.74
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 7.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Airtrunk Domain Security
  slug: airtrunk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: airtrunk
tags:
- Company
- Data Centre
- Cloud Infrastructure
- Hyperscale
- Asia Pacific
website: https://airtrunk.com
---
