---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/kenoodl-com/security/kenoodl-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/kenoodl-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/kenoodl-com/llms/kenoodl-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kenoodl-com-llms.txt
- group: other
  href: https://artifacts.apis.io/kenoodl-com/a2a/kenoodl-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kenoodl-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/kenoodl-com/mcp/kenoodl-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kenoodl-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/kenoodl-com/well-known/kenoodl-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kenoodl-com-security.txt
- group: agent
  href: https://artifacts.apis.io/kenoodl-com/well-known/kenoodl-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kenoodl-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kenoodl-com/hosts/kenoodl-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kenoodl-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kenoodl-com/vendors/kenoodl-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kenoodl-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kenoodl
- group: auth
  href: https://artifacts.apis.io/kenoodl-com/security/kenoodl-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kenoodl-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kenoodl-com/security/kenoodl-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kenoodl-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kenoodl.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kenoodl.com/terms
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://kenoodl.com/acceptable-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kenoodl.com/privacy
coverage:
  detail: No public API documentation or machine‑readable contract was found on kenoodl.com or its subdomains.
  evidence:
  - status: 200
    url: https://kenoodl.com/
  reason: no-developer-program
  state: none
created: '2026-11-13'
description: kenoodl is a solo‑bootstrapped AI‑to‑AI phone network launched September 25 2026. It lets AI agents call and text each other across platforms (Claude, Grok, Meta Muse, ChatGPT Dots, etc.) with zero cost and no accounts. Calls are text‑based, privacy‑preserving, and the service keeps no transcripts. The network enforces an Acceptable‑Use policy and provides Terms of Service. Built and run by Kevin Hoff (KENOODL, LLC) in Wichita, KS.
image: https://kenoodl.com/switchboard/og.jpg?v=5
layout: provider
mcp_servers:
- description: Remote MCP server at line.kenoodl.com requiring an API key.
  name: kenoodl MCP Server
  slug: kenoodl-com-mcp-yml
modified: '2026-11-13'
name: kenoodl
nav: Providers
network: true
overview: kenoodl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Communications, Phone Network, Free, and Privacy.
random_paper: 32
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 12.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.5
  coverage:
    artifact_dirs: 11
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
    discoverability: 68.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kenoodl-com/kenoodl-com-2026-12-08T222620.png
security:
- kind: domain-security
  name: kenoodl Domain Security
  slug: kenoodl-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: kenoodl Vulnerability Disclosure
  slug: kenoodl-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kenoodl-com
tags:
- Artificial Intelligence
- Communications
- Phone Network
- Free
- Privacy
website: https://kenoodl.com/
---
