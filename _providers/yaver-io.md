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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/yaver-io/llms/yaver-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yaver-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/yaver-io/mcp/yaver-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/yaver-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/yaver-io/well-known/yaver-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yaver-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/yaver-io/hosts/yaver-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/yaver-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/yaver-io/vendors/yaver-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/yaver-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yaver.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yaver.io/privacy
- group: auth
  href: https://artifacts.apis.io/yaver-io/security/yaver-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yaver-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yaver.io/
coverage:
  checked: '2026-12-25'
  detail: No public API documentation or machine‑readable contract was found; only a harvestable MCP endpoint returned JSON.
  evidence:
  - status: 200
    url: https://yaver.io/api/mcp
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Yaver provides a solution that lets you view and control your PC from your phone. With Yaver, you can see your computer’s screen, use its keyboard and mouse, and even operate it in the BIOS or when the system won’t boot. This remote desktop capability works over a secure connection, enabling productivity on the go and troubleshooting without physical access. The service is designed for both personal and professional use, offering a convenient way to manage tasks, access files, and provide support remotely from any mobile device.
image: https://yaver.io/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at yaver.io.
  name: Yaver MCP Server
  slug: yaver-io-mcp-yml
modified: '2026-12-24'
name: Yaver
nav: Providers
network: true
overview: Yaver is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Remote Desktop, Mobile Control, PC Management, and Productivity.
random_paper: 12
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.57
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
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
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Yaver Domain Security
  slug: yaver-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yaver-io
tags:
- Company
- Remote Desktop
- Mobile Control
- PC Management
- Productivity
website: https://yaver.io/
---
