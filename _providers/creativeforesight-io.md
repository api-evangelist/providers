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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: Creative Foresight Agentic Access
  operation_count: 34
  slug: creativeforesight-io-agentic-access
  summary_line: 34 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Hosted streamable-HTTP MCP server exposing read-only tools for catalog discovery, observations, vintages, panels, flows, insights, active signals, plain-language asks and curated public briefings; cat
  name: Foresight API MCP Server
  slug: foresight-mcp
- baseURL: https://api.creativeforesight.io
  baseurl_source: declared
  description: 'Free, unauthenticated discovery of what the API covers: the data-source registry, the region hierarchy, and the indicator catalog with per-indicator detail (available regions and date range). Start he'
  name: Creative Foresight Catalog API
  slug: creativeforesight-io-catalog-api
- baseURL: https://api.creativeforesight.io
  baseurl_source: declared
  description: Credential and connectivity checks that touch no data. Ping validates a bearer API key and echoes back the key name.
  name: Creative Foresight Diagnostics API
  slug: creativeforesight-io-diagnostics-api
- baseURL: https://api.creativeforesight.io
  baseurl_source: declared
  description: Directed origin-to-destination flow rows between regions for a given measure and period. When no period is requested the latest available one is used and reported in the response meta.
  name: Creative Foresight Flows API
  slug: creativeforesight-io-flows-api
- baseURL: https://api.creativeforesight.io
  baseurl_source: declared
  description: 'Interpretation layered over the series rather than the raw numbers: deterministic computed facts plus active signals for one indicator, natural-language questions answered with a citation trace, the c'
  name: Creative Foresight Insights API
  slug: creativeforesight-io-insights-api
- baseURL: https://api.creativeforesight.io
  baseurl_source: declared
  description: 'Self-serve key management: rotate or revoke a key with the key itself, or recover a paid key through a single-use token emailed to its billing address. Rotation keeps the same plan, limits, usage, and'
  name: Creative Foresight Keys API
  slug: creativeforesight-io-keys-api
- baseURL: https://api.creativeforesight.io
  baseurl_source: declared
  description: 'Time-series reads over the indicator catalog: full observation history for one indicator, the latest value for one indicator or a batch of up to 20, and aligned multi-indicator panels sharing a single'
  name: Creative Foresight Observations API
  slug: creativeforesight-io-observations-api
- baseURL: https://api.creativeforesight.io
  baseurl_source: declared
  description: Premium detected signals — acceleration, extreme, and trend-break — served either as the intervals currently active or as the full interval history, filterable by indicator, region, type, and strength
  name: Creative Foresight Signals API
  slug: creativeforesight-io-signals-api
- baseURL: https://api.creativeforesight.io
  baseurl_source: declared
  description: 'Ephemeral PDF e-signatures: create an envelope for one to five signers, share each signing link (or have them emailed), follow its status, then download the signed PDF and its audit trail (PDF and JSO'
  name: Creative Foresight Signing API
  slug: creativeforesight-io-signing-api
- baseURL: https://api.creativeforesight.io
  baseurl_source: declared
  description: Self-serve creation of a free-tier live API key. Public and rate-limited per hashed client IP; the raw key is returned once, at creation, and cannot be retrieved again.
  name: Creative Foresight Signup API
  slug: creativeforesight-io-signup-api
artifact_total: 29
common:
- group: auth
  href: https://artifacts.apis.io/creativeforesight-io/well-known/creativeforesight-io-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/creativeforesight-io-www-security.txt
- group: build
  href: https://artifacts.apis.io/creativeforesight-io/integrations/creativeforesight-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/creativeforesight-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/creativeforesight-io/agentic-access/creativeforesight-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/creativeforesight-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/creativeforesight-io/rate-limits/creativeforesight-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/creativeforesight-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/creativeforesight-io/plans/creativeforesight-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/creativeforesight-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/creativeforesight-io/rules/creativeforesight-io-rules.yml
  title: ''
  type: Spectral
  url: rules/creativeforesight-io-rules.yml
- group: design
  href: https://artifacts.apis.io/creativeforesight-io/json-ld/creativeforesight-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/creativeforesight-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/creativeforesight-io/vocabulary/creativeforesight-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/creativeforesight-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/creativeforesight-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/creativeforesight-io/data-model/creativeforesight-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/creativeforesight-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/creativeforesight-io/changelog/creativeforesight-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/creativeforesight-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/creativeforesight-io/conventions/creativeforesight-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/creativeforesight-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/creativeforesight-io/sandbox/creativeforesight-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/creativeforesight-io-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://creativeforesight.io/abuse
- group: operate
  href: https://artifacts.apis.io/creativeforesight-io/lifecycle/creativeforesight-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/creativeforesight-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/creativeforesight-io/lifecycle/creativeforesight-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/creativeforesight-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/creativeforesight-io/errors/creativeforesight-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/creativeforesight-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/creativeforesight-io/errors/creativeforesight-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/creativeforesight-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/creativeforesight-io/conformance/creativeforesight-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/creativeforesight-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/creativeforesight-io/llms/creativeforesight-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/creativeforesight-io-llms.txt
- group: build
  href: https://artifacts.apis.io/creativeforesight-io/mcp/creativeforesight-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/creativeforesight-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/creativeforesight-io/mcp/creativeforesight-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/creativeforesight-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/creativeforesight-io/well-known/creativeforesight-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/creativeforesight-io-security.txt
- group: auth
  href: https://artifacts.apis.io/creativeforesight-io/well-known/creativeforesight-io-creativeforesight-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/creativeforesight-io-creativeforesight-security.txt
- group: agent
  href: https://artifacts.apis.io/creativeforesight-io/well-known/creativeforesight-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/creativeforesight-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/creativeforesight-io/hosts/creativeforesight-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/creativeforesight-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/creativeforesight-io/vendors/creativeforesight-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/creativeforesight-io-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.creativeforesight.io
- group: auth
  href: https://artifacts.apis.io/creativeforesight-io/authentication/creativeforesight-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/creativeforesight-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.creativeforesight.io/
- group: auth
  href: https://artifacts.apis.io/creativeforesight-io/security/creativeforesight-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/creativeforesight-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/creativeforesight-io/security/creativeforesight-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/creativeforesight-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.creativeforesight.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.creativeforesight.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.creativeforesight.io/guides/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.creativeforesight.io/guides/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.creativeforesight.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.creativeforesight.io/insights
- group: company
  title: ''
  type: BlogRSS
  url: https://www.creativeforesight.io/feed.xml
- group: operate
  title: ''
  type: Community
  url: https://community.creativeforesight.io/
- group: other
  title: ''
  type: X
  url: https://x.com/ThinkForesight
- group: start
  title: ''
  type: SignUp
  url: https://docs.creativeforesight.io/api/signup
created: '2026-12-24'
description: Creative Foresight is a foresight and emerging-technology advisory company that publishes the Foresight API, a REST and hosted MCP service serving economic, demographic and financial time series taken from the agencies that publish them (BLS, BEA, Census Bureau, Federal Reserve Board, Treasury, EIA, IMF, OECD, World Bank and others) plus derived cf:* indicators, revision-history vintages, panels, flows, computed insights, signals, grounded natural-language answers and PDF e-signature envelopes. Access is via a free self-serve API key or anonymous pay-per-request in USDC over x402.
image: https://www.creativeforesight.io/og-image.png
json_schemas:
- name: BriefingDetail
  property_count: 14
  slug: creativeforesight-io-briefing-detail
- name: DataPage
  property_count: 19
  slug: creativeforesight-io-data-page
- name: IndicatorDetail
  property_count: 15
  slug: creativeforesight-io-indicator-detail
- name: LatestObservation
  property_count: 11
  slug: creativeforesight-io-latest-observation
- name: PanelResponse
  property_count: 3
  slug: creativeforesight-io-panel-response
- name: Signal
  property_count: 13
  slug: creativeforesight-io-signal
jsonld:
- class_count: 21
  name: Creativeforesight Io Context
  property_count: 101
  slug: creativeforesight-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.creativeforesight.io requiring an API key; 12 tools listed.
  name: Foresight API MCP Server
  slug: foresight-api-mcp-server
modified: '2026-12-24'
name: Creative Foresight
nav: Providers
network: true
overview: 'Creative Foresight publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Catalog API, Diagnostics API, Flows API, and 7 more. Tagged areas include Company, Economic Data, Time Series, Statistics, and Financial Data.


  The Creative Foresight catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Creative Foresight''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 35 more developer resources.'
plans:
- name: Creative Foresight Plans Pricing
  plan_count: 3
  slug: creativeforesight-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Creative Foresight Rate Limits
  slug: creativeforesight-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Creative Foresight API Rules
  rule_count: 64
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 8
  slug: creativeforesight-io-rules
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.83
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 77.6
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 59.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Creative Foresight Authentication
  slug: creativeforesight-io-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Creative Foresight Domain Security
  slug: creativeforesight-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Creative Foresight Vulnerability Disclosure
  slug: creativeforesight-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: ask-grounded-question
  slug: creativeforesight-io-ask-grounded-question
  url: https://artifacts.apis.io/creativeforesight-io/skills/creativeforesight-io-ask-grounded-question.md
- name: manage-api-key
  slug: creativeforesight-io-manage-api-key
  url: https://artifacts.apis.io/creativeforesight-io/skills/creativeforesight-io-manage-api-key.md
- name: query-economic-indicators
  slug: creativeforesight-io-query-economic-indicators
  url: https://artifacts.apis.io/creativeforesight-io/skills/creativeforesight-io-query-economic-indicators.md
- name: sign-a-pdf
  slug: creativeforesight-io-sign-a-pdf
  url: https://artifacts.apis.io/creativeforesight-io/skills/creativeforesight-io-sign-a-pdf.md
slug: creativeforesight-io
tags:
- Company
- Economic Data
- Time Series
- Statistics
- Financial Data
- MCP
- x402
- Agents
- E-Signature
website: https://www.creativeforesight.io/
---
