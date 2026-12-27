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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://robopartpicker.com/api
  baseurl_source: declared
  description: The Boms API from RoboPartPicker — 1 operation(s) for boms.
  name: RoboPartPicker Boms API
  slug: robopartpicker-com-boms-api
- baseURL: https://robopartpicker.com/api
  baseurl_source: declared
  description: The Components API from RoboPartPicker — 1 operation(s) for components.
  name: RoboPartPicker Components API
  slug: robopartpicker-com-components-api
- baseURL: https://robopartpicker.com/api
  baseurl_source: declared
  description: The Health API from RoboPartPicker — 1 operation(s) for health.
  name: RoboPartPicker Health API
  slug: robopartpicker-com-health-api
- baseURL: https://robopartpicker.com/api
  baseurl_source: declared
  description: The Marketplace API from RoboPartPicker — 1 operation(s) for marketplace.
  name: RoboPartPicker Marketplace API
  slug: robopartpicker-com-marketplace-api
- baseURL: https://robopartpicker.com/api
  baseurl_source: declared
  description: The Projects API from RoboPartPicker — 1 operation(s) for projects.
  name: RoboPartPicker Projects API
  slug: robopartpicker-com-projects-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/robopartpicker-com/llms/robopartpicker-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/robopartpicker-com-llms.txt
- group: other
  href: https://artifacts.apis.io/robopartpicker-com/a2a/robopartpicker-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/robopartpicker-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/robopartpicker-com/mcp/robopartpicker-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/robopartpicker-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/robopartpicker-com/well-known/robopartpicker-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/robopartpicker-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/robopartpicker-com/hosts/robopartpicker-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/robopartpicker-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/robopartpicker-com/vendors/robopartpicker-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/robopartpicker-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://robopartpicker.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://robopartpicker.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/brainbook0/robopartpicker/blob/master/docs/mcp.md
- group: docs
  title: ''
  type: APIReference
  url: https://robopartpicker.com/developers
- group: auth
  href: https://artifacts.apis.io/robopartpicker-com/security/robopartpicker-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/robopartpicker-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://robopartpicker.com/
created: '2026-11-23'
description: RoboPartPicker is a platform that aggregates source‑linked robotics projects, extracts and compiles their bills of materials, compares parts and suppliers, and helps users plan reproducible robot builds. It provides a searchable catalog of thousands of projects, detailed component data, pricing indexes, and community tools for building real robots from proven designs.
image: https://robopartpicker.com/robopartpicker-social.png
layout: provider
mcp_servers:
- description: Remote MCP server at robopartpicker.com.
  name: RoboPartPicker MCP Server
  slug: robopartpicker-com-mcp-yml
modified: '2026-11-23'
name: RoboPartPicker
nav: Providers
network: true
overview: 'RoboPartPicker publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Boms API, Components API, Health API, and 2 more. Tagged areas include Robotics, Bills of Materials, Component Catalog, Sourcing Guides, and Open Source.


  RoboPartPicker''s developer surface includes documentation, API reference, and 10 more developer resources.'
random_paper: 35
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 30.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.57
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 63.0
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 0.0
    contract_quality: 46.7
    developer_ergonomics: 16.3
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.6
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: RoboPartPicker Domain Security
  slug: robopartpicker-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: robopartpicker-com
tags:
- Robotics
- Bills of Materials
- Component Catalog
- Sourcing Guides
- Open Source
website: https://robopartpicker.com/
---
