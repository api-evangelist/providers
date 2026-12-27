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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/staffinc/security/staffinc-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/staffinc-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/staffinc/mcp/staffinc-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/staffinc-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/staffinc/mcp/staffinc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/staffinc-mcp.yml
- group: auth
  href: https://artifacts.apis.io/staffinc/well-known/staffinc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/staffinc-security.txt
- group: agent
  href: https://artifacts.apis.io/staffinc/well-known/staffinc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/staffinc-well-known.yml
- group: other
  href: https://artifacts.apis.io/staffinc/hosts/staffinc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/staffinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/staffinc/vendors/staffinc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/staffinc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://staffinc.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://staffinc.com/privacy
- group: auth
  href: https://artifacts.apis.io/staffinc/security/staffinc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/staffinc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/staffinc/security/staffinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/staffinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://staffinc.com
coverage:
  checked: '2026-12-22'
  detail: Staffinc's website provides no developer documentation or API endpoints.
  evidence:
  - status: 200
    url: https://staffinc.com
  reason: not-a-software-company
  state: none
created: '2026-12-22'
description: 'Staffinc is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://staffinc.com/media/hero.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at staffinc.com.
  name: Staffinc MCP Server
  slug: staffinc-mcp-yml
modified: '2026-12-22'
name: Staffinc
nav: Providers
network: true
overview: Staffinc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Workforce Solutions, E Corp, VentureOS, and AgentDAO.
random_paper: 6
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 9.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.16
  coverage:
    artifact_dirs: 7
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 45.0
    operational_transparency: 9.5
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
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Staffinc Domain Security
  slug: staffinc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Staffinc Vulnerability Disclosure
  slug: staffinc-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: staffinc
tags:
- Workforce Solutions
- E Corp
- VentureOS
- AgentDAO
website: https://staffinc.com
---
