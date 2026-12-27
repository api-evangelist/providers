---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Matchory Discovery API exposes the resolved-and-enriched supplier data layer — verified supplier profiles, MatchoryID identity resolution, portfolio consolidation, risk signals, and market intelli
  name: Matchory Discovery API
  slug: matchory-discovery-api
artifact_total: 10
asyncapis:
- description: ''
  name: Matchory Webhooks
  slug: matchory-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/matchory/security/matchory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matchory-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://matchory.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://matchory.com/en/technology
- group: docs
  title: ''
  type: Documentation
  url: https://matchory.com/en/mcp
- group: start
  title: ''
  type: Login
  url: https://discovery.matchory.com/auth/signin
- group: start
  title: ''
  type: SignUp
  url: https://matchory.com/en/book-a-demo
- group: commercial
  title: ''
  type: Pricing
  url: https://matchory.com/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://matchory.com/en/gtc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://matchory.com/en/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/matchory
- group: agent
  href: https://artifacts.apis.io/matchory/mcp/matchory-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/matchory-mcp.yml
- group: auth
  href: https://artifacts.apis.io/matchory/authentication/matchory-authentication.yml
  title: ''
  type: Authentication
  url: authentication/matchory-authentication.yml
- group: auth
  href: https://artifacts.apis.io/matchory/scopes/matchory-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/matchory-scopes.yml
- group: other
  href: https://artifacts.apis.io/matchory/well-known/matchory-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/matchory-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/matchory/well-known/matchory-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/matchory-well-known.yml
- group: design
  href: https://artifacts.apis.io/matchory/asyncapi/matchory-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/matchory-webhooks.yml
- group: design
  href: https://artifacts.apis.io/matchory/conformance/matchory-conformance.yml
  title: ''
  type: Conformance
  url: conformance/matchory-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://matchory.com/en/technology
- group: agent
  href: https://artifacts.apis.io/matchory/llms/matchory-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/matchory-llms.txt
- group: build
  href: https://artifacts.apis.io/matchory/packages/matchory-packages.yml
  title: ''
  type: Packages
  url: packages/matchory-packages.yml
- group: commercial
  href: https://artifacts.apis.io/matchory/plans/matchory-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/matchory-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/matchory/rate-limits/matchory-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/matchory-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/matchory/lifecycle/matchory-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/matchory-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/matchory/conventions/matchory-conventions.yml
  title: ''
  type: Conventions
  url: conventions/matchory-conventions.yml
- group: other
  href: https://artifacts.apis.io/matchory/well-known/matchory-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/matchory-robots.txt
- group: company
  title: ''
  type: Blog
  url: https://matchory.com/en/newsroom
- group: operate
  title: ''
  type: Support
  url: https://matchory.com/en/contact-us
- group: commercial
  href: https://artifacts.apis.io/matchory/terms/matchory-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/matchory-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/matchory/privacy/matchory-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/matchory-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/matchory/compliance/matchory-compliance.yml
  title: ''
  type: Attestations
  url: compliance/matchory-compliance.yml
- group: other
  href: https://artifacts.apis.io/matchory/eligibility/matchory-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/matchory-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/matchory/ai-preferences/matchory-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/matchory-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/matchory/data-license/matchory-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/matchory-data-license.yml
coverage:
  checked: '2026-08-14'
  detail: Matchory markets a REST API, a GraphQL endpoint, webhooks and a first-party MCP server on matchory.com/en/technology, but the developer reference and every machine-readable contract live inside the authenticated discovery.matchory.com tenant — MCP tools/list returns HTTP 401 invalid_token, no OpenAPI exists on any host, and the advertised GraphQL endpoint has no publicly reachable location (POST /graphql answers 405 from the SPA catch-all).
  evidence:
  - status: 401
    url: https://discovery.matchory.com/mcp
  - status: 404
    url: https://api.matchory.com/openapi.json
  - status: 404
    url: https://matchory.com/openapi.json
  - status: 405
    url: https://discovery.matchory.com/graphql
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: Matchory (Matchory GmbH) is a Munich-based supplier data platform for enterprise procurement. It resolves fragmented, duplicated supplier records from spreadsheets and ERP systems into a single stable identity — the MatchoryID — with 90%+ accuracy, then continuously enriches each supplier with verified profiles, market intelligence, and five-dimension risk signals (financial, country, supply-chain, compliance, ESG) drawn from a database of 15M+ verified global suppliers. Procurement teams and AI agents reach the data through a web UI, a REST/GraphQL API, webhooks, and a first-party OAuth-protected Model Context Protocol (MCP) server, letting assistants such as Claude and Microsoft Copilot ground answers in source-traceable, confidence-scored supplier data. The platform is EU-sovereign — hosted in Germany, GDPR-compliant, and ISO 27001 certified — and is used by enterprise procurement organizations including Bosch, Kärcher, Deutsche Bahn, E.ON, DMG Mori, and Trumpf.
finops:
- has_sources: true
  method: derived
  name: Matchory Finops
  primary_unit: ''
  service_category: ''
  slug: matchory-finops
  template: true
image: https://cdn.prod.website-files.com/6784f7971856e0304b40e3de/679028bece9dccdfc4e67c4e_favicon.svg
layout: provider
mcp_servers:
- description: ''
  name: Matchory MCP Server
  slug: mcp
- description: First-party, remote Model Context Protocol server exposing Matchory's resolved-and-enriched supplier intelligence layer (verified supplier profiles, MatchoryID identity resolution, risk signals, portf
  name: Matchory MCP Server
  slug: matchory
modified: '2026-08-14'
name: Matchory
nav: Providers
network: true
overview: 'Matchory is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Procurement, Supplier Discovery, Sourcing, and Supply Chain.


  The Matchory catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Matchory''s developer surface includes documentation, signup flow, pricing, authentication, engineering blog, support, and 27 more developer resources.'
plans:
- name: Matchory Plans Pricing
  plan_count: 3
  slug: matchory-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Matchory Rate Limits
  slug: matchory-rate-limits
scopes:
- name: Matchory Scopes
  scope_count: 4
  slug: matchory-scopes
  summary_line: 4 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.28
      facet: regulatory
      mean: 15.1
      score: 37.0
      weight: 0.15
    base: 45.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.15
  coverage:
    artifact_dirs: 29
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 49.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/matchory/matchory-2026-07-25T230348.png
security:
- kind: authentication
  name: Matchory Authentication
  slug: matchory-authentication
  summary_line: oauth2/openIdConnect/apiKey/saml · 4 schemes
- kind: domain-security
  name: Matchory Domain Security
  slug: matchory-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: matchory
tags:
- Company
- Procurement
- Supplier Discovery
- Sourcing
- Supply Chain
- Data Enrichment
- Entity Resolution
- Market Intelligence
- Risk Management
- MCP
website: https://matchory.com
---
