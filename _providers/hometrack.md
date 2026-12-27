---
access_model:
  confidence: high
  label: Paid · Commercial agreement required · Documentation and OpenAPI contracts public, data gated behind Auth0 client credentials issued by Hometrack
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - developer-portal
  - api-authentication
  - gateway-probe
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Hometrack Agentic Access
  operation_count: 59
  slug: hometrack-agentic-access
  summary_line: 59 operations · 18 acting
api_count: 6
apis:
- baseURL: https://api.hometrack.com
  baseurl_source: contract
  description: The Authentication API from Hometrack — 2 operation(s) for authentication.
  name: Hometrack Authentication API
  slug: hometrack-authentication-api
- baseURL: https://api.hometrack.com
  baseurl_source: contract
  description: The Brands API from Hometrack — 1 operation(s) for brands.
  name: Hometrack Brands API
  slug: hometrack-brands-api
- baseURL: https://api.hometrack.com/valuation/v2
  baseurl_source: declared
  description: The Broker API from Hometrack — 10 operation(s) for broker.
  name: Hometrack Broker API
  slug: hometrack-broker-api
- baseURL: https://api.hometrack.com/climate
  baseurl_source: contract
  description: The Epc Hometrack API from Hometrack — 1 operation(s) for epc hometrack.
  name: Hometrack Epc Hometrack API
  slug: hometrack-epc-hometrack-api
- baseURL: https://api.hometrack.com/climate
  baseurl_source: contract
  description: The Flood Twinn API from Hometrack — 1 operation(s) for flood twinn.
  name: Hometrack Flood Twinn API
  slug: hometrack-flood-twinn-api
- baseURL: https://api.hometrack.com/climate
  baseurl_source: contract
  description: The Ground Coastalerosion Twinn API from Hometrack — 1 operation(s) for ground coastalerosion twinn.
  name: Hometrack Ground Coastalerosion Twinn API
  slug: hometrack-ground-coastalerosion-twinn-api
- baseURL: https://api.hometrack.com/climate
  baseurl_source: contract
  description: The Ground Subsidence Twinn API from Hometrack — 1 operation(s) for ground subsidence twinn.
  name: Hometrack Ground Subsidence Twinn API
  slug: hometrack-ground-subsidence-twinn-api
- baseURL: https://api.hometrack.com/climate
  baseurl_source: contract
  description: The Ground Terrafirma API from Hometrack — 1 operation(s) for ground terrafirma.
  name: Hometrack Ground Terrafirma API
  slug: hometrack-ground-terrafirma-api
- baseURL: https://api.hometrack.com/valuation/v2
  baseurl_source: declared
  description: The Internal API from Hometrack — 2 operation(s) for internal.
  name: Hometrack Internal API
  slug: hometrack-internal-api
- baseURL: https://api.hometrack.com
  baseurl_source: contract
  description: The Licences API from Hometrack — 1 operation(s) for licences.
  name: Hometrack Licences API
  slug: hometrack-licences-api
- baseURL: https://api.hometrack.com/prh
  baseurl_source: contract
  description: The Organisation API from Hometrack — 16 operation(s) for organisation.
  name: Hometrack Organisation API
  slug: hometrack-organisation-api
- baseURL: https://api.hometrack.com
  baseurl_source: contract
  description: The Partners API from Hometrack — 2 operation(s) for partners.
  name: Hometrack Partners API
  slug: hometrack-partners-api
- baseURL: https://api.hometrack.com
  baseurl_source: contract
  description: The Pvrplugin API from Hometrack — 4 operation(s) for pvrplugin.
  name: Hometrack Pvrplugin API
  slug: hometrack-pvrplugin-api
- baseURL: https://api.hometrack.com
  baseurl_source: contract
  description: The Reporting API from Hometrack — 7 operation(s) for reporting.
  name: Hometrack Reporting API
  slug: hometrack-reporting-api
- baseURL: https://api.hometrack.com/valuation-api/v1
  baseurl_source: contract
  description: The Status API from Hometrack — 1 operation(s) for status.
  name: Hometrack Status API
  slug: hometrack-status-api
- baseURL: https://api.hometrack.com
  baseurl_source: contract
  description: The Trial API from Hometrack — 2 operation(s) for trial.
  name: Hometrack Trial API
  slug: hometrack-trial-api
- baseURL: https://api.hometrack.com/valuation-api/v1
  baseurl_source: contract
  description: The Valuation API from Hometrack — 1 operation(s) for valuation.
  name: Hometrack Valuation API
  slug: hometrack-valuation-api
- baseURL: https://api.hometrack.com
  baseurl_source: contract
  description: The Zoopla API from Hometrack — 1 operation(s) for zoopla.
  name: Hometrack Zoopla API
  slug: hometrack-zoopla-api
artifact_total: 34
collections:
- collection_type: open
  name: Hometrack API Public
  slug: open-hometrack-api-public
- collection_type: open
  name: Broker Avm API
  slug: open-hometrack-broker-avm-api
- collection_type: open
  name: Climate API (v2)
  slug: open-hometrack-climate-api-v2
- collection_type: open
  name: Climate GraphQL
  slug: open-hometrack-climate-graphql-api
- collection_type: open
  name: (PRH) - Core External Client API v2.0
  slug: open-hometrack-prh-core-external-client-api-v2
- collection_type: open
  name: Valuation API
  slug: open-hometrack-valuation-api-v1
common:
- group: other
  href: https://artifacts.apis.io/hometrack/capabilities/hometrack-capability-edges.yml
  title: Hometrack Business Capability Map
  type: CapabilityMap
  url: capabilities/hometrack-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/hometrack/overlays/hometrack-broker-avm-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hometrack-broker-avm-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/hometrack/overlays/hometrack-climate-graphql-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hometrack-climate-graphql-api-overlay.yaml
- group: docs
  title: ''
  type: APIReference
  url: https://developer.hometrack.com/apis
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.hometrack.com/api-changelog
- group: operate
  href: https://artifacts.apis.io/hometrack/changelog/hometrack-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hometrack-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.hometrack.com/
- group: start
  title: ''
  type: Console
  url: https://developer.hometrack.com/apis
- group: design
  href: https://artifacts.apis.io/hometrack/lifecycle/hometrack-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hometrack-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hometrack/conventions/hometrack-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hometrack-conventions.yml
- group: design
  href: https://artifacts.apis.io/hometrack/errors/hometrack-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hometrack-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hometrack/conformance/hometrack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hometrack-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hometrack/well-known/hometrack-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hometrack-well-known.yml
- group: auth
  href: https://artifacts.apis.io/hometrack/scopes/hometrack-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hometrack-scopes.yml
- group: design
  href: https://artifacts.apis.io/hometrack/data-model/hometrack-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hometrack-data-model.yml
- group: design
  href: https://artifacts.apis.io/hometrack/components/hometrack-components.yml
  title: ''
  type: Components
  url: components/hometrack-components.yml
- group: start
  href: https://artifacts.apis.io/hometrack/sandbox/hometrack-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hometrack-sandbox.yml
- group: build
  href: https://artifacts.apis.io/hometrack/packages/hometrack-packages.yml
  title: ''
  type: Packages
  url: packages/hometrack-packages.yml
- group: agent
  href: https://artifacts.apis.io/hometrack/mcp/hometrack-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/hometrack-mcp.yml
- group: build
  href: https://artifacts.apis.io/hometrack/mcp/hometrack-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hometrack-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hometrack/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/hometrack/llms/hometrack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hometrack-llms.txt
- group: agent
  href: https://artifacts.apis.io/hometrack/agentic-access/hometrack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hometrack-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hometrack/security/hometrack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hometrack-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hometrack/authentication/hometrack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hometrack-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.hometrack.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.hometrack.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hometrack.com/apis
- group: auth
  title: ''
  type: Authentication
  url: https://developer.hometrack.com/api-authentication
- group: other
  href: https://artifacts.apis.io/hometrack/authentication/hometrack-auth0-openid-configuration.json
  title: ''
  type: OpenIDConnectDiscovery
  url: authentication/hometrack-auth0-openid-configuration.json
- group: start
  title: ''
  type: SignUp
  url: https://developer.hometrack.com/signup
- group: other
  title: ''
  type: SignIn
  url: https://developer.hometrack.com/signin
- group: operate
  title: ''
  type: ContactUs
  url: https://www.hometrack.com/contact-us/
- group: company
  title: ''
  type: About
  url: https://www.hometrack.com/about/
- group: company
  title: ''
  type: Blog
  url: https://www.hometrack.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.hometrack.com/feed/
- group: operate
  title: ''
  type: PressReleases
  url: https://www.hometrack.com/press-releases/
- group: company
  title: ''
  type: Newsroom
  url: https://www.hometrack.com/newsroom/uk-house-price-index/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hometrack.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hometrack.com/privacy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.hometrack.com/iso-27001/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Hometrack
- group: company
  title: ''
  type: LinkedIn
  url: https://uk.linkedin.com/company/hometrack
- group: commercial
  href: https://artifacts.apis.io/hometrack/terms/hometrack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hometrack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hometrack/privacy/hometrack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hometrack-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/hometrack/deprecation/hometrack-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/hometrack-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/hometrack/compliance/hometrack-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hometrack-compliance.yml
- group: other
  href: https://artifacts.apis.io/hometrack/eligibility/hometrack-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hometrack-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hometrack/data-license/hometrack-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hometrack-data-license.yml
created: '2026-07-26'
description: 'Hometrack is a United Kingdom property data, valuation and risk-decisioning company, founded in 1999 and now part of Houseful — the Silver Lake-owned group that also owns Zoopla, PrimeLocation, Alto and Jupix. It launched its automated valuation model in 2002 and says it now runs more than 50 million valuations a year, that 18 of the top 20 UK mortgage lenders use its AVM in their origination processes, and that it was the first AVM accredited by Moody''s, Standard & Poor''s and Fitch. It is a founding member of the European AVM Alliance. In the UK value chain it does not sit on the listings side at all: with no MLS in this market, residential listings are controlled by Rightmove and Zoopla and reach them through agency CRM software, while Hometrack sits on the lending and risk side — valuation, comparables, climate and property risk data, surveyor allocation and case management for mortgage lenders, surveyors, brokers, housing associations and investors. Its API posture is
  unusually revealing and must be stated in two halves. The developer surface is real and genuinely public: an Azure API Management developer portal at developer.hometrack.com is served anonymously, its data plane answers unauthenticated requests, and six APIs — a Valuation API, a Broker AVM API, a Property Risk Hub core client API, a Climate API, a Climate GraphQL API and an internal-facing public API — are listed there with full operation and schema metadata, from which six OpenAPI 3.0.1 documents were harvested. The access gate, however, is commercial: the portal states plainly that "to interact with any of our APIs you will need to have a valid API Key for that respective product. If you do not yet have an API Key, please contact us", and the gateway at api.hometrack.com answers anonymous calls with HTTP 401 "Unauthorized. Access token is missing or invalid." Authentication is OAuth 2.0 client credentials through Auth0 (hometrack-prod.eu.auth0.com) against the audience https://api.hometrack.com,
  with documented scopes read:valuations and write:valuations. So: contracts are readable by anyone, data is reachable by nobody without a Hometrack commercial agreement. There is no RESO Web API or Data Dictionary certification and no OData $metadata anywhere in Hometrack''s stack — RESO is a North American NAR/MLS construct and the UK has no MLS to certify against. Notably, Hometrack''s Climate API keys every property off the UPRN, the Unique Property Reference Number issued by GeoPlace and distributed by Ordnance Survey: the UK does have a universal property identifier, it just comes from government rather than from a real-estate standards body. Hometrack itself publishes no open data — the open UK property layer is HM Land Registry Price Paid and Ordnance Survey, not Hometrack.'
layout: provider
modified: '2026-07-26'
name: Hometrack
nav: Providers
network: true
overview: 'Hometrack publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Authentication API, Brands API, Broker API, and 15 more. Tagged areas include Real Estate, United Kingdom, PropTech, Valuation, and AVM.


  The Hometrack catalog on APIs.io includes 1 Spectral governance ruleset.


  Hometrack''s developer surface includes API reference, changelog, developer console, sandbox, authentication, documentation, signup flow, and 42 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Hometrack API Rules
  rule_count: 49
  severity_counts:
    error: 33
    hint: 0
    info: 7
    warn: 9
  slug: hometrack-rules
scopes:
- name: Hometrack Scopes
  scope_count: 2
  slug: hometrack-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.47
  coverage:
    artifact_dirs: 37
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 50.8
    developer_ergonomics: 48.3
    discoverability: 69.6
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hometrack/hometrack-2026-08-07T170250.png
security:
- kind: authentication
  name: Hometrack Authentication
  slug: hometrack-authentication
  summary_line: oauth2/apiKey/http · 5 schemes
- kind: domain-security
  name: Hometrack Domain Security
  slug: hometrack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Order a broker AVM valuation and collect the result
  slug: hometrack-broker-avm-order
  url: https://artifacts.apis.io/hometrack/skills/hometrack-broker-avm-order.md
- name: Assemble a property climate-risk profile by UPRN
  slug: hometrack-climate-risk-by-uprn
  url: https://artifacts.apis.io/hometrack/skills/hometrack-climate-risk-by-uprn.md
- name: Instruct a property-risk case and collect its report
  slug: hometrack-prh-instruction-to-report
  url: https://artifacts.apis.io/hometrack/skills/hometrack-prh-instruction-to-report.md
- name: Request and download a Property Valuation Report
  slug: hometrack-property-valuation-report
  url: https://artifacts.apis.io/hometrack/skills/hometrack-property-valuation-report.md
- name: Value a UK property with the Hometrack Valuation API
  slug: hometrack-realtime-valuation
  url: https://artifacts.apis.io/hometrack/skills/hometrack-realtime-valuation.md
slug: hometrack
tags:
- Real Estate
- United Kingdom
- PropTech
- Valuation
- AVM
- Mortgage
- Property Data
- Climate Risk
- Lending
- Surveying
website: https://www.hometrack.com/
---
