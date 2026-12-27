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
api_count: 1
apis:
- description: API for Track & Blade marketplace listings and guides. Documentation is available at the Guides page. No public machine‑readable contract was found.
  name: Track & Blade API
  slug: track-blade-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/trackandblade-com/llms/trackandblade-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trackandblade-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/trackandblade-com/mcp/trackandblade-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trackandblade-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/trackandblade-com/hosts/trackandblade-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trackandblade-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trackandblade-com/vendors/trackandblade-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trackandblade-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/trackandblade-com/security/trackandblade-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trackandblade-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trackandblade.com/
- group: company
  title: ''
  type: About
  url: https://trackandblade.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trackandblade.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trackandblade.com/terms-of-service
- group: docs
  title: ''
  type: Documentation
  url: https://trackandblade.com/guides
created: '2026-11-26'
description: Track & Blade is a marketplace for used construction equipment, offering direct sales of excavators, compact track loaders, motor graders, crawler dozers, wheel loaders, articulated dump trucks, and more across Oklahoma locations. The site provides listings with hours of use, asking prices, and contact options via phone, email, or SMS, and includes guides, privacy policy, and terms of service for users.
layout: provider
mcp_servers:
- description: Remote MCP server at trackandblade.com.
  name: Track & Blade MCP Server
  slug: trackandblade-com-mcp-yml
modified: '2026-11-26'
name: Track & Blade
nav: Providers
network: true
overview: 'Track & Blade is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Used Equipment, Construction, Oklahoma, and Sales.


  Track & Blade''s developer surface includes documentation and 9 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 11.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.11
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Track & Blade Domain Security
  slug: trackandblade-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trackandblade-com
tags:
- Marketplace
- Used Equipment
- Construction
- Oklahoma
- Sales
website: https://trackandblade.com/
---
