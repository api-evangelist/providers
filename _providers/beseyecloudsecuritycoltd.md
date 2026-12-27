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
  href: https://artifacts.apis.io/beseyecloudsecuritycoltd/hosts/beseyecloudsecuritycoltd-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beseyecloudsecuritycoltd-hosts.yml
- group: auth
  href: https://artifacts.apis.io/beseyecloudsecuritycoltd/security/beseyecloudsecuritycoltd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beseyecloudsecuritycoltd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.beseye.com
coverage:
  checked: '2026-09-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the API host (api.beseye.com) after probing common spec endpoints.
  evidence:
  - status: 0
    url: https://api.beseye.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-27'
description: Beseyecloudsecuritycoltd is a cloud security company specializing in advanced threat detection and automated response solutions for enterprise environments. The firm offers a suite of APIs that enable integration of security telemetry, real‑time alerting, and policy enforcement into customers’ existing security operations platforms. Founded to address the growing need for scalable, AI‑driven security automation, Beseyecloudsecuritycoltd serves financial services, healthcare, and technology sectors worldwide.
layout: provider
modified: '2026-09-27'
name: Beseyecloudsecuritycoltd
nav: Providers
network: true
overview: Beseyecloudsecuritycoltd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cloud, and Artificial Intelligence.
random_paper: 34
score:
  band: minimal
  composite: 1.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.46
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  previous_composite: 1.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beseyecloudsecuritycoltd/beseyecloudsecuritycoltd-2026-10-11T101926.png
security:
- kind: domain-security
  name: Beseyecloudsecuritycoltd Domain Security
  slug: beseyecloudsecuritycoltd-domain-security
  summary_line: TLSv1.2
slug: beseyecloudsecuritycoltd
tags:
- Company
- Security
- Cloud
- Artificial Intelligence
website: https://www.beseye.com
---
