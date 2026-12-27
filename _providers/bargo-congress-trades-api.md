---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: quarter
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Bargo Congress Trades API Agentic Access
  operation_count: 6
  slug: bargo-congress-trades-api-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: A focused Streamable HTTP MCP server exposing three read-only tools over the Congress Trades dataset — get_congress_trades, get_congress_member and get_congress_stats. The handshake and tools/list are
  name: Congress Trades MCP Server
  slug: congress-trades-mcp-server
- baseURL: https://www.bargo.ai/free-apis/congress/v1
  baseurl_source: declared
  description: Members of Congress and their disclosure histories.
  name: Bargo Congress Trades API Members API
  slug: bargo-congress-trades-api-members-api
- baseURL: https://www.bargo.ai/free-apis/congress/v1
  baseurl_source: declared
  description: Aggregate dataset statistics and freshness.
  name: Bargo Congress Trades API Statistics API
  slug: bargo-congress-trades-api-statistics-api
- baseURL: https://www.bargo.ai/free-apis/congress/v1
  baseurl_source: declared
  description: Normalized House and Senate securities transactions.
  name: Bargo Congress Trades API Trades API
  slug: bargo-congress-trades-api-trades-api
artifact_total: 21
collections:
- collection_type: open
  name: Bargo Congress Trades Members API
  slug: open-bargo-congress-trades-api-members-api
- collection_type: open
  name: Bargo Congress Trades Statistics API
  slug: open-bargo-congress-trades-api-statistics-api
- collection_type: open
  name: Bargo Congress Trades API
  slug: open-bargo-congress-trades-api-trades-api
common:
- group: commercial
  href: https://artifacts.apis.io/bargo-congress-trades-api/plans/bargo-congress-trades-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bargo-congress-trades-api-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bargo-congress-trades-api/rules/bargo-congress-trades-api-rules.yml
  title: ''
  type: Spectral
  url: rules/bargo-congress-trades-api-rules.yml
- group: design
  href: https://artifacts.apis.io/bargo-congress-trades-api/json-ld/bargo-congress-trades-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bargo-congress-trades-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/bargo-congress-trades-api/vocabulary/bargo-congress-trades-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bargo-congress-trades-api-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/bargo-congress-trades-api/lifecycle/bargo-congress-trades-api-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/bargo-congress-trades-api-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/bargo-congress-trades-api/hosts/bargo-congress-trades-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bargo-congress-trades-api-hosts.yml
- group: build
  href: https://artifacts.apis.io/bargo-congress-trades-api/integrations/bargo-congress-trades-api-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bargo-congress-trades-api-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bargo-congress-trades-api/vendors/bargo-congress-trades-api-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bargo-congress-trades-api-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.bargo.ai/
- group: auth
  href: https://artifacts.apis.io/bargo-congress-trades-api/security/bargo-congress-trades-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bargo-congress-trades-api-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bargo-congress-trades-api/agentic-access/bargo-congress-trades-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bargo-congress-trades-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bargo-congress-trades-api/authentication/bargo-congress-trades-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bargo-congress-trades-api-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.bargo.ai/free-apis/congress
- group: docs
  title: ''
  type: Documentation
  url: https://www.bargo.ai/free-apis/congress
- group: docs
  title: ''
  type: APIReference
  url: https://www.bargo.ai/free-apis/congress/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bargo.ai/free-apis/congress
- group: start
  title: ''
  type: SignUp
  url: https://www.bargo.ai/free-apis/dash
- group: operate
  title: ''
  type: Support
  url: https://www.bargo.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bargo.ai/free-apis/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bargo.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bargo-ai
- group: company
  title: ''
  type: Blog
  url: https://www.bargo.ai/research
- group: agent
  href: https://artifacts.apis.io/bargo-congress-trades-api/mcp/bargo-congress-trades-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bargo-congress-trades-api-mcp.yml
- group: build
  href: https://artifacts.apis.io/bargo-congress-trades-api/mcp/bargo-congress-trades-api-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/bargo-congress-trades-api-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bargo-congress-trades-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/bargo-congress-trades-api/llms/bargo-congress-trades-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bargo-congress-trades-api-llms.txt
- group: agent
  href: https://artifacts.apis.io/bargo-congress-trades-api/well-known/bargo-congress-trades-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bargo-congress-trades-api-well-known.yml
- group: build
  href: https://artifacts.apis.io/bargo-congress-trades-api/packages/bargo-congress-trades-api-packages.yml
  title: ''
  type: Packages
  url: packages/bargo-congress-trades-api-packages.yml
- group: build
  href: https://artifacts.apis.io/bargo-congress-trades-api/packages/bargo-congress-trades-api-packages.yml
  title: ''
  type: SDKs
  url: packages/bargo-congress-trades-api-packages.yml
- group: design
  href: https://artifacts.apis.io/bargo-congress-trades-api/conventions/bargo-congress-trades-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bargo-congress-trades-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/bargo-congress-trades-api/errors/bargo-congress-trades-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bargo-congress-trades-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bargo-congress-trades-api/data-model/bargo-congress-trades-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bargo-congress-trades-api-data-model.yml
- group: operate
  href: https://artifacts.apis.io/bargo-congress-trades-api/rate-limits/bargo-congress-trades-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bargo-congress-trades-api-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/bargo-congress-trades-api/lifecycle/bargo-congress-trades-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bargo-congress-trades-api-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bargo-congress-trades-api/conformance/bargo-congress-trades-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bargo-congress-trades-api-conformance.yml
- group: design
  href: https://artifacts.apis.io/bargo-congress-trades-api/components/bargo-congress-trades-api-components.yml
  title: ''
  type: Components
  url: components/bargo-congress-trades-api-components.yml
- group: build
  href: https://artifacts.apis.io/bargo-congress-trades-api/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: other
  href: https://artifacts.apis.io/bargo-congress-trades-api/overlays/bargo-congress-trades-api-congress-trades-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bargo-congress-trades-api-congress-trades-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/bargo-congress-trades-api/terms/bargo-congress-trades-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bargo-congress-trades-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bargo-congress-trades-api/privacy/bargo-congress-trades-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bargo-congress-trades-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bargo-congress-trades-api/eligibility/bargo-congress-trades-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bargo-congress-trades-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bargo-congress-trades-api/ai-preferences/bargo-congress-trades-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bargo-congress-trades-api-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bargo-congress-trades-api/data-license/bargo-congress-trades-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bargo-congress-trades-api-data-license.yml
created: '2026-07-26'
description: A free JSON REST API and hosted MCP server from Bargo that normalizes U.S. House and Senate STOCK Act securities transaction disclosures into a queryable dataset — currently 42,000+ disclosed trades across 415 members and 4,100+ tickers. Six read-only GET operations cover trades (filterable by ticker, member, chamber, transaction type and date range), a member roster, per-member disclosure histories, aggregate statistics, and a dataset-freshness health check. Unusually for a free congressional-trading tracker, every row carries per-trade price performance — estimated price at the trade, latest price, and percent move since. Records are parsed and deduplicated from the official U.S. House Clerk Financial Disclosure reports and Senate eFD Periodic Transaction Reports, so disclosures lag transactions by up to ~45 days. Access is anonymous by default at a lower quota; a free no-card API key raises limits and unlocks a focused three-tool MCP server for agents. Open CORS, an embeddable
  browser widget, and first-party JavaScript and Python clients. Attribution is required; bulk redistribution of raw records is not permitted.
examples:
- key_count: 4
  name: Bargo Congress Trades API Get Health Example
  slug: bargo-congress-trades-api-get-health-example
- key_count: 4
  name: Bargo Congress Trades API Get Stats Example
  slug: bargo-congress-trades-api-get-stats-example
- key_count: 4
  name: Bargo Congress Trades API List Trades By Ticker Example
  slug: bargo-congress-trades-api-list-trades-by-ticker-example
finops:
- has_sources: true
  method: derived
  name: Bargo Congress Trades API Finops
  primary_unit: ''
  service_category: ''
  slug: bargo-congress-trades-api-finops
  template: true
image: https://www.bargo.ai/favicon.png
json_schemas:
- name: Health
  property_count: 4
  slug: bargo-congress-trades-api-health
jsonld:
- class_count: 11
  name: Bargo Congress Trades Api Context
  property_count: 37
  slug: bargo-congress-trades-api-context
layout: provider
mcp_servers:
- description: Bargo hosts a focused Streamable HTTP MCP server for the Congress Trades dataset at https://www.bargo.ai/free-apis/congress/mcp, exposing exactly three narrowly scoped read-only tools. The tool list b
  name: Bargo Congress Trades API MCP Server
  slug: bargo-congress
modified: '2026-08-09'
name: Bargo Congress Trades API
nav: Providers
network: true
overview: 'Bargo Congress Trades API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Members API, Statistics API, Trades API, and 1 more. Tagged areas include Congress, Finance, Stocks, Government, and Stock Act.


  The Bargo Congress Trades API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bargo Congress Trades API''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, support, engineering blog, and 36 more developer resources.'
plans:
- name: Bargo Congress Trades API Plans Pricing
  plan_count: 2
  slug: bargo-congress-trades-api-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 4
  name: Bargo Congress Trades API Rate Limits
  slug: bargo-congress-trades-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Bargo Congress Trades API API Rules
  rule_count: 58
  severity_counts:
    error: 53
    hint: 0
    info: 4
    warn: 1
  slug: bargo-congress-trades-api-rules
score:
  band: strong
  composite: 61.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 13.3
      score: 18.7
      weight: 0.15
    base: 60.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.0
  coverage:
    artifact_dirs: 44
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 75.6
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 40.5
  previous_composite: 61.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/bargo-congress-trades-api/bargo-congress-trades-api-2026-08-17T080629.png
security:
- kind: authentication
  name: Bargo Congress Trades API Authentication
  slug: bargo-congress-trades-api-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Bargo Congress Trades API Domain Security
  slug: bargo-congress-trades-api-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: bargo-congress-api
  slug: bargo-congress-api
  url: https://artifacts.apis.io/bargo-congress-trades-api/skills/bargo-congress-api.md
slug: bargo-congress-trades-api
tags:
- Congress
- Finance
- Stocks
- Government
- Stock Act
- MCP
- Congressional Trading
- Financial Disclosure
- Market Data
- Public Data
- Open Data
website: https://www.bargo.ai/
---
