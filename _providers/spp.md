---
access_model:
  confidence: high
  label: Open public market data · Member-gated participant APIs
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probe
  - documentation
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'SPP''s officially documented programmatic interface to its public data. The SPP Public Data Access guide (v3.0, July 2023) names FTP as the programmatic access path for Integrated Marketplace, Western '
  name: SPP Public Data FTP
  slug: spp-public-data-ftp
- description: 'The HTTP download service behind the SPP Portal public data pages. Anonymous GET requests of the form /file-browser-api/download/{dataset}?path={file} return CSV for real-time balancing market LMP by '
  name: SPP Portal Public Data File Browser API
  slug: spp-portal-file-browser-api
- description: 'JSON and CSV chart feeds serving the SPP Portal dashboards. Confirmed anonymously on 2026-07-27: /chart-api/gen-mix/asChart and /chart-api/load-forecast/asChart return application/json with labelled h'
  name: SPP Portal Chart API
  slug: spp-portal-chart-api
- description: 'An Esri ArcGIS Server REST directory serving the geospatial layers behind SPP''s price contour map. Confirmed anonymously on 2026-07-27 at ArcGIS 11.5: the service root returned JSON listing the PCM an'
  name: SPP Price Contour Map ArcGIS REST Services
  slug: spp-price-contour-map-arcgis
- description: The SOAP web and notification services market participants use to submit offers and bids and retrieve results from the SPP Integrated Marketplace, with WEIS Markets Web Service as the western equivale
  name: SPP Integrated Marketplace Markets Web Service
  slug: spp-integrated-marketplace-web-services
- baseURL: ftp://pubftp.spp.org
  baseurl_source: declared
  description: The Forecasting API operations define the exchange of forecasted ratings, including the 240-hour-ahead forecasted AAR data exchange required by FERC Order 881. The operations support submitting rating
  name: Southwest Power Pool Forecasting API
  slug: spp-forecasting-api
- baseURL: ftp://pubftp.spp.org
  baseurl_source: declared
  description: '[Monitoring Sets](https://trolie.energy/concepts#monitoring-sets) are named sets of power system resources that may be used to filter ratings and limits returned by queries against these APIs. How Mon'
  name: Southwest Power Pool Monitoring Sets API
  slug: spp-monitoring-sets-api
- baseURL: ftp://pubftp.spp.org
  baseurl_source: declared
  description: Seasonal ratings are static ratings associated with extended durations, typically months. These are typically used in both planning and operations. Power system resources that are exempt from providin
  name: Southwest Power Pool Seasonal API
  slug: spp-seasonal-api
- baseURL: ftp://pubftp.spp.org
  baseurl_source: declared
  description: A Seasonal Override instructs the system to use a temporary static rating instead of any concurrent Seasonal Rating for a resource. A typical use case is a so-called 'de-rate' due to a temporary clear
  name: Southwest Power Pool Seasonal Overrides API
  slug: spp-seasonal-overrides-api
- baseURL: ftp://pubftp.spp.org
  baseurl_source: declared
  description: A [Temporary AAR Exception](https://trolie.energy/concepts#temporary-aar-exception) is provided by the Ratings Provider when a Ratings Obligation cannot be fulfilled, due to some temporary operating c
  name: Southwest Power Pool Temporary AAR Exceptions API
  slug: spp-temporary-aar-exceptions-api
- baseURL: ftp://pubftp.spp.org
  baseurl_source: declared
  description: If permitted by the Clearinghouse Provider, its Ratings Providers can use these functions to exchange real-time ratings, supplementing or replacing traditional telemetry protocols like ICCP.
  name: Southwest Power Pool Realtime API
  slug: spp-realtime-api
artifact_total: 22
collections:
- collection_type: open
  name: Transmission Ratings and Operating Limits Information Exchange (TROLIE)
  slug: open-trolie-standard
common:
- group: other
  href: https://artifacts.apis.io/spp/overlays/spp-trolie-standard-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spp-trolie-standard-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/spp/skills/spp-trolie-ratings-exchange.md
  title: ''
  type: AgentSkill
  url: skills/spp-trolie-ratings-exchange.md
- group: auth
  href: https://artifacts.apis.io/spp/security/spp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spp-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spp/scopes/spp-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/spp-scopes.yml
- group: auth
  href: https://artifacts.apis.io/spp/authentication/spp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spp-authentication.yml
- group: agent
  href: https://artifacts.apis.io/spp/well-known/spp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spp-well-known.yml
- group: design
  href: https://artifacts.apis.io/spp/conventions/spp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spp-conventions.yml
- group: design
  href: https://artifacts.apis.io/spp/errors/spp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spp-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/spp/rate-limits/spp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spp-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/spp/lifecycle/spp-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spp-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/spp/conformance/spp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spp-conformance.yml
- group: design
  href: https://artifacts.apis.io/spp/data-model/spp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spp-data-model.yml
- group: start
  href: https://artifacts.apis.io/spp/sandbox/spp-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/spp-sandbox.yml
- group: build
  href: https://artifacts.apis.io/spp/packages/spp-packages.yml
  title: ''
  type: Packages
  url: packages/spp-packages.yml
- group: build
  href: https://artifacts.apis.io/spp/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: agent
  href: https://artifacts.apis.io/spp/llms/spp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spp-llms.txt
- group: agent
  href: https://artifacts.apis.io/spp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.spp.org/
- group: start
  title: ''
  type: Portal
  url: https://portal.spp.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.spp.org/stakeholder-center/user-guides-apis-integrations/
- group: start
  title: ''
  type: GettingStarted
  url: https://spp.org/documents/28853/spp%20public%20data%20access%2020230707.pdf
- group: operate
  title: ''
  type: Roadmap
  url: https://www.spp.org/stakeholder-center/spp-roadmap/
- group: auth
  title: ''
  type: Compliance
  url: https://www.spp.org/stakeholder-center/spp-rto-compliance/
- group: start
  title: ''
  type: SignUp
  url: https://www.spp.org/account/create-account/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spp.org/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spp.org/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://rms.spp.org/
- group: company
  title: ''
  type: Blog
  url: https://www.spp.org/newsroom/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/southwest-power-pool
- group: company
  title: ''
  type: Twitter
  url: https://www.twitter.com/spporg
- group: commercial
  href: https://artifacts.apis.io/spp/terms/spp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spp/privacy/spp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spp/eligibility/spp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spp-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/spp/data-license/spp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spp-data-license.yml
created: '2026-07-27'
description: 'Southwest Power Pool (SPP) is a nonprofit Regional Transmission Organization regulated by the Federal Energy Regulatory Commission and headquartered in Little Rock, Arkansas. Founded in 1941 and approved as an RTO in 2004, SPP operates the Integrated Marketplace day-ahead and real-time balancing markets, the Western Energy Imbalance Service (WEIS) market, Western Reliability Coordination services, and is building the Markets+ day-ahead market for the West with a targeted 2027 go-live. SPP sits at the wholesale layer of the United States energy value chain: it dispatches generation, prices congestion, plans transmission, and settles the market for its member utilities — it has no retail customers, so no consumer energy-data mandate such as Green Button applies to it. Its API posture is a clean split. Market and grid data is genuinely open: locational marginal prices, market clearing prices, operating reserves, load, generation mix, VER curtailments and outage capacity are served
  anonymously as CSV from the SPP Portal file browser and from an anonymous public FTP site, with an Esri ArcGIS REST price-contour service alongside — no account, no key, no licence click-through. Everything a market participant actually transacts against is the opposite: the Integrated Marketplace SOAP web services, the Settlement Management System API, and the FERC Order 881 LEP/TROLIE ratings API are member-only, require an OATI webCARES x.509 digital certificate plus an SPP UAA role, and SPP publishes no base URL and no OpenAPI for them.'
examples:
- key_count: 5
  name: Southwest Power Pool Arcgis Rest Info
  slug: spp-arcgis-rest-info
- key_count: 36
  name: Southwest Power Pool Arcgis Rtbm Lmp Mapserver
  slug: spp-arcgis-rtbm-lmp-mapserver
- key_count: 3
  name: Southwest Power Pool Chart Api Gen Mix
  slug: spp-chart-api-gen-mix
image: https://www.spp.org/logo.png
layout: provider
modified: '2026-07-27'
name: Southwest Power Pool
nav: Providers
network: true
overview: 'Southwest Power Pool publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Forecasting API, Monitoring Sets API, Seasonal API, and 8 more. Tagged areas include Energy, United States, Energy Markets, Electricity, and Grid.


  The Southwest Power Pool catalog on APIs.io includes 1 Spectral governance ruleset.


  Southwest Power Pool''s developer surface includes authentication, sandbox, code examples, developer portal, documentation, getting-started guide, signup flow, and 27 more developer resources.'
random_paper: 19
rate_limits:
- limit_count: 0
  name: Southwest Power Pool Rate Limits
  slug: spp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Southwest Power Pool API Rules
  rule_count: 71
  severity_counts:
    error: 63
    hint: 0
    info: 3
    warn: 5
  slug: spp-rules
scopes:
- name: Southwest Power Pool Scopes
  scope_count: 15
  slug: spp-scopes
  summary_line: 15 scopes · clientCredentials
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 13.2
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.15
  coverage:
    artifact_dirs: 32
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 62.0
    developer_ergonomics: 61.0
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 47.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 28.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spp/spp-2026-08-17T082042.png
security:
- kind: authentication
  name: Southwest Power Pool Authentication
  slug: spp-authentication
  summary_line: none/apiKey/mutualTLS/oauth2/openIdConnect · 5 schemes
- kind: domain-security
  name: Southwest Power Pool Domain Security
  slug: spp-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Pull SPP public market data
  slug: spp-public-market-data
  url: https://artifacts.apis.io/spp/skills/spp-public-market-data.md
- name: Exchange transmission ratings with SPP (LEP/TROLIE)
  slug: spp-trolie-ratings-exchange
  url: https://artifacts.apis.io/spp/skills/spp-trolie-ratings-exchange.md
slug: spp
tags:
- Energy
- United States
- Energy Markets
- Electricity
- Grid
- Utilities
- Renewables
- Market Data
- Transmission
- System Operator
website: https://www.spp.org/
---
