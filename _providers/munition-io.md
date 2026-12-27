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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 61
  human_in_the_loop: 2
  name: Munition Agentic Access
  operation_count: 115
  slug: munition-io-agentic-access
  summary_line: 115 operations · 61 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.munition.io
  baseurl_source: declared
  description: The Account API from Munition, for account.
  name: Munition Account API
  slug: munition-io-account-api
- baseURL: https://api.munition.io
  baseurl_source: declared
  description: The Airports API from Munition, for airports.
  name: Munition Airports API
  slug: munition-io-airports-api
- baseURL: https://api.munition.io
  baseurl_source: declared
  description: The Billing API from Munition, for billing.
  name: Munition Billing API
  slug: munition-io-billing-api
- baseURL: https://api.munition.io
  baseurl_source: declared
  description: The Discovery API from Munition, for discovery.
  name: Munition Discovery API
  slug: munition-io-discovery-api
- baseURL: https://api.munition.io
  baseurl_source: declared
  description: The Files API from Munition, for files.
  name: Munition Files API
  slug: munition-io-files-api
- baseURL: https://api.munition.io
  baseurl_source: declared
  description: The Flights API from Munition, for flights.
  name: Munition Flights API
  slug: munition-io-flights-api
- baseURL: https://api.munition.io
  baseurl_source: declared
  description: The Forms API from Munition, for forms.
  name: Munition Forms API
  slug: munition-io-forms-api
- baseURL: https://api.munition.io
  baseurl_source: declared
  description: The Proxy API from Munition, for proxy.
  name: Munition Proxy API
  slug: munition-io-proxy-api
- baseURL: https://api.munition.io
  baseurl_source: declared
  description: The Render API from Munition, for render.
  name: Munition Render API
  slug: munition-io-render-api
- baseURL: https://api.munition.io
  baseurl_source: declared
  description: The Upload API from Munition, for upload.
  name: Munition Upload API
  slug: munition-io-upload-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/munition-io/agentic-access/munition-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/munition-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/munition-io/rate-limits/munition-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/munition-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/munition-io/plans/munition-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/munition-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/munition-io/rules/munition-io-rules.yml
  title: ''
  type: Spectral
  url: rules/munition-io-rules.yml
- group: design
  href: https://artifacts.apis.io/munition-io/json-ld/munition-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/munition-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/munition-io/vocabulary/munition-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/munition-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/munition-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/munition-io/data-model/munition-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/munition-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/munition-io/conventions/munition-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/munition-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/munition-io/conventions/munition-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/munition-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/munition-io/lifecycle/munition-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/munition-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/munition-io/errors/munition-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/munition-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/munition-io/conformance/munition-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/munition-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/munition-io/overlays/munition-io-agent-payment-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/munition-io-agent-payment-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/munition-io/llms/munition-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/munition-io-llms.txt
- group: build
  href: https://artifacts.apis.io/munition-io/mcp/munition-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/munition-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/munition-io/mcp/munition-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/munition-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/munition-io/well-known/munition-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/munition-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/munition-io/hosts/munition-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/munition-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/munition-io/integrations/munition-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/munition-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/munition-io/vendors/munition-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/munition-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/munition-io/packages/munition-io-packages.yml
  title: ''
  type: SDKs
  url: packages/munition-io-packages.yml
- group: build
  href: https://artifacts.apis.io/munition-io/packages/munition-io-packages.yml
  title: ''
  type: Packages
  url: packages/munition-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/munition-io/authentication/munition-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/munition-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/munition-io/security/munition-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/munition-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://munition.io/
- group: docs
  title: ''
  type: Documentation
  url: https://munition.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://munition.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://munition.io/connect.md
- group: commercial
  title: ''
  type: Pricing
  url: https://munition.io/pricing
- group: company
  title: ''
  type: About
  url: https://munition.io/about
- group: agent
  title: ''
  type: LLMsTxt
  url: https://munition.io/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://munition.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://munition.io/privacy
created: '2026-12-25'
description: Munition is agentic x402 infrastructure published by Benjamin Martin (France) for small pay-per-call services used by AI agents and their developers. Its API at api.munition.io and its MCP server (remote Streamable HTTP at api.munition.io/mcp or the local @munition/mcp npm package) expose temporary public file uploads, HTML to PDF rendering, web search and page-reading proxies, and live flight and airport search, paid in USDC through x402 or MPP from anonymous accounts with per-account wallets on Base, Polygon, Arbitrum and Solana. The consumer site also offers AI study tools such as summaries, flashcards and quizzes that work in ChatGPT or Claude.
image: https://munition.io/logo.png
json_schemas:
- name: DirectUploadInput
  property_count: 7
  slug: munition-io-direct-upload-input
- name: ExaSearchInput
  property_count: 9
  slug: munition-io-exa-search-input
- name: FlightOfferDetailsOutput
  property_count: 10
  slug: munition-io-flight-offer-details-output
- name: FormCloseOutput
  property_count: 1
  slug: munition-io-form-close-output
- name: FormCreateInput
  property_count: 5
  slug: munition-io-form-create-input
- name: FormResponsesOutput
  property_count: 3
  slug: munition-io-form-responses-output
- name: SearchFlightsInput
  property_count: 12
  slug: munition-io-search-flights-input
- name: SearchFlightsOutput
  property_count: 3
  slug: munition-io-search-flights-output
jsonld:
- class_count: 44
  name: Munition Io Context
  property_count: 113
  slug: munition-io-context
layout: provider
mcp_servers:
- description: 'Official Munition MCP server: web search/page reading (Exa, Firecrawl, Serper proxies), HTML to PDF, temporary public file upload, hosted forms, and flight/airport search, paid in USDC from an anonymo'
  name: Munition MCP Server
  slug: munition-mcp-server
modified: '2026-12-25'
name: Munition
nav: Providers
network: true
overview: 'Munition publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Airports API, Billing API, and 7 more. Tagged areas include Company, AI Agents, MCP, x402, and Payments.


  The Munition catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Munition''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, and 29 more developer resources.'
plans:
- name: Munition Plans Pricing
  plan_count: 12
  slug: munition-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Munition Rate Limits
  slug: munition-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Munition API Rules
  rule_count: 56
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 11
  slug: munition-io-rules
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 19.5
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.75
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 76.7
    developer_ergonomics: 48.3
    discoverability: 91.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Munition Authentication
  slug: munition-io-authentication
  summary_line: http/payment-header/oauth2 · 5 schemes
- kind: domain-security
  name: Munition Domain Security
  slug: munition-io-domain-security
  summary_line: TLSv1.3
skill_count: 4
skills:
- name: munition-io-google-results
  slug: munition-io-google-results
  url: https://artifacts.apis.io/munition-io/skills/munition-io-google-results.md
- name: munition-io-hosted-form
  slug: munition-io-hosted-form
  url: https://artifacts.apis.io/munition-io/skills/munition-io-hosted-form.md
- name: munition-io-research-to-pdf
  slug: munition-io-research-to-pdf
  url: https://artifacts.apis.io/munition-io/skills/munition-io-research-to-pdf.md
- name: munition-io-x402-web-scrape
  slug: munition-io-x402-web-scrape
  url: https://artifacts.apis.io/munition-io/skills/munition-io-x402-web-scrape.md
slug: munition-io
tags:
- Company
- AI Agents
- MCP
- x402
- Payments
- USDC
- File Upload
- PDF Generation
- Web Search
- Flight Search
website: https://munition.io/
---
