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
    agent_skills: platform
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
    markdown_negotiation: true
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
  score: 1.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Verascient platform
  name: Verascient API
  slug: verascient-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/verascient/llms/verascient-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verascient-llms.txt
- group: other
  href: https://artifacts.apis.io/verascient/hosts/verascient-hosts.yml
  title: ''
  type: Hosts
  url: hosts/verascient-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/verascient
- group: auth
  href: https://artifacts.apis.io/verascient/security/verascient-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verascient-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verascient.com/
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.verascient.com/openapi.json
  - status: 404
    url: https://verascient.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Verascient provides an operating system for AI‑native companies, connecting emails, meetings, customer records, documents and projects into a knowledge graph. It learns workflows, enables AI agents to collaborate, and offers answers that trace back to source data, improving decision‑making across the enterprise.
image: https://verascient.com/images/logo.webp
layout: provider
modified: '2026-10-29'
name: Verascient
nav: Providers
network: true
overview: Verascient is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Operating System, Knowledge Graph, and Enterprise.
random_paper: 36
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
    base: 7.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.1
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
screenshot: https://apis.io/screenshots/verascient/verascient-2026-11-03T145706.png
security:
- kind: domain-security
  name: Verascient Domain Security
  slug: verascient-domain-security
  summary_line: TLSv1.3 · DMARC
slug: verascient
tags:
- Company
- Artificial Intelligence
- Operating System
- Knowledge Graph
- Enterprise
website: https://verascient.com/
---
