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
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mascotlab-io/llms/mascotlab-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mascotlab-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/mascotlab-io/mcp/mascotlab-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mascotlab-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mascotlab-io/well-known/mascotlab-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mascotlab-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mascotlab-io/hosts/mascotlab-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mascotlab-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/mascotlab-io/vendors/mascotlab-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mascotlab-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mascotlab-io/security/mascotlab-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mascotlab-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mascotlab.io/
- group: other
  title: ''
  type: SignIn
  url: https://mascotlab.io/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mascotlab.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mascotlab.io/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://mascotlab.io/mcp
  - status: 200
    url: https://mascotlab.io/
  reason: partner-login
  state: gated
created: '2026-11-18'
description: MascotLab provides AI‑generated mascot characters for applications, allowing developers to describe a character, lock its design, and export it for use across screens. Users can generate poses, animations, and customize props, integrating the mascot into apps via simple prompts. The platform offers a free tier with unlimited mascots, paid plans for advanced features, and integrates with tools like Claude, Code, and Cursor. It emphasizes privacy, collecting only necessary account information and generated content, without building hidden profiles.
image: https://mascotlab.io/opengraph-image.png?opengraph-image.00wi17o57dbxw.png
layout: provider
mcp_servers:
- description: Remote MCP server at mascotlab.io requiring OAuth.
  name: MascotLab MCP Server
  slug: mascotlab-io-mcp-yml
modified: '2026-11-18'
name: MascotLab
nav: Providers
network: true
overview: MascotLab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Mascot, Design, Graphics, and Automation.
random_paper: 11
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 9.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.0
  coverage:
    artifact_dirs: 9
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
  previous_composite: 8.0
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/mascotlab-io/mascotlab-io-2026-12-08T230247.png
security:
- kind: domain-security
  name: MascotLab Domain Security
  slug: mascotlab-io-domain-security
  summary_line: TLSv1.3
slug: mascotlab-io
tags:
- Artificial Intelligence
- Mascot
- Design
- Graphics
- Automation
website: https://mascotlab.io/
---
