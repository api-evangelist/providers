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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://idler.ai/security
- group: other
  href: https://artifacts.apis.io/idler/hosts/idler-hosts.yml
  title: ''
  type: Hosts
  url: hosts/idler-hosts.yml
- group: other
  href: https://artifacts.apis.io/idler/vendors/idler-vendors.yml
  title: ''
  type: Vendors
  url: vendors/idler-vendors.yml
- group: auth
  href: https://artifacts.apis.io/idler/security/idler-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/idler-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/idler/security/idler-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/idler-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://idler.ai/
coverage:
  checked: '2026-12-17'
  detail: Home page returns a JavaScript shell with no machine‑readable documentation.
  evidence:
  - status: 200
    url: https://idler.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: idler is a frontier coding company focused on economically valuable workflows and bespoke evaluations. It builds reinforcement learning environments from real production data, pushing the frontier of model development. The site mentions bespoke evaluations, RL environments, and a focus on valuable workflows, indicating a specialization in AI-driven development platforms.
image: https://idler.ai/landing/og-image.png
layout: provider
modified: '2026-12-17'
name: idler
nav: Providers
network: true
overview: idler is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Reinforcement Learning, Workflow Automation, and Bespoke-Evaluations.
random_paper: 8
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.15
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: idler Domain Security
  slug: idler-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: idler Trust Center
  slug: idler-trust-center
  summary_line: SOC 2
slug: idler
tags:
- Company
- Artificial Intelligence
- Reinforcement Learning
- Workflow Automation
- Bespoke-Evaluations
website: https://idler.ai/
---
