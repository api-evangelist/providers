---
access_model:
  confidence: high
  label: Contract-only · Sales-gated onboarding
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - docs
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: First Street Agentic Access
  operation_count: 3
  slug: first-street-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: The Climate Risk API provides physical climate risk data globally, delivering property-level insights into hazards including flood, wildfire, heat, wind, and air quality.
  name: First Street Climate Risk API
  slug: climate-risk
- description: The Enterprise API offers aggregated climate risk views for portfolios, enabling enterprise users to assess risk across multiple properties and geographic regions.
  name: First Street Enterprise API
  slug: enterprise
- description: The Raster Map API delivers visual raster layers of climate perils for mapping and visualization use cases.
  name: First Street Raster Map API
  slug: raster-map
- baseURL: https://api.firststreet.org
  baseurl_source: declared
  description: The Enterprise API from First Street — 1 operation(s) for enterprise.
  name: First Street Enterprise API
  phrasing_intents:
  - id: enterpriseGraphql
    intent: Run a portfolio-level climate risk query
    question: How do I run a portfolio-level climate risk query against my properties?
  phrasing_ops: 1
  slug: first-street-enterprise-api
- baseURL: https://api.firststreet.org
  baseurl_source: declared
  description: The Maps API from First Street — 1 operation(s) for maps.
  name: First Street Maps API
  phrasing_intents:
  - id: getRasterTile
    intent: Get a climate risk map tile
    question: Can I fetch a map tile showing flood risk for a location?
  phrasing_ops: 1
  slug: first-street-maps-api
- description: 'Hosted, remote Model Context Protocol server exposing the Climate Risk API to agents over Streamable HTTP. Ten tools with real JSON Schema inputs — property lookup by address, coordinate or Place ID, '
  name: First Street MCP Server
  slug: mcp
- baseURL: https://api.firststreet.org
  baseurl_source: declared
  description: The Graph QL API from First Street — 1 operation(s) for graph ql.
  name: First Street Graph QL API
  phrasing_intents:
  - id: climateRiskGraphql
    intent: Run a GraphQL query against the climate risk API
    question: How do I run a GraphQL query against the climate risk API?
  phrasing_ops: 1
  slug: first-street-graph-ql-api
artifact_total: 25
collections:
- collection_type: open
  name: First Street Enterprise API
  slug: open-first-street-enterprise-api
- collection_type: open
  name: First Street Enterprise Graphql API
  slug: open-first-street-graphql-api
- collection_type: open
  name: First Street Enterprise Maps API
  slug: open-first-street-maps-api
- collection_type: open
  name: First Street API
  slug: open-first-street
common:
- group: other
  href: https://artifacts.apis.io/first-street/overlays/first-street-graphql-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/first-street-graphql-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/first-street/agentic-access/first-street-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/first-street-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/first-street/security/first-street-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/first-street-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/first-street/security/first-street-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/first-street-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/first-street/security/first-street-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/first-street-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/first-street/authentication/first-street-authentication.yml
  title: ''
  type: Authentication
  url: authentication/first-street-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FirstStreet
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/first-street
- group: company
  title: ''
  type: Website
  url: https://firststreet.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.firststreet.org/api
- group: agent
  href: https://artifacts.apis.io/first-street/mcp/first-street-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/first-street-mcp.yml
- group: build
  href: https://artifacts.apis.io/first-street/mcp/first-street-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/first-street-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/first-street/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/first-street/llms/first-street-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/first-street-llms.txt
- group: build
  href: https://artifacts.apis.io/first-street/packages/first-street-packages.yml
  title: ''
  type: Packages
  url: packages/first-street-packages.yml
- group: build
  href: https://artifacts.apis.io/first-street/packages/first-street-packages.yml
  title: ''
  type: SDKs
  url: packages/first-street-packages.yml
- group: design
  href: https://artifacts.apis.io/first-street/conventions/first-street-conventions.yml
  title: ''
  type: Conventions
  url: conventions/first-street-conventions.yml
- group: design
  href: https://artifacts.apis.io/first-street/errors/first-street-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/first-street-error-codes.yml
- group: design
  href: https://artifacts.apis.io/first-street/data-model/first-street-data-model.yml
  title: ''
  type: DataModel
  url: data-model/first-street-data-model.yml
- group: design
  href: https://artifacts.apis.io/first-street/lifecycle/first-street-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/first-street-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.firststreet.org/
- group: operate
  href: https://artifacts.apis.io/first-street/changelog/first-street-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/first-street-changelog.yml
- group: design
  href: https://artifacts.apis.io/first-street/conformance/first-street-conformance.yml
  title: ''
  type: Conformance
  url: conformance/first-street-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.firststreet.org/
- group: auth
  title: ''
  type: Security
  url: https://docs.firststreet.org/api/security
- group: start
  href: https://artifacts.apis.io/first-street/sandbox/first-street-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/first-street-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/first-street/rate-limits/first-street-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/first-street-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/first-street/plans/first-street-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/first-street-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/first-street/finops/first-street-finops.yml
  title: ''
  type: FinOps
  url: finops/first-street-finops.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.firststreet.org/api
- group: docs
  title: ''
  type: APIReference
  url: https://docs.firststreet.org/api/available-api/graphql-apis
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.firststreet.org/api/climate-risk-api/getting-started
- group: operate
  title: ''
  type: Support
  url: mailto:api@firststreet.org
- group: company
  title: ''
  type: Blog
  url: https://firststreet.org/insights
- group: commercial
  title: ''
  type: Pricing
  url: https://firststreet.org/pricing
- group: start
  title: ''
  type: Login
  url: https://firststreet.org/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.msci.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://firststreet.org/privacy-policy
- group: other
  href: https://artifacts.apis.io/first-street/privacy/first-street-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/first-street-privacy-policy.yml
created: '2025-03-01'
description: 'First Street is the physical climate risk data and analytics company behind the Risk Factor property reports, acquired by MSCI on 2026-08-03. It models flood, wildfire, wind, heat, cold, drought and air quality at property level anywhere on Earth using peer-reviewed, physics-based methods rather than historical claims data, and exposes that model through three APIs: a global Climate Risk GraphQL API, an Enterprise GraphQL API for portfolio-level exposure, scenario analysis and adaptation cost-benefit, and a Raster Map tile API for visualising perils on a map. It also runs a hosted MCP server so agents can query property climate risk directly. Access to every surface, and to individual fields within the GraphQL schemas, is granted by contract.'
finops:
- has_sources: true
  method: derived
  name: First Street Finops
  primary_unit: ''
  service_category: ''
  slug: first-street-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/first-street.png
layout: provider
mcp_servers:
- description: 'First Street publishes a hosted, remote MCP server that exposes the Climate Risk API (property-level physical climate risk: flood, wildfire, wind, heat, cold, drought) to agents over Streamable HTTP. '
  name: First Street MCP Server
  slug: firststreet
modified: '2026-09-10'
name: First Street
nav: Providers
network: true
overview: 'First Street publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Enterprise API, Maps API, Graph QL API, and 4 more. Tagged areas include Climate, Risk Management, Environment, Modeling, and Geospatial.


  The First Street catalog on APIs.io includes 1 Spectral governance ruleset.


  First Street''s developer surface includes authentication, documentation, changelog, sandbox, API reference, getting-started guide, support, and 32 more developer resources.'
plans:
- name: First Street Plans Pricing
  plan_count: 0
  slug: first-street-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: First Street Rate Limits
  slug: first-street-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: First Street API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: first-street-rules
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.18
      facet: regulatory
      mean: 16.6
      score: 24.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.97
  coverage:
    artifact_dirs: 36
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 57.9
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 59.5
  previous_composite: 56.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/first-street/first-street-2026-06-20T181242.png
security:
- kind: authentication
  name: First Street Authentication
  slug: first-street-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: First Street Domain Security
  slug: first-street-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: First Street Vulnerability Disclosure
  slug: first-street-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: First Street Trust Center
  slug: first-street-trust-center
  summary_line: SOC 2 Type II
skill_count: 4
skills:
- name: Price climate adaptations for a property
  slug: first-street-adaptation-cost-benefit
  url: https://artifacts.apis.io/first-street/skills/first-street-adaptation-cost-benefit.md
- name: Run a portfolio through the Enterprise API
  slug: first-street-portfolio-project
  url: https://artifacts.apis.io/first-street/skills/first-street-portfolio-project.md
- name: Look up property-level climate risk
  slug: first-street-property-climate-risk
  url: https://artifacts.apis.io/first-street/skills/first-street-property-climate-risk.md
- name: Serve First Street climate raster tiles
  slug: first-street-raster-map-tiles
  url: https://artifacts.apis.io/first-street/skills/first-street-raster-map-tiles.md
slug: first-street
tags:
- Climate
- Risk Management
- Environment
- Modeling
- Geospatial
- Insurance
- Real Estate
- Data
- GraphQL
- Mapping
website: https://firststreet.org/
---
