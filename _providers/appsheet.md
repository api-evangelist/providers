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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AppSheet provides a no‑code platform; public API specifications were not found.
  name: AppSheet API
  slug: appsheet-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/appsheet/plans/appsheet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appsheet-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/appsheet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/appsheet/hosts/appsheet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/appsheet-hosts.yml
- group: auth
  href: https://artifacts.apis.io/appsheet/security/appsheet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appsheet-domain-security.yml
coverage:
  checked: '2026-11-29'
  detail: Public documentation page exists but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://about.appsheet.com/home/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: Google AppSheet is a no‑code development platform that enables users to build powerful mobile and web applications directly from data sources such as Google Sheets, Excel, and databases. It offers a visual editor, automation workflows, and integration with Google Workspace, allowing teams to create, share, and manage apps without writing code. AppSheet is part of Google Cloud and provides enterprise features like security, governance, and scalability for business workflows.
layout: provider
modified: '2026-11-29'
name: Google AppSheet
nav: Providers
network: true
overview: Google AppSheet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
plans:
- name: Google AppSheet Plans Pricing
  plan_count: 0
  slug: appsheet-plans-pricing
random_paper: 18
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 5.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.12
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 4.1
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Google AppSheet Domain Security
  slug: appsheet-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: appsheet
tags:
- Company
---
