---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.3
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Hydro-Québec Agentic Access
  operation_count: 32
  slug: hydro-quebec-agentic-access
  summary_line: 32 operations
api_count: 2
apis:
- description: The legacy Opendatasoft Search API v1 still served on the Hydro-Québec open data portal. Verified live and anonymous on 2026-07-27 — GET /api/datasets/1.0/search/ returned HTTP 200 with all 26 dataset
  name: Hydro-Québec Open Data Search API v1
  slug: hydro-quebec-open-data-search-api-v1
- baseURL: https://donnees.hydroquebec.com/api/explore/v2.1
  baseurl_source: declared
  conformant_ops: 0
  description: API to enumerate datasets
  name: Hydro-Québec Catalog API
  slug: hydro-quebec-catalog-api
- baseURL: https://donnees.hydroquebec.com/api/explore/v2.1
  baseurl_source: declared
  conformant_ops: 3
  description: API to work on records
  name: Hydro-Québec Dataset API
  slug: hydro-quebec-dataset-api
artifact_total: 18
collections:
- collection_type: open
  name: Explore API
  slug: open-hydro-quebec-open-data-explore-api-v2-0
- collection_type: open
  name: Explore API
  slug: open-hydro-quebec-open-data-explore-api-v2-1
common:
- group: other
  href: https://artifacts.apis.io/hydro-quebec/capabilities/hydro-quebec-capability-edges.yml
  title: Hydro-Québec Business Capability Map
  type: CapabilityMap
  url: capabilities/hydro-quebec-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/hydro-quebec/overlays/hydro-quebec-open-data-explore-api-v2-1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hydro-quebec-open-data-explore-api-v2-1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/hydro-quebec/overlays/hydro-quebec-open-data-explore-api-v2-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hydro-quebec-open-data-explore-api-v2-0-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hydro-quebec/agentic-access/hydro-quebec-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hydro-quebec-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hydro-quebec/security/hydro-quebec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hydro-quebec-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hydro-quebec/authentication/hydro-quebec-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hydro-quebec-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.hydroquebec.com/
- group: start
  title: ''
  type: Portal
  url: https://donnees.hydroquebec.com/pages/accueil/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://donnees.hydroquebec.com/pages/accueil/
- group: docs
  title: ''
  type: Documentation
  url: https://www.hydroquebec.com/documents-data/open-data/
- group: docs
  title: ''
  type: APIReference
  url: https://donnees.hydroquebec.com/api/v2/console
- group: start
  title: ''
  type: GettingStarted
  url: https://help.opendatasoft.com/apis/ods-explore-v2/explore_v2.1.html#section/Getting-Started
- group: operate
  title: ''
  type: Support
  url: https://www.hydroquebec.com/sefco2016/en/open-data-contact-us.html
- group: company
  title: ''
  type: Blog
  url: https://news.hydroquebec.com/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hydroquebec.com/terms-confidentiality.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hydroquebec.com/documents-data/act-respecting-access/protection-personal-information/
- group: other
  title: ''
  type: Licensing
  url: https://www.hydroquebec.com/documents-data/open-data/licence.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hydro-quebec
- group: build
  href: https://artifacts.apis.io/hydro-quebec/packages/hydro-quebec-packages.yml
  title: ''
  type: Packages
  url: packages/hydro-quebec-packages.yml
- group: agent
  href: https://artifacts.apis.io/hydro-quebec/well-known/hydro-quebec-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hydro-quebec-well-known.yml
- group: auth
  href: https://artifacts.apis.io/hydro-quebec/well-known/hydro-quebec-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hydro-quebec-security.txt
- group: agent
  href: https://artifacts.apis.io/hydro-quebec/mcp/hydro-quebec-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hydro-quebec-mcp.yml
- group: build
  href: https://artifacts.apis.io/hydro-quebec/mcp/hydro-quebec-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hydro-quebec-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hydro-quebec/llms/hydro-quebec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hydro-quebec-llms.txt
- group: design
  href: https://artifacts.apis.io/hydro-quebec/conformance/hydro-quebec-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hydro-quebec-conformance.yml
- group: design
  href: https://artifacts.apis.io/hydro-quebec/errors/hydro-quebec-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hydro-quebec-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hydro-quebec/lifecycle/hydro-quebec-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hydro-quebec-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.huwise.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://help.opendatasoft.com/apis/ods-explore-v2/explore_v2.1.html#section/Introduction/v2.1-Changelog
- group: operate
  href: https://artifacts.apis.io/hydro-quebec/changelog/hydro-quebec-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hydro-quebec-changelog.yml
- group: auth
  href: https://artifacts.apis.io/hydro-quebec/scopes/hydro-quebec-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hydro-quebec-scopes.yml
- group: design
  href: https://artifacts.apis.io/hydro-quebec/conventions/hydro-quebec-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hydro-quebec-conventions.yml
- group: design
  href: https://artifacts.apis.io/hydro-quebec/conventions/hydro-quebec-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hydro-quebec-conventions.yml
- group: operate
  href: https://artifacts.apis.io/hydro-quebec/rate-limits/hydro-quebec-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hydro-quebec-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/hydro-quebec/sandbox/hydro-quebec-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hydro-quebec-sandbox.yml
- group: design
  href: https://artifacts.apis.io/hydro-quebec/components/hydro-quebec-components.yml
  title: ''
  type: Components
  url: components/hydro-quebec-components.yml
- group: design
  href: https://artifacts.apis.io/hydro-quebec/data-model/hydro-quebec-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hydro-quebec-data-model.yml
- group: auth
  href: https://artifacts.apis.io/hydro-quebec/security/hydro-quebec-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hydro-quebec-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://donnees.hydroquebec.com/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/hydro-quebec/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/hydro-quebec/terms/hydro-quebec-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hydro-quebec-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hydro-quebec/privacy/hydro-quebec-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hydro-quebec-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/hydro-quebec/data-license/hydro-quebec-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hydro-quebec-data-license.yml
created: '2026-07-27'
description: Hydro-Québec is the government-owned Crown corporation that generates, transmits and distributes almost all of the electricity consumed in Québec, Canada — a vertically integrated, near-monopoly utility running one of the largest hydroelectric fleets in the world and serving roughly 4.6 million customer accounts across the province. It sits at every point of the value chain at once, as generator, transmission owner, distributor and retailer, plus a cross-border exporter into the New England and New York markets. Its API posture is a clean split. Market and grid data is genuinely open — a public Opendatasoft-powered portal at donnees.hydroquebec.com serves 26 datasets (electricity demand and generation, imports and exports, outages, GHG emission factors, hydrometric and weather data, winter peak demand events, vegetation control) through a documented, anonymously callable REST API with a machine-readable OpenAPI 3.0.3 description and a DCAT catalog export, licensed CC BY-NC 4.0.
  Consumer data is closed — there is no documented customer-facing API, no Green Button Download My Data or Connect My Data service, and no third-party consent flow; a customer's own usage is reachable only by logging into the Espace client web portal. Québec has no consumer energy data right. Ontario's Green Button regulation (O. Reg. 633/21 under the Electricity Act, 1998) is province-specific and does not bind Hydro-Québec, and Canada has no national equivalent to Australia's Consumer Data Right energy regime. Open market data, closed consumer data, no mandate.
image: https://hydroquebec.opendatasoft.com/assets/theme_image/hq-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at gateway.pipeworx.io over HTTP; 46 tools listed.
  name: Hydro-Québec MCP Server
  slug: opendatasoft
modified: '2026-07-27'
name: Hydro-Québec
nav: Providers
network: true
overview: 'Hydro-Québec publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Catalog API, Dataset API, and 1 more. Tagged areas include Energy, Canada, Utilities, Electricity, and Grid.


  The Hydro-Québec catalog on APIs.io includes 1 Spectral governance ruleset.


  Hydro-Québec''s developer surface includes authentication, developer portal, documentation, API reference, getting-started guide, support, engineering blog, and 36 more developer resources.'
random_paper: 24
rate_limits:
- limit_count: 1
  name: Hydro-Québec Rate Limits
  slug: hydro-quebec-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Hydro-Québec API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 2
  slug: hydro-quebec-rules
scopes:
- name: Hydro-Québec Scopes
  scope_count: 1
  slug: hydro-quebec-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 13.2
      score: 34.8
      weight: 0.15
    base: 51.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.02
  coverage:
    artifact_dirs: 36
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.7
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 63.7
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 59.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 34.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/hydro-quebec/hydro-quebec-2026-08-07T170514.png
security:
- kind: authentication
  name: Hydro-Québec Authentication
  slug: hydro-quebec-authentication
  summary_line: none/apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Hydro-Québec Domain Security
  slug: hydro-quebec-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hydro-Québec Vulnerability Disclosure
  slug: hydro-quebec-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 5
skills:
- name: Bulk export a Hydro-Québec dataset
  slug: hydro-quebec-bulk-export
- name: Compute Québec electricity carbon intensity
  slug: hydro-quebec-carbon-intensity
- name: Discover Hydro-Québec open datasets
  slug: hydro-quebec-discover-datasets
- name: Query Québec electricity demand and generation
  slug: hydro-quebec-query-demand-and-generation
- name: Track Hydro-Québec outages and winter peak events
  slug: hydro-quebec-track-outages-and-peak-events
slug: hydro-quebec
tags:
- Energy
- Canada
- Utilities
- Electricity
- Grid
- Energy Markets
- Renewables
- Open Data
- Demand Response
- Carbon
website: https://www.hydroquebec.com/
---
