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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP endpoint providing list of tools
  name: SmartTools MCP
  slug: smarttools-mcp
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/smart-tools-xyz/security/smart-tools-xyz-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/smart-tools-xyz-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/smart-tools-xyz/llms/smart-tools-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smart-tools-xyz-llms.txt
- group: agent
  href: https://artifacts.apis.io/smart-tools-xyz/mcp/smart-tools-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/smart-tools-xyz-mcp.yml
- group: auth
  href: https://artifacts.apis.io/smart-tools-xyz/well-known/smart-tools-xyz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/smart-tools-xyz-security.txt
- group: agent
  href: https://artifacts.apis.io/smart-tools-xyz/well-known/smart-tools-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smart-tools-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/smart-tools-xyz/hosts/smart-tools-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smart-tools-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/smart-tools-xyz/vendors/smart-tools-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smart-tools-xyz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/smart-tools-xyz/security/smart-tools-xyz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/smart-tools-xyz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/smart-tools-xyz/security/smart-tools-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smart-tools-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smart-tools.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://smart-tools.xyz/en/
- group: company
  title: ''
  type: About
  url: https://smart-tools.xyz/en/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smart-tools.xyz/en/privacy
- group: operate
  title: ''
  type: Contact
  url: https://smart-tools.xyz/en/contact
coverage:
  checked: '2026-11-25'
  detail: No machine‑readable API contract (OpenAPI/AsyncAPI/GraphQL) was found; only an MCP endpoint is available.
  evidence:
  - status: 200
    url: https://smart-tools.xyz/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: SmartTools provides 79 free online browser‑based tools such as converters, calculators, image editors and developer utilities. All processing runs locally in the user’s browser, so no data is uploaded to a server. The site is static, ad‑supported, and offers privacy‑focused tools without sign‑up or limits.
image: https://smart-tools.xyz/assets/og/en/index.png
layout: provider
mcp_servers:
- description: Remote MCP server at smart-tools.xyz.
  name: SmartTools MCP Server
  slug: smart-tools-xyz-mcp-yml
modified: '2026-11-24'
name: SmartTools
nav: Providers
network: true
overview: 'SmartTools is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Tools, Browser, Free, Privacy, and Converters.


  SmartTools'' developer surface includes documentation and 13 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 13.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.42
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SmartTools Domain Security
  slug: smart-tools-xyz-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: SmartTools Vulnerability Disclosure
  slug: smart-tools-xyz-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: smart-tools-xyz
tags:
- Tools
- Browser
- Free
- Privacy
- Converters
website: https://smart-tools.xyz/
---
