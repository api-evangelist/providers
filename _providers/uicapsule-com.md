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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 6.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/uicapsule-com/llms/uicapsule-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uicapsule-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/uicapsule-com/mcp/uicapsule-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/uicapsule-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/uicapsule-com/hosts/uicapsule-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uicapsule-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/uicapsule-com/vendors/uicapsule-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uicapsule-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uicapsule.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uicapsule.com/privacy
- group: auth
  href: https://artifacts.apis.io/uicapsule-com/security/uicapsule-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uicapsule-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uicapsule.com/
coverage:
  checked: '2026-11-27'
  detail: UICapsule provides a UI component gallery without a public API surface.
  evidence:
  - status: 200
    url: https://uicapsule.com/
  reason: not-a-software-company
  state: none
created: '2026-11-27'
description: UICapsule is a curated gallery of interactive React components that spark joy, offering a shadcn‑registry style collection of motion‑rich UI elements. Each component is live‑rendered, MIT‑licensed, and can be added to projects via a simple npx command pulling JSON definitions from the site. The platform provides an index, detailed previews, and source code on GitHub, targeting designers and developers seeking dynamic, hardware‑gesture‑inspired interactions without a hosted service or SDK.
image: https://d24l2zb4cwkekfpl.public.blob.vercel-storage.com/og/og.20261124.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.uicapsule.com.
  name: UICapsule MCP Server
  slug: uicapsule-com-mcp-yml
modified: '2026-11-27'
name: UICapsule
nav: Providers
network: true
overview: UICapsule is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include UI, React, Components, Open Source, and Design.
random_paper: 15
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.41
  coverage:
    artifact_dirs: 7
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
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UICapsule Domain Security
  slug: uicapsule-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: uicapsule-com
tags:
- UI
- React
- Components
- Open Source
- Design
website: https://uicapsule.com/
---
