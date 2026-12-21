---
access_model:
  confidence: high
  label: Paid · Contact sales
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - https://data.crunchbase.com/docs/using-the-api
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.4
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Crunchbase Agentic Access
  operation_count: 109
  slug: crunchbase-data-agentic-access
  summary_line: 109 operations
api_count: 6
apis:
- description: First-party remote Model Context Protocol server over Streamable HTTP, exposing fourteen tools - five natural-language expert tools, four structured schema/lookup/search tools, four Crunchbase list to
  name: Crunchbase MCP Server
  slug: crunchbase-data-mcp
- baseURL: https://api.crunchbase.com/v4/data
  baseurl_source: declared
  description: The Autocomplete API from Crunchbase — 1 operation(s) for autocomplete.
  name: Crunchbase Autocomplete API
  slug: crunchbase-data-autocomplete-api
- baseURL: https://api.crunchbase.com/v4/data
  baseurl_source: declared
  description: The Deleted Entities API from Crunchbase — 2 operation(s) for deleted entities.
  name: Crunchbase Deleted Entities API
  slug: crunchbase-data-deleted-entities-api
- baseURL: https://api.crunchbase.com/v4/data
  baseurl_source: declared
  description: The Entity API from Crunchbase — 60 operation(s) for entity.
  name: Crunchbase Entity API
  slug: crunchbase-data-entity-api
- baseURL: https://api.crunchbase.com/v4/data
  baseurl_source: declared
  description: The Metadata API from Crunchbase — 3 operation(s) for metadata.
  name: Crunchbase Metadata API
  slug: crunchbase-data-metadata-api
- baseURL: https://api.crunchbase.com/v4/data
  baseurl_source: declared
  description: The Search API from Crunchbase — 43 operation(s) for search.
  name: Crunchbase Search API
  slug: crunchbase-data-search-api
artifact_total: 25
collections:
- collection_type: open
  name: Crunchbase Data API v4 Autocomplete API
  slug: open-crunchbase-data-autocomplete-api
- collection_type: open
  name: Crunchbase Data API v4 Autocomplete Deleted Entities API
  slug: open-crunchbase-data-deleted-entities-api
- collection_type: open
  name: Crunchbase Data API v4 Autocomplete Entity Lookup API
  slug: open-crunchbase-data-entity-lookup-api
- collection_type: open
  name: Crunchbase Data API v4 Autocomplete Search API
  slug: open-crunchbase-data-search-api
- collection_type: open
  name: Crunchbase Data API v4
  slug: open-crunchbase-data
common:
- group: other
  href: https://artifacts.apis.io/crunchbase-data/capabilities/crunchbase-data-capability-edges.yml
  title: Crunchbase Business Capability Map
  type: CapabilityMap
  url: capabilities/crunchbase-data-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/crunchbase-data/overlays/crunchbase-data-firmographic-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crunchbase-data-firmographic-overlay.yaml
- group: other
  href: https://artifacts.apis.io/crunchbase-data/overlays/crunchbase-data-core-financials-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crunchbase-data-core-financials-overlay.yaml
- group: other
  href: https://artifacts.apis.io/crunchbase-data/overlays/crunchbase-data-advanced-financials-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crunchbase-data-advanced-financials-overlay.yaml
- group: other
  href: https://artifacts.apis.io/crunchbase-data/overlays/crunchbase-data-insights-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crunchbase-data-insights-overlay.yaml
- group: other
  href: https://artifacts.apis.io/crunchbase-data/overlays/crunchbase-data-predictions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crunchbase-data-predictions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/crunchbase-data/overlays/crunchbase-data-predictions-insights-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crunchbase-data-predictions-insights-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.crunchbase.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://data.crunchbase.com/
- group: docs
  title: ''
  type: Documentation
  url: https://data.crunchbase.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://data.crunchbase.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://data.crunchbase.com/docs/welcome-to-crunchbase-data
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.crunchbase.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://about.crunchbase.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/crunchbase
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/crunchbase
- group: commercial
  title: ''
  type: Pricing
  url: https://about.crunchbase.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://about.crunchbase.com/products/crunchbase-api/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://about.crunchbase.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://about.crunchbase.com/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://about.crunchbase.com/product-updates/
- group: operate
  href: https://artifacts.apis.io/crunchbase-data/changelog/crunchbase-data-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crunchbase-data-changelog.yml
- group: auth
  href: https://artifacts.apis.io/crunchbase-data/authentication/crunchbase-data-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crunchbase-data-authentication.yml
- group: auth
  href: https://artifacts.apis.io/crunchbase-data/scopes/crunchbase-data-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/crunchbase-data-scopes.yml
- group: design
  href: https://artifacts.apis.io/crunchbase-data/conventions/crunchbase-data-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crunchbase-data-conventions.yml
- group: design
  href: https://artifacts.apis.io/crunchbase-data/errors/crunchbase-data-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crunchbase-data-problem-types.yml
- group: design
  href: https://artifacts.apis.io/crunchbase-data/lifecycle/crunchbase-data-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crunchbase-data-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crunchbase-data/conformance/crunchbase-data-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crunchbase-data-conformance.yml
- group: design
  href: https://artifacts.apis.io/crunchbase-data/data-model/crunchbase-data-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crunchbase-data-data-model.yml
- group: build
  href: https://artifacts.apis.io/crunchbase-data/packages/crunchbase-data-packages.yml
  title: ''
  type: Packages
  url: packages/crunchbase-data-packages.yml
- group: agent
  href: https://artifacts.apis.io/crunchbase-data/well-known/crunchbase-data-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crunchbase-data-well-known.yml
- group: other
  href: https://artifacts.apis.io/crunchbase-data/well-known/crunchbase-data-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/crunchbase-data-api-catalog.json
- group: auth
  href: https://artifacts.apis.io/crunchbase-data/well-known/crunchbase-data-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/crunchbase-data-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.crunchbase.com/.well-known/security-policy.html
- group: auth
  href: https://artifacts.apis.io/crunchbase-data/security/crunchbase-data-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/crunchbase-data-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/crunchbase-data/security/crunchbase-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crunchbase-data-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/crunchbase-data/llms/crunchbase-data-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crunchbase-data-llms.txt
- group: agent
  href: https://artifacts.apis.io/crunchbase-data/mcp/crunchbase-data-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crunchbase-data-mcp.yml
- group: build
  href: https://artifacts.apis.io/crunchbase-data/mcp/crunchbase-data-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/crunchbase-data-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/crunchbase-data/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/crunchbase-data/agentic-access/crunchbase-data-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crunchbase-data-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/crunchbase-data/plans/crunchbase-data-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crunchbase-data-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/crunchbase-data/rate-limits/crunchbase-data-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crunchbase-data-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crunchbase-data/finops/crunchbase-data-finops.yml
  title: ''
  type: FinOps
  url: finops/crunchbase-data-finops.yml
- group: company
  title: Crunchbase Blog
  type: Blog
  url: https://www.crunchbase.com/blog
- group: commercial
  href: https://artifacts.apis.io/crunchbase-data/terms/crunchbase-data-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crunchbase-data-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crunchbase-data/privacy/crunchbase-data-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crunchbase-data-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crunchbase-data/eligibility/crunchbase-data-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crunchbase-data-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/crunchbase-data/ai-preferences/crunchbase-data-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/crunchbase-data-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/crunchbase-data/data-license/crunchbase-data-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crunchbase-data-data-license.yml
created: '2026-07-11'
description: Crunchbase is a leading source of private and public company, funding, and investor data - firmographics, funding rounds, acquisitions, investors, people, events, and AI-generated predictions and insights across the global startup and business landscape. The Crunchbase Data API (REST v4, base https://api.crunchbase.com/v4/data) exposes this graph programmatically through Entity Lookup, Search, Autocomplete, and Deleted Entities across 43 entity collections, and is published as six package-scoped OpenAPI 3.0.1 documents - Firmographic, Core Financials, Advanced Financials, Insights, Predictions, and Predictions & Insights - discoverable through an RFC 9727 api-catalog at data.crunchbase.com. Crunchbase also ships a first-party remote MCP server at mcp.crunchbase.com over Streamable HTTP with fourteen documented tools, authenticated with OAuth 2.1 + PKCE and sold as per-user MCP seats. The REST API is read-only and authenticated with a single account-level API key (user_key query
  parameter or X-cb-user-key header); which of the six packages that key is provisioned against determines which operations it can call. Access is subscription-gated with no published pricing - the full API requires a Crunchbase Enterprise or Applications licence, with a reduced Basic API for Crunchbase Basic plan holders.
finops:
- has_sources: true
  method: derived
  name: Crunchbase Finops
  primary_unit: ''
  service_category: ''
  slug: crunchbase-data-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crunchbase-data.png
layout: provider
mcp_servers:
- description: 'Crunchbase ships a first-party REMOTE MCP server at https://mcp.crunchbase.com over Streamable HTTP, authenticated with OAuth 2.1 + PKCE against the user''s own Crunchbase account. It is not a wrapper '
  name: Crunchbase
  slug: crunchbase
modified: '2026-08-14'
name: Crunchbase
nav: Providers
network: true
overview: 'Crunchbase publishes 6 API contracts indexed on the [APIs.io](https://apis.io/) network, including Autocomplete API, Deleted Entities API, Entity API, and 3 more. Tagged areas include Company Data, Web Intelligence, Funding Data, Firmographics, and B2B Data.


  The Crunchbase catalog on APIs.io includes 1 Spectral governance ruleset.


  Crunchbase''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, changelog, and 43 more developer resources.'
plans:
- name: Crunchbase Plans Pricing
  plan_count: 8
  slug: crunchbase-data-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Crunchbase Rate Limits
  slug: crunchbase-data-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Crunchbase API Rules
  rule_count: 57
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 7
  slug: crunchbase-data-rules
scopes:
- name: Crunchbase Scopes
  scope_count: 2
  slug: crunchbase-data-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 60.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.9
  coverage:
    artifact_dirs: 39
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 52.9
    developer_ergonomics: 57.6
    discoverability: 80.0
    operational_transparency: 57.1
  previous_composite: 60.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 60.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/crunchbase-data/crunchbase-data-2026-07-25T210816.png
security:
- kind: authentication
  name: Crunchbase Authentication
  slug: crunchbase-data-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Crunchbase Domain Security
  slug: crunchbase-data-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Crunchbase Vulnerability Disclosure
  slug: crunchbase-data-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: Read Crunchbase predictions and insights safely
  slug: crunchbase-data-read-predictions-and-insights
- name: Resolve and enrich a company with Crunchbase
  slug: crunchbase-data-resolve-and-enrich-a-company
- name: Screen recent funding rounds with Crunchbase Search
  slug: crunchbase-data-screen-funding-rounds
- name: Keep a local Crunchbase mirror reconciled
  slug: crunchbase-data-sync-and-reconcile-deletions
slug: crunchbase-data
tags:
- Company Data
- Web Intelligence
- Funding Data
- Firmographics
- B2B Data
- Investor Data
- Reference Data
- Private Markets
- Predictions
- Market Insights
- MCP
- Fortune 1000
- Startups
website: https://www.crunchbase.com
---
