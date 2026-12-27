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
    consent_identity: signal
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: StackFiesta provides a catalog of AI tools for game development via its platform.
  name: StackFiesta API
  slug: stackfiesta-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/stackfiesta-dev/llms/stackfiesta-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stackfiesta-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/stackfiesta-dev/mcp/stackfiesta-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stackfiesta-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/stackfiesta-dev/well-known/stackfiesta-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stackfiesta-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/stackfiesta-dev/hosts/stackfiesta-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stackfiesta-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/stackfiesta-dev/vendors/stackfiesta-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stackfiesta-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/stackfiesta-dev/packages/stackfiesta-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/stackfiesta-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/stackfiesta-dev/packages/stackfiesta-dev-packages.yml
  title: ''
  type: Packages
  url: packages/stackfiesta-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stackfiesta.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stackfiesta.dev/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stackfiesta
- group: company
  title: ''
  type: Blog
  url: https://www.stackfiesta.dev/blog
- group: auth
  href: https://artifacts.apis.io/stackfiesta-dev/security/stackfiesta-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stackfiesta-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stackfiesta.dev/
coverage:
  checked: '2026-11-25'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found.
  evidence:
  - status: 200
    url: https://www.stackfiesta.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: StackFiesta is a catalog of AI tools for game development, manually reviewed and organized by categories such as AI coding, asset generation, NPC AI, level design, narrative, audio, animation, shaders, UI, and testing. It provides MCP servers, plugins, skills, and software listings to help developers build games faster, offering free regular listings and a submission portal for tool makers. The platform emphasizes curated, up-to-date resources to cut through the noise of rapidly expanding AI tooling in the gaming industry.
image: https://stackfiesta.dev/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at stackfiesta.fastapicloud.dev.
  name: StackFiesta MCP Server
  slug: stackfiesta-dev-mcp-yml
modified: '2026-11-25'
name: StackFiesta
nav: Providers
network: true
overview: 'StackFiesta is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Game Development, Tools Catalog, MCP, and Platform.


  StackFiesta''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: StackFiesta Domain Security
  slug: stackfiesta-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stackfiesta-dev
tags:
- Artificial Intelligence
- Game Development
- Tools Catalog
- MCP
- Platform
website: https://stackfiesta.dev/
---
