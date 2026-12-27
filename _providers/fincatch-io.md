---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: FinCatch Agentic Access
  operation_count: 36
  slug: fincatch-io-agentic-access
  summary_line: 36 operations · 8 acting
api_count: 2
apis:
- description: 'Hosted Model Context Protocol server over Streamable HTTP exposing the FinCatch research operations as agent tools: a full toolset at /mcp, a curated core toolset at /mcp/core, and an unauthenticated,'
  name: FinCatch Hosted MCP
  slug: fincatch-hosted-mcp
- baseURL: https://api.fincatch.io
  baseurl_source: declared
  description: The account API from FinCatch, for account.
  name: FinCatch Account API
  slug: fincatch-io-account-api
- baseURL: https://api.fincatch.io
  baseurl_source: declared
  description: The companies API from FinCatch, for companies.
  name: FinCatch Companies API
  slug: fincatch-io-companies-api
- baseURL: https://api.fincatch.io
  baseurl_source: declared
  description: The corpus API from FinCatch, for corpus.
  name: FinCatch Corpus API
  slug: fincatch-io-corpus-api
- baseURL: https://api.fincatch.io
  baseurl_source: declared
  description: The events API from FinCatch, for events.
  name: FinCatch Events API
  slug: fincatch-io-events-api
- baseURL: https://api.fincatch.io
  baseurl_source: declared
  description: The graph API from FinCatch, for graph.
  name: FinCatch Graph API
  slug: fincatch-io-graph-api
- baseURL: https://api.fincatch.io
  baseurl_source: declared
  description: The meta API from FinCatch, for meta.
  name: FinCatch Meta API
  slug: fincatch-io-meta-api
- baseURL: https://api.fincatch.io
  baseurl_source: declared
  description: The resolve API from FinCatch, for resolve.
  name: FinCatch Resolve API
  slug: fincatch-io-resolve-api
- baseURL: https://api.fincatch.io
  baseurl_source: declared
  description: The scenarios API from FinCatch, for scenarios.
  name: FinCatch Scenarios API
  slug: fincatch-io-scenarios-api
- baseURL: https://api.fincatch.io
  baseurl_source: declared
  description: The search API from FinCatch, for search.
  name: FinCatch Search API
  slug: fincatch-io-search-api
- baseURL: https://api.fincatch.io
  baseurl_source: declared
  description: The signals API from FinCatch, for signals.
  name: FinCatch Signals API
  slug: fincatch-io-signals-api
- baseURL: https://api.fincatch.io
  baseurl_source: declared
  description: The themes API from FinCatch, for themes.
  name: FinCatch Themes API
  slug: fincatch-io-themes-api
- baseURL: https://api.fincatch.io
  baseurl_source: declared
  description: The validation API from FinCatch, for validation.
  name: FinCatch Validation API
  slug: fincatch-io-validation-api
- baseURL: https://api.fincatch.io
  baseurl_source: declared
  description: The watchlist API from FinCatch, for watchlist.
  name: FinCatch Watchlist API
  slug: fincatch-io-watchlist-api
artifact_total: 32
common:
- group: agent
  href: https://artifacts.apis.io/fincatch-io/agentic-access/fincatch-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fincatch-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fincatch-io/rate-limits/fincatch-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fincatch-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fincatch-io/plans/fincatch-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fincatch-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fincatch-io/rules/fincatch-io-rules.yml
  title: ''
  type: Spectral
  url: rules/fincatch-io-rules.yml
- group: design
  href: https://artifacts.apis.io/fincatch-io/json-ld/fincatch-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fincatch-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/fincatch-io/vocabulary/fincatch-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fincatch-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fincatch-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fincatch-io/data-model/fincatch-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fincatch-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/fincatch-io/cli/fincatch-io-cli.yml
  title: ''
  type: CLI
  url: cli/fincatch-io-cli.yml
- group: design
  href: https://artifacts.apis.io/fincatch-io/conventions/fincatch-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fincatch-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/fincatch-io/sandbox/fincatch-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fincatch-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/fincatch-io/scopes/fincatch-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fincatch-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/fincatch-io/lifecycle/fincatch-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fincatch-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fincatch-io/errors/fincatch-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fincatch-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fincatch-io/conformance/fincatch-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fincatch-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fincatch-io/llms/fincatch-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fincatch-io-llms.txt
- group: build
  href: https://artifacts.apis.io/fincatch-io/mcp/fincatch-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fincatch-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fincatch-io/mcp/fincatch-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fincatch-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fincatch-io/well-known/fincatch-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fincatch-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fincatch-io/hosts/fincatch-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fincatch-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fincatch-io/integrations/fincatch-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fincatch-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fincatch-io/vendors/fincatch-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fincatch-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/fincatch-io/packages/fincatch-io-packages.yml
  title: ''
  type: SDKs
  url: packages/fincatch-io-packages.yml
- group: build
  href: https://artifacts.apis.io/fincatch-io/packages/fincatch-io-packages.yml
  title: ''
  type: Packages
  url: packages/fincatch-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/fincatch-io/authentication/fincatch-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fincatch-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fincatch-io/security/fincatch-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fincatch-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fincatch.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://console.fincatch.io/
- group: docs
  title: ''
  type: Documentation
  url: https://console.fincatch.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://console.fincatch.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://console.fincatch.io/docs#quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fincatch.io/api/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.fincatch.io/signup
- group: operate
  title: ''
  type: Support
  url: https://www.fincatch.io/support
- group: company
  title: ''
  type: Blog
  url: https://www.fincatch.io/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://www.fincatch.io/roadmap
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FinCatch
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fincatch.io/studio/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fincatch.io/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fincatchhongkong/
- group: operate
  title: ''
  type: Contact
  url: https://www.fincatch.io/contact
created: '2026-12-25'
description: 'FinCatch (FinCatch Limited, a Hong Kong corporation) is a financial intelligence company building a financial world model for investment research: an event-centric knowledge graph of companies, supply-chain relationships, corporate events and signals, plus a cited US and Asian filing and transcript corpus. It sells FinCatch Studio, a research workspace for analysts and agents, FinCatch Index, and the FinCatch API with a hosted Model Context Protocol server that exposes point-in-time event intelligence, company briefs, scenario impact analysis, graph templates and filing citation verification to applications and AI agents.'
image: https://www.fincatch.io/opengraph-image
json_schemas:
- name: CorpusDocumentsInput
  property_count: 13
  slug: fincatch-io-corpus-documents-input
- name: CorpusSearchInput
  property_count: 15
  slug: fincatch-io-corpus-search-input
- name: CorpusTablesInput
  property_count: 15
  slug: fincatch-io-corpus-tables-input
- name: ScenarioImpactIn
  property_count: 8
  slug: fincatch-io-scenario-impact-in
- name: ScreenIn
  property_count: 15
  slug: fincatch-io-screen-in
- name: WatchlistBriefIn
  property_count: 5
  slug: fincatch-io-watchlist-brief-in
jsonld:
- class_count: 120
  name: Fincatch Io Context
  property_count: 279
  slug: fincatch-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.fincatch.io over streamable HTTP requiring OAuth; 36 tools listed.
  name: FinCatch Hosted MCP
  slug: fincatch-hosted-mcp
modified: '2026-12-25'
name: FinCatch
nav: Providers
network: true
overview: 'FinCatch publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, Companies API, Corpus API, and 11 more. Tagged areas include Company, Financial Data, Investment Research, Knowledge Graph, and Market Intelligence.


  The FinCatch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FinCatch''s developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 34 more developer resources.'
plans:
- name: FinCatch Plans Pricing
  plan_count: 4
  slug: fincatch-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 8
  name: FinCatch Rate Limits
  slug: fincatch-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: FinCatch API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 4
  slug: fincatch-io-rules
scopes:
- name: FinCatch Scopes
  scope_count: 2
  slug: fincatch-io-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 64.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 20.6
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.81
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.2
    developer_ergonomics: 86.0
    discoverability: 75.0
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FinCatch Authentication
  slug: fincatch-io-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: FinCatch Domain Security
  slug: fincatch-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: guidance-tracker
  slug: fincatch-io-guidance-tracker
  url: https://artifacts.apis.io/fincatch-io/skills/fincatch-io-guidance-tracker.md
- name: supply-chain-shock
  slug: fincatch-io-supply-chain-shock
  url: https://artifacts.apis.io/fincatch-io/skills/fincatch-io-supply-chain-shock.md
- name: verify-financial-claims
  slug: fincatch-io-verify-financial-claims
  url: https://artifacts.apis.io/fincatch-io/skills/fincatch-io-verify-financial-claims.md
slug: fincatch-io
tags:
- Company
- Financial Data
- Investment Research
- Knowledge Graph
- Market Intelligence
- MCP
- SEC Filings
- AI Agents
website: https://www.fincatch.io/
---
