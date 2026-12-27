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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: three_quarters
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
    mcp_server: verified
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
  score: 13.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.staircase.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://elephant.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/elephant-xyz/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/elephant-xyz
- group: company
  title: ''
  type: Blog
  url: https://www.staircase.co/blog
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/elephant-xyz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.staircase.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.staircase.co/privacy
- group: agent
  href: https://artifacts.apis.io/staircase/mcp/staircase-mcp.yml
  title: Elephant MCP server
  type: MCPServer
  url: mcp/staircase-mcp.yml
- group: build
  href: https://artifacts.apis.io/staircase/packages/staircase-packages.yml
  title: ''
  type: Packages
  url: packages/staircase-packages.yml
- group: build
  href: https://artifacts.apis.io/staircase/packages/staircase-packages.yml
  title: ''
  type: SDKs
  url: packages/staircase-packages.yml
- group: build
  href: https://artifacts.apis.io/staircase/cli/staircase-cli.yml
  title: ''
  type: CLI
  url: cli/staircase-cli.yml
- group: agent
  href: https://artifacts.apis.io/staircase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/staircase/security/staircase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/staircase-domain-security.yml
- group: design
  href: https://artifacts.apis.io/staircase/conformance/staircase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/staircase-conformance.yml
- group: agent
  href: https://artifacts.apis.io/staircase/well-known/staircase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/staircase-well-known.yml
- group: agent
  href: https://artifacts.apis.io/staircase/llms/staircase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/staircase-llms.txt
created: '2026-07-17'
description: 'Staircase, Inc. operates the Elephant Protocol (elephant.xyz), a decentralized property-data network that aggregates and cryptographically verifies fragmented county property and address records into trusted, agent-consumable data. It publishes 500,000+ enriched property data points and an unusually agent-native developer surface: a Model Context Protocol (MCP) server (@elephant-xyz/mcp, both stdio and hosted), an Elephant CLI (@elephant-xyz/cli) for oracle data transformation and on-chain proof submission to Polygon, a fact-sheet generator, and a library of 14 published Agent Skills for county-data ingestion. An Enterprise API is offered to organizations at scale. Backed by Bessemer Venture Partners; originally a mortgage-technology API company, now focused on real estate data infrastructure.'
image: https://www.staircase.co/favicon.ico
layout: provider
mcp_servers:
- description: Exposes the Elephant property data graph — county datasets, oracle property records, JSON Schemas, geospatial lookups, and read-only SQL — to AI agents.
  name: Elephant MCP server
  slug: elephant
modified: '2026-07-21'
name: Staircase
nav: Providers
network: true
overview: 'Staircase is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Real Estate, Property Data, and Data.


  Staircase''s developer surface includes documentation, engineering blog, support, CLI, and 13 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 16.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.06
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 58.3
    operational_transparency: 4.8
  previous_composite: 15.1
  provenance:
    conformance: derived
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/staircase/staircase-2026-09-02T160720.png
security:
- kind: domain-security
  name: Staircase Domain Security
  slug: staircase-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: county-discovery
  slug: staircase-county-discovery
  url: https://artifacts.apis.io/staircase/skills/staircase-county-discovery.md
- name: onboard-county
  slug: staircase-onboard-county
  url: https://artifacts.apis.io/staircase/skills/staircase-onboard-county.md
slug: staircase
tags:
- Company
- Fintech
- Real Estate
- Property Data
- Data
- MCP
- Agents
- Blockchain
website: https://www.staircase.co/
---
