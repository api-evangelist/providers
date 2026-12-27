---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Letter Pilot MCP provides an API for sending letters and managing mailings, documented at the MCP page.
  name: Letter Pilot MCP API
  slug: letter-pilot-mcp-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/theletterpilot-com/plans/theletterpilot-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/theletterpilot-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/theletterpilot-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/theletterpilot-com/mcp/theletterpilot-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/theletterpilot-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/theletterpilot-com/mcp/theletterpilot-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/theletterpilot-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/theletterpilot-com/well-known/theletterpilot-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theletterpilot-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/theletterpilot-com/hosts/theletterpilot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theletterpilot-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theletterpilot.com/terms
- group: auth
  title: ''
  type: Security
  url: https://theletterpilot.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theletterpilot.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://theletterpilot.com/pricing
- group: start
  title: ''
  type: Login
  url: https://theletterpilot.com/login
- group: auth
  href: https://artifacts.apis.io/theletterpilot-com/security/theletterpilot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theletterpilot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theletterpilot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://theletterpilot.com/mcp
coverage:
  checked: '2026-12-02'
  detail: The MCP endpoint requires JSON-RPC POST, and no OpenAPI or other machine-readable spec is published.
  evidence:
  - status: 200
    url: https://theletterpilot.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: The Letter Pilot provides an online service that lets users upload letters or documents, have them printed, stamped, and mailed through the United States Postal Service. Users can choose Quick Send for one‑off mailings without an account or Mail Manager for recurring mailings with saved addresses and history. Pricing starts at $4.99 plus postage, and the platform supports certified mail, multiple recipients, and secure handling of uploaded files.
image: https://theletterpilot.com/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at theletterpilot.com.
  name: The Letter Pilot MCP MCP Server
  slug: theletterpilot-com-mcp-yml
modified: '2026-12-02'
name: The Letter Pilot MCP
nav: Providers
network: true
overview: 'The Letter Pilot MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mail, Printing, USPS, and Online Service.


  The Letter Pilot MCP''s developer surface includes pricing, documentation, and 12 more developer resources.'
plans:
- name: The Letter Pilot MCP Plans Pricing
  plan_count: 13
  slug: theletterpilot-com-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 22.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.37
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 60.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.4
  provenance:
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Letter Pilot MCP Domain Security
  slug: theletterpilot-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: theletterpilot-com
tags:
- Company
- Mail
- Printing
- USPS
- Online Service
website: https://theletterpilot.com/
---
