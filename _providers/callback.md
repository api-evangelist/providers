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
- description: Callback API documented at https://getcallback.ai with no machine‑readable spec discovered.
  name: Callback API
  slug: callback-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/callback/hosts/callback-hosts.yml
  title: ''
  type: Hosts
  url: hosts/callback-hosts.yml
- group: other
  href: https://artifacts.apis.io/callback/vendors/callback-vendors.yml
  title: ''
  type: Vendors
  url: vendors/callback-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.getcallback.ai/
- group: auth
  href: https://artifacts.apis.io/callback/security/callback-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/callback-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getcallback.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getcallback.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getcallback.ai/privacy
coverage:
  checked: '2026-12-13'
  detail: Provider documentation at https://getcallback.ai contains no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://trust.getcallback.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Callback provides effortless process orchestration for operators, enabling enterprises to model, execute, and monitor complex real‑world workflows. Their platform offers a low‑code interface, robust integrations, and scalable execution engine, helping teams automate tasks across cloud and on‑prem environments. Founded in 2022 and backed by Y‑Combinator, Callback serves customers in finance, logistics, and technology sectors, emphasizing reliability, security, and rapid iteration.
image: https://getcallback.ai/resources/og-image-system-of-record.png
layout: provider
modified: '2026-12-13'
name: Callback
nav: Providers
network: true
overview: Callback is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automation, Workflows, Integration, and Low-Code.
random_paper: 13
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    base: 10.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.35
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 10.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Callback Domain Security
  slug: callback-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: callback
tags:
- Company
- Automation
- Workflows
- Integration
- Low-Code
- Software-as-a-Service
website: https://getcallback.ai
---
