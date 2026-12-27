---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/inspomcp-dev/plans/inspomcp-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inspomcp-dev-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/inspomcp-dev/hosts/inspomcp-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inspomcp-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/inspomcp-dev/vendors/inspomcp-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inspomcp-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/inspomcp-dev/security/inspomcp-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inspomcp-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inspomcp.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://inspomcp.dev/components
- group: docs
  title: ''
  type: APIReference
  url: https://inspomcp.dev/api/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://inspomcp.dev/components/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nutlope/inspo
coverage:
  checked: '2026-11-12'
  detail: The provider only offers an MCP JSON‑RPC endpoint with no public OpenAPI or other machine‑readable contract.
  evidence:
  - status: 405
    url: https://inspomcp.dev/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Inspo is an open‑source archive of 832 real production websites, curated for design inspiration and machine‑readable component extraction. Operated by Together AI, it offers a free MCP endpoint, component library, and design system data, all hosted on Vercel with a MIT license.
image: https://inspomcp.dev/opengraph-image.png?opengraph-image.0zquvc8g5wnia.png
layout: provider
modified: '2026-11-12'
name: Together AI
nav: Providers
network: true
overview: 'Together AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Design, Archives, Open Source, Artificial Intelligence, and MCP.


  Together AI''s developer surface includes documentation, API reference, pricing, and 6 more developer resources.'
plans:
- name: Together AI Plans Pricing
  plan_count: 4
  slug: inspomcp-dev-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 14.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.85
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 12.8
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/inspomcp-dev/inspomcp-dev-2026-12-08T220753.png
security:
- kind: domain-security
  name: Together AI Domain Security
  slug: inspomcp-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: inspomcp-dev
tags:
- Design
- Archives
- Open Source
- Artificial Intelligence
- MCP
website: https://inspomcp.dev/
---
