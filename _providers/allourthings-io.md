---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A local Model Context Protocol server that runs over stdio via npx and reads and writes the user's AllOurThings inventory vault. Its tools search, list, add, update and delete items and manage attachm
  name: AllOurThings MCP Server
  slug: allourthings-mcp-server
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/allourthings-io/plans/allourthings-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/allourthings-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/allourthings-io/cli/allourthings-io-cli.yml
  title: ''
  type: CLI
  url: cli/allourthings-io-cli.yml
- group: design
  href: https://artifacts.apis.io/allourthings-io/conventions/allourthings-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/allourthings-io-conventions.yml
- group: agent
  href: https://artifacts.apis.io/allourthings-io/llms/allourthings-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allourthings-io-llms.txt
- group: other
  href: https://artifacts.apis.io/allourthings-io/a2a/allourthings-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/allourthings-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/allourthings-io/mcp/allourthings-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/allourthings-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/allourthings-io/hosts/allourthings-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/allourthings-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/allourthings-io/integrations/allourthings-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/allourthings-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/allourthings-io/vendors/allourthings-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/allourthings-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/allourthings-io/packages/allourthings-io-packages.yml
  title: ''
  type: SDKs
  url: packages/allourthings-io-packages.yml
- group: build
  href: https://artifacts.apis.io/allourthings-io/packages/allourthings-io-packages.yml
  title: ''
  type: Packages
  url: packages/allourthings-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://allourthings.io/
- group: docs
  title: ''
  type: Documentation
  url: https://allourthings.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://allourthings.io/pricing.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://allourthings.io/privacy
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/matt-harding/allourthings-mcp
- group: auth
  href: https://artifacts.apis.io/allourthings-io/security/allourthings-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allourthings-io-domain-security.yml
created: '2026-12-24'
description: AllOurThings is a privacy-first personal inventory app. Users catalog what they own (appliances, electronics, warranties, manuals, receipts, collectibles) and ask questions about it in plain English through an AI assistant. The data lives in a folder of plain JSON files that the user controls, and it is never uploaded to an AllOurThings server. The agent surface is a local MCP server distributed on npm (@allourthings/mcp-server, stdio transport, no hosted endpoint) and a matching command-line interface (@allourthings/cli), both built on a Rust storage core (allourthings-core). There is also an iOS app that shares the same vault folder.
image: https://allourthings.io/allourthings-icon.svg
layout: provider
mcp_servers:
- description: Local MCP server for the AllOurThings personal inventory. It reads and writes a vault folder of JSON files on the user's machine. The docs say there is no hosted endpoint and inventory data never leav
  name: AllOurThings MCP Server
  slug: allourthings-mcp-server
modified: '2026-12-24'
name: AllOurThings
nav: Providers
network: true
overview: 'AllOurThings is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Personal Inventory, MCP, Local-First, and Privacy.


  AllOurThings'' developer surface includes CLI, documentation, pricing, and 14 more developer resources.'
plans:
- name: AllOurThings Plans Pricing
  plan_count: 2
  slug: allourthings-io-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: AllOurThings Rate Limits
  slug: allourthings-io-rate-limits
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 18.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.16
  coverage:
    artifact_dirs: 14
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 63.3
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AllOurThings Domain Security
  slug: allourthings-io-domain-security
  summary_line: TLSv1.3
slug: allourthings-io
tags:
- Company
- Personal Inventory
- MCP
- Local-First
- Privacy
- Household
- CLI
- Consumer
website: https://allourthings.io/
---
