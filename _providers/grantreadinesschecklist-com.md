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
  score: 0.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public decision-support API for The Grant Readiness Checklist.
  name: Grant Readiness Checklist API
  slug: grant-readiness-checklist-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/grantreadinesschecklist-com/conformance/grantreadinesschecklist-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grantreadinesschecklist-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/grantreadinesschecklist-com/mcp/grantreadinesschecklist-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/grantreadinesschecklist-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/grantreadinesschecklist-com/mcp/grantreadinesschecklist-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/grantreadinesschecklist-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/grantreadinesschecklist-com/hosts/grantreadinesschecklist-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grantreadinesschecklist-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/grantreadinesschecklist-com/vendors/grantreadinesschecklist-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grantreadinesschecklist-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://grantreadinesschecklist.com/login
- group: auth
  href: https://artifacts.apis.io/grantreadinesschecklist-com/security/grantreadinesschecklist-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grantreadinesschecklist-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grantreadinesschecklist.com/
- group: docs
  title: ''
  type: Documentation
  url: https://grantreadinesschecklist.com/resources
- group: operate
  title: ''
  type: Support
  url: https://grantreadinesschecklist.com/decision-tools
created: '2026-11-10'
description: The Grant Readiness Checklist is a service of The Document Pro, offering nonprofit organizations a free, no‑account tool to assess their grant readiness. It guides users through 36 questions covering governance, tax, financials, program planning, and policies, helping them identify missing documents and steps before applying for funding. Operated by Gitta Williams in Riverside, California, the platform provides resources, expert guidance, and free consultations to support California nonprofits.
image: https://grantreadinesschecklist.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at grantreadinesschecklist.com.
  name: The Grant Readiness Checklist MCP Server
  slug: grantreadinesschecklist-com-mcp-yml
modified: '2026-11-10'
name: The Grant Readiness Checklist
nav: Providers
network: true
overview: 'The Grant Readiness Checklist is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Non-Profit, Grant, Assessment, California, and Document Pro.


  The Grant Readiness Checklist''s developer surface includes documentation, support, and 8 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    base: 12.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.72
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 68.3
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grantreadinesschecklist-com/grantreadinesschecklist-com-2026-12-08T213122.png
security:
- kind: domain-security
  name: The Grant Readiness Checklist Domain Security
  slug: grantreadinesschecklist-com-domain-security
  summary_line: TLSv1.3
slug: grantreadinesschecklist-com
tags:
- Non-Profit
- Grant
- Assessment
- California
- Document Pro
website: https://grantreadinesschecklist.com/
---
