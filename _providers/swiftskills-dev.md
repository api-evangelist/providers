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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public MCP streaming endpoint for SwiftSkills AI agent skills.
  name: SwiftSkills MCP
  slug: swiftskills-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/swiftskills-dev/llms/swiftskills-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swiftskills-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/swiftskills-dev/mcp/swiftskills-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/swiftskills-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/swiftskills-dev/well-known/swiftskills-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swiftskills-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/swiftskills-dev/hosts/swiftskills-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swiftskills-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/swiftskills-dev/vendors/swiftskills-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/swiftskills-dev-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swiftskills.dev/privacy
- group: auth
  href: https://artifacts.apis.io/swiftskills-dev/security/swiftskills-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swiftskills-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swiftskills.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://swiftskills.dev/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://swiftskills.dev/new
- group: other
  title: ''
  type: Image
  url: https://swiftskills.dev/opengraph-image?9348d17c66563db9
- group: other
  href: https://artifacts.apis.io/swiftskills-dev/privacy/swiftskills-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/swiftskills-dev-privacy-policy.yml
created: '2026-10-31'
description: SwiftSkills provides a curated directory of AI agent skills, MCP servers, and development rules tailored for iOS, Swift, and SwiftUI developers. The platform catalogs 137 AI-powered agent skills that help automate coding, testing, and App Store Connect workflows, offering guides and resources for integrating AI agents into Apple development pipelines.
image: https://swiftskills.dev/opengraph-image?9348d17c66563db9
layout: provider
mcp_servers:
- description: Remote MCP server at swiftskills.dev.
  name: swiftskills-dev MCP Server
  slug: swiftskills-dev-mcp-yml
modified: '2026-10-31'
name: swiftskills-dev
nav: Providers
network: true
overview: 'swiftskills-dev is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Apple, iOS, Swift, and Development.


  swiftskills-dev''s developer surface includes documentation, getting-started guide, and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 14.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.8
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/swiftskills-dev/swiftskills-dev-2026-11-03T144200.png
security:
- kind: domain-security
  name: swiftskills-dev Domain Security
  slug: swiftskills-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swiftskills-dev
tags:
- Artificial Intelligence
- Apple
- iOS
- Swift
- Development
website: https://swiftskills.dev/
---
