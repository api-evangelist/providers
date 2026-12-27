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
  href: https://artifacts.apis.io/writespace-io/hosts/writespace-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/writespace-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/writespace-io/vendors/writespace-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/writespace-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/writespace-io/security/writespace-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/writespace-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://writespace.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://writespace.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.writespace.io/signup
- group: operate
  title: ''
  type: Support
  url: https://writespace.io/connect.html
coverage:
  checked: '2026-11-28'
  detail: MCP endpoint at https://app.writespace.io/mcp returns 401 Unauthorized, indicating the API is behind authentication.
  evidence:
  - status: 401
    url: https://app.writespace.io/mcp
  reason: auth-required
  state: gated
created: '2026-11-28'
description: Writespace provides a real‑time collaborative document editor designed for both humans and AI agents. It offers a built‑in Model Context Protocol (MCP) server that lets large language models like Claude, ChatGPT, Gemini, and Cursor read, write, organise, and search documents alongside users. Features include live markdown editing, versioned storage, full‑text search, AI‑driven tool integration, and secure personal access tokens. The platform supports shared workspaces, multi‑agent collaboration, and a suite of tools for creating, editing, and managing knowledge bases, making it a versatile knowledge‑management solution for teams and AI‑augmented workflows.
image: https://writespace.io/og-image.svg
layout: provider
modified: '2026-11-28'
name: Writespace
nav: Providers
network: true
overview: 'Writespace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Collaboration, Artificial Intelligence, Real-Time, Document Editing, and Knowledge Management.


  Writespace''s developer surface includes pricing, signup flow, support, and 4 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 7.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.35
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.3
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
security:
- kind: domain-security
  name: Writespace Domain Security
  slug: writespace-io-domain-security
  summary_line: TLSv1.3
slug: writespace-io
tags:
- Collaboration
- Artificial Intelligence
- Real-Time
- Document Editing
- Knowledge Management
website: https://writespace.io/
---
