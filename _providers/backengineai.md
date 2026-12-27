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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: BackEngine provides a secure context layer for enterprise AI, enabling organizations to safely integrate and manage AI workloads across teams.
  name: BackEngine API
  slug: backengine-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/backengineai/llms/backengineai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/backengineai-llms.txt
- group: other
  href: https://artifacts.apis.io/backengineai/vendors/backengineai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/backengineai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://backengine.com/
- group: agent
  href: https://artifacts.apis.io/backengineai/well-known/backengineai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/backengineai-well-known.yml
- group: other
  href: https://artifacts.apis.io/backengineai/hosts/backengineai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/backengineai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/backengineai/security/backengineai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/backengineai-domain-security.yml
coverage:
  checked: '2026-11-29'
  detail: Documentation pages return JavaScript shells with no machine-readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://backengine.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: BackEngine provides a secure context layer for enterprise AI, enabling organizations to safely integrate and manage AI workloads across teams. The platform offers visibility into AI usage, tools to monitor performance, and controls to protect data privacy and compliance. It includes features such as AI intelligence dashboards, secure data pipelines, and a trust center for governance. BackEngine aims to reduce risk while accelerating AI-driven business outcomes.
layout: provider
modified: '2026-11-29'
name: BackEngine
nav: Providers
network: true
overview: BackEngine is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Enterprise, Security, Privacy, and Platform.
plans:
- name: BackEngine Plans Pricing
  plan_count: 0
  slug: backengineai-plans-pricing
random_paper: 33
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 6.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.05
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
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 5.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BackEngine Domain Security
  slug: backengineai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: backengineai
tags:
- Artificial Intelligence
- Enterprise
- Security
- Privacy
- Platform
website: https://backengine.com/
---
