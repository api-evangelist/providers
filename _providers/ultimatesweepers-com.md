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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ultimatesweepers-com/llms/ultimatesweepers-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ultimatesweepers-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ultimatesweepers-com/mcp/ultimatesweepers-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ultimatesweepers-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/ultimatesweepers-com/hosts/ultimatesweepers-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ultimatesweepers-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ultimatesweepers-com/vendors/ultimatesweepers-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ultimatesweepers-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://ultimatesweepers.com/login
- group: auth
  href: https://artifacts.apis.io/ultimatesweepers-com/security/ultimatesweepers-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ultimatesweepers-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ultimatesweepers.com/
- group: company
  title: ''
  type: About
  url: https://ultimatesweepers.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ultimatesweepers.com/privacy
- group: commercial
  title: ''
  type: Legal
  url: https://ultimatesweepers.com/legal
- group: operate
  title: ''
  type: Support
  url: https://ultimatesweepers.com/support
coverage:
  checked: '2026-11-27'
  detail: Ultimate Sweepers provides a sweepstakes directory without a public API surface.
  evidence:
  - status: 200
    url: https://ultimatesweepers.com/
  reason: not-a-software-company
  state: none
created: '2026-11-27'
description: Ultimate Sweepers operates a free sweepstakes directory, aggregating thousands of giveaways and contests from sponsors worldwide. The platform provides users with a centralized hub to discover, track, and enter sweepstakes without needing to search individual sponsor sites. It emphasizes user privacy, does not sell email data, and offers a Chrome Sidekick extension to streamline entry management.
layout: provider
mcp_servers:
- description: Remote MCP server at ultimatesweepers.com.
  name: Ultimate Sweepers MCP Server
  slug: ultimatesweepers-com-mcp-yml
modified: '2026-11-27'
name: Ultimate Sweepers
nav: Providers
network: true
overview: 'Ultimate Sweepers is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Sweepstakes, Directory, Free, Privacy, and Chrome Extension.


  Ultimate Sweepers'' developer surface includes legal docs, support, and 9 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 10.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ultimate Sweepers Domain Security
  slug: ultimatesweepers-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ultimatesweepers-com
tags:
- Sweepstakes
- Directory
- Free
- Privacy
- Chrome Extension
website: https://ultimatesweepers.com/
---
