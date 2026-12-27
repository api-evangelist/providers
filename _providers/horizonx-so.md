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
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/horizonx-so/security/horizonx-so-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/horizonx-so-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/horizonx-so/llms/horizonx-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/horizonx-so-llms.txt
- group: agent
  href: https://artifacts.apis.io/horizonx-so/mcp/horizonx-so-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/horizonx-so-mcp.yml
- group: auth
  href: https://artifacts.apis.io/horizonx-so/well-known/horizonx-so-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/horizonx-so-security.txt
- group: agent
  href: https://artifacts.apis.io/horizonx-so/well-known/horizonx-so-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/horizonx-so-well-known.yml
- group: other
  href: https://artifacts.apis.io/horizonx-so/hosts/horizonx-so-hosts.yml
  title: ''
  type: Hosts
  url: hosts/horizonx-so-hosts.yml
- group: other
  href: https://artifacts.apis.io/horizonx-so/vendors/horizonx-so-vendors.yml
  title: ''
  type: Vendors
  url: vendors/horizonx-so-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://horizonx.so/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://horizonx.so/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://horizonx.so/press
- group: start
  title: ''
  type: Login
  url: https://horizonx.so/login
- group: auth
  href: https://artifacts.apis.io/horizonx-so/security/horizonx-so-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/horizonx-so-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/horizonx-so/security/horizonx-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/horizonx-so-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://horizonx.so/
coverage:
  checked: '2026-11-11'
  detail: Provider's website is open but documentation is JavaScript‑rendered with no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://horizonx.so/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: HorizonX provides a premium UI component library for the vibecoding era, offering production‑ready React and Tailwind components, Figma templates, UI kits, CC0 3D models, sounds, open‑source icon sets, textures, shaders and device mockups for designers and developers. The platform also hosts a community around interactive visual assets and code snippets, aiming to accelerate front‑end development and creative workflows.
image: https://horizonx.so/static/media/og-default-v6.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at horizonx.so.
  name: HorizonX MCP Server
  slug: horizonx-so-mcp-yml
modified: '2026-11-11'
name: HorizonX
nav: Providers
network: true
overview: 'HorizonX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include UI, React, Tailwind, Figma, and 3D.


  HorizonX''s developer surface includes support and 13 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    base: 13.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.45
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 70.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/horizonx-so/horizonx-so-2026-12-08T215048.png
security:
- kind: domain-security
  name: HorizonX Domain Security
  slug: horizonx-so-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HorizonX Vulnerability Disclosure
  slug: horizonx-so-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: horizonx-so
tags:
- UI
- React
- Tailwind
- Figma
- 3D
- Design
website: https://horizonx.so/
---
