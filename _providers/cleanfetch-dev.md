---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CleanFetch Agentic Access
  operation_count: 501
  slug: cleanfetch-dev-agentic-access
  summary_line: 501 operations
api_count: 1
apis:
- baseURL: https://api.cleanfetch.dev
  baseurl_source: declared
  description: Synchronous REST endpoints returning public web and social platform data in one JSON envelope, authenticated with x-api-key and billed in credits per endpoint.
  name: CleanFetch API
  slug: cleanfetch-api
- description: Hosted Streamable HTTP MCP server with four tools to search the catalog, call any operation, ask in plain English and read the balance.
  name: CleanFetch MCP Server
  slug: cleanfetch-mcp
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/cleanfetch-dev/agentic-access/cleanfetch-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cleanfetch-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cleanfetch-dev/rate-limits/cleanfetch-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cleanfetch-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cleanfetch-dev/plans/cleanfetch-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cleanfetch-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cleanfetch-dev/rules/cleanfetch-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/cleanfetch-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/cleanfetch-dev/json-ld/cleanfetch-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cleanfetch-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/cleanfetch-dev/vocabulary/cleanfetch-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cleanfetch-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cleanfetch-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cleanfetch-dev/data-model/cleanfetch-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cleanfetch-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/cleanfetch-dev/cli/cleanfetch-dev-cli.yml
  title: ''
  type: CLI
  url: cli/cleanfetch-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/cleanfetch-dev/conventions/cleanfetch-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cleanfetch-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/cleanfetch-dev/errors/cleanfetch-dev-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cleanfetch-dev-error-codes.yml
- group: design
  href: https://artifacts.apis.io/cleanfetch-dev/errors/cleanfetch-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cleanfetch-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cleanfetch-dev/conformance/cleanfetch-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cleanfetch-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cleanfetch-dev/llms/cleanfetch-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cleanfetch-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/cleanfetch-dev/mcp/cleanfetch-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cleanfetch-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cleanfetch-dev/mcp/cleanfetch-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cleanfetch-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/cleanfetch-dev/hosts/cleanfetch-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cleanfetch-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/cleanfetch-dev/vendors/cleanfetch-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cleanfetch-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/cleanfetch-dev/packages/cleanfetch-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/cleanfetch-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/cleanfetch-dev/packages/cleanfetch-dev-packages.yml
  title: ''
  type: Packages
  url: packages/cleanfetch-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/cleanfetch-dev/authentication/cleanfetch-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cleanfetch-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cleanfetch-dev/security/cleanfetch-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleanfetch-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cleanfetch.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://cleanfetch.dev/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://cleanfetch.dev/docs
- group: company
  title: ''
  type: Blog
  url: https://cleanfetch.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://cleanfetch.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cleanfetch.dev/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cleanfetch.dev/privacy-policy
- group: docs
  title: ''
  type: APIReference
  url: https://cleanfetch.dev/docs/overview
created: '2026-12-16'
description: 'CleanFetch is a credit-billed public web and social data API: one key and one JSON envelope give synchronous REST access to public data from platforms such as Hacker News, YouTube, LinkedIn, Kick, Wikipedia and the open web, with a published credit price per endpoint, a hosted Streamable HTTP MCP server, a stdio MCP proxy, a Node CLI and an agent skill file.'
json_schemas:
- name: Envelope
  property_count: 2
  slug: cleanfetch-dev-envelope
jsonld:
- class_count: 2
  name: Cleanfetch Dev Context
  property_count: 3
  slug: cleanfetch-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.cleanfetch.dev over streamable HTTP requiring an API key; 4 tools listed.
  name: CleanFetch MCP server
  slug: cleanfetch-mcp-server
modified: '2026-12-16'
name: CleanFetch
nav: Providers
network: true
overview: 'CleanFetch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, Web Scraping, Social Data, Public Data, and MCP.


  The CleanFetch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CleanFetch''s developer surface includes CLI, authentication, getting-started guide, documentation, engineering blog, pricing, API reference, and 23 more developer resources.'
plans:
- name: CleanFetch Plans Pricing
  plan_count: 9
  slug: cleanfetch-dev-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 4
  name: CleanFetch Rate Limits
  slug: cleanfetch-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: CleanFetch API Rules
  rule_count: 68
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 3
  slug: cleanfetch-dev-rules
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.85
      facet: regulatory
      mean: 13.3
      score: 19.0
      weight: 0.15
    base: 53.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.61
  coverage:
    artifact_dirs: 24
    catalog_earned: 75.2
    catalog_earned_first_party: 24.0
    catalog_gap: 39.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 59.9
    discoverability: 71.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: CleanFetch Authentication
  slug: cleanfetch-dev-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: CleanFetch Domain Security
  slug: cleanfetch-dev-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: hacker-news-top-stories
  slug: cleanfetch-dev-hacker-news-top-stories
  url: https://artifacts.apis.io/cleanfetch-dev/skills/cleanfetch-dev-hacker-news-top-stories.md
slug: cleanfetch-dev
tags:
- Company
- Web Scraping
- Social Data
- Public Data
- MCP
- Data Extraction
website: https://cleanfetch.dev/
---
