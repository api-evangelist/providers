---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: AESO Agentic Access
  operation_count: 16
  slug: aeso-agentic-access
  summary_line: 16 operations
api_count: 14
apis:
- description: AESO's long-running Energy Trading System report servlets — the fully anonymous half of its data posture, and the reason market_data_open is true for AESO regardless of the API key on the newer gatewa
  name: AESO Energy Trading System (ETS) Public Reports
  slug: aeso-ets-public-reports
- baseURL: https://apimgw.aeso.ca/public/poolprice-api/v1.1
  baseurl_source: declared
  description: The AIESGenCapacity API from AESO — 1 operation(s) for aiesgencapacity.
  name: AESO AIES Gen Capacity API
  slug: aeso-aiesgencapacity-api
- baseURL: https://apimgw.aeso.ca/public/poolprice-api/v1.1
  baseurl_source: declared
  description: The Csd API from AESO — 2 operation(s) for csd.
  name: AESO Csd API
  slug: aeso-csd-api
- baseURL: https://apimgw.aeso.ca/public/poolprice-api/v1.1
  baseurl_source: declared
  description: The Interchange API from AESO — 1 operation(s) for interchange.
  name: AESO Interchange API
  slug: aeso-interchange-api
- baseURL: https://apimgw.aeso.ca/public/poolprice-api/v1.1
  baseurl_source: declared
  description: The Load API from AESO — 1 operation(s) for load.
  name: AESO Load API
  slug: aeso-load-api
- baseURL: https://apimgw.aeso.ca/public/poolprice-api/v1.1
  baseurl_source: declared
  description: The LoadOutageReport API from AESO — 1 operation(s) for loadoutagereport.
  name: AESO Load Outage Report API
  slug: aeso-loadoutagereport-api
- baseURL: https://apimgw.aeso.ca/public/poolprice-api/v1.1
  baseurl_source: declared
  description: The MeritOrder API from AESO — 1 operation(s) for meritorder.
  name: AESO Merit Order API
  slug: aeso-meritorder-api
- baseURL: https://apimgw.aeso.ca/public/poolprice-api/v1.1
  baseurl_source: declared
  description: The Meteredvolume API from AESO — 1 operation(s) for meteredvolume.
  name: AESO Meteredvolume API
  slug: aeso-meteredvolume-api
- baseURL: https://apimgw.aeso.ca/public/poolprice-api/v1.1
  baseurl_source: declared
  description: The OperatingReserveOfferControl API from AESO — 1 operation(s) for operatingreserveoffercontrol.
  name: AESO Operating Reserve Offer Control API
  slug: aeso-operatingreserveoffercontrol-api
- baseURL: https://apimgw.aeso.ca/public/poolprice-api/v1.1
  baseurl_source: declared
  description: The Outage API from AESO — 1 operation(s) for outage.
  name: AESO Outage API
  slug: aeso-outage-api
- baseURL: https://apimgw.aeso.ca/public/poolprice-api/v1.1
  baseurl_source: declared
  description: The Poolparticipantlist API from AESO — 1 operation(s) for poolparticipantlist.
  name: AESO Poolparticipantlist API
  slug: aeso-poolparticipantlist-api
- baseURL: https://apimgw.aeso.ca/public/poolprice-api/v1.1
  baseurl_source: declared
  description: The UnitCommitment API from AESO — 1 operation(s) for unitcommitment.
  name: AESO Unit Commitment API
  slug: aeso-unitcommitment-api
- baseURL: https://apimgw.aeso.ca/public/assetlist-api
  baseurl_source: declared
  description: The Asset List API from AESO, for asset list.
  name: AESO Asset List API
  slug: aeso-asset-list-api
- baseURL: https://apimgw.aeso.ca/public/poolprice-api
  baseurl_source: declared
  description: The Price API from AESO, for price.
  name: AESO Price API
  slug: aeso-price-api
arazzos:
- description: Resolve a pool participant into its fleet, read what those assets are generating right now, and pull their settlement-grade metered volumes.
  name: AESO asset drilldown
  slug: aeso-asset-drilldown
- description: Take one coherent reading of the Alberta market — supply and demand balance, live system marginal price, and today's completed settlement-hour pool prices.
  name: AESO live market snapshot
  slug: aeso-market-snapshot
- description: Reconstruct why Alberta's price cleared where it did — the offer stack, the units directed online, the outages that removed supply, and the resulting system marginal and pool prices.
  name: AESO price formation trace
  slug: aeso-price-formation
artifact_total: 58
collections:
- collection_type: open
  name: Actual Forecast Report
  slug: open-aeso-actualforecast-api-v1
- collection_type: open
  name: AIES Gen Capacity API
  slug: open-aeso-aiesgencapacity-api-v1
- collection_type: open
  name: Asset List API
  slug: open-aeso-assetlist-api-v1
- collection_type: open
  name: Current Supply Demand
  slug: open-aeso-currentsupplydemand-api-v1
- collection_type: open
  name: Current Supply Demand
  slug: open-aeso-currentsupplydemand-api-v2
- collection_type: open
  name: Energy Merit Order Report
  slug: open-aeso-energymeritorder-api-v1
- collection_type: open
  name: Intertie Public Reports
  slug: open-aeso-itc-api-v1
- collection_type: open
  name: Load Outage Forecast API
  slug: open-aeso-loadoutageforecast-api-v1
- collection_type: open
  name: Metered Volume Report
  slug: open-aeso-meteredvolume-api-v1
- collection_type: open
  name: Operating Reserve Offer Control Report
  slug: open-aeso-operatingreserveoffercontrol-api-v1
- collection_type: open
  name: Pool Participant API
  slug: open-aeso-poolparticipant-api-v1
- collection_type: open
  name: Pool Price Report
  slug: open-aeso-poolprice-api-v1-1
- collection_type: open
  name: System Marginal Price Report
  slug: open-aeso-systemmarginalprice-api-v1-1
- collection_type: open
  name: Unit Commitment Data API
  slug: open-aeso-unitcommitmentdata-api-v2
common:
- group: commercial
  href: https://artifacts.apis.io/aeso/finops/aeso-finops.yml
  title: ''
  type: FinOps
  url: finops/aeso-finops.yml
- group: commercial
  href: https://artifacts.apis.io/aeso/plans/aeso-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aeso-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aeso/rules/aeso-rules.yml
  title: ''
  type: Spectral
  url: rules/aeso-rules.yml
- group: design
  href: https://artifacts.apis.io/aeso/json-ld/aeso-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aeso-context.jsonld
- group: design
  href: https://artifacts.apis.io/aeso/vocabulary/aeso-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aeso-vocabulary.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.aeso.ca/market/market-updates
- group: other
  href: https://artifacts.apis.io/aeso/hosts/aeso-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aeso-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://developer-apim.aeso.ca/developer/products?api-version=2022-04-01-preview
- group: company
  title: ''
  type: Website
  url: https://www.aeso.ca/
- group: other
  href: https://artifacts.apis.io/aeso/overlays/aeso-poolprice-api-v1-1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aeso-poolprice-api-v1-1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aeso/overlays/aeso-systemmarginalprice-api-v1-1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aeso-systemmarginalprice-api-v1-1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aeso/overlays/aeso-currentsupplydemand-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aeso-currentsupplydemand-api-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aeso/overlays/aeso-currentsupplydemand-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aeso-currentsupplydemand-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aeso/overlays/aeso-actualforecast-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aeso-actualforecast-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aeso/overlays/aeso-aiesgencapacity-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aeso-aiesgencapacity-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aeso/overlays/aeso-loadoutageforecast-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aeso-loadoutageforecast-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aeso/overlays/aeso-itc-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aeso-itc-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aeso/overlays/aeso-energymeritorder-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aeso-energymeritorder-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aeso/overlays/aeso-meteredvolume-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aeso-meteredvolume-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aeso/overlays/aeso-operatingreserveoffercontrol-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aeso-operatingreserveoffercontrol-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aeso/overlays/aeso-assetlist-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aeso-assetlist-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aeso/overlays/aeso-poolparticipant-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aeso-poolparticipant-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aeso/overlays/aeso-unitcommitmentdata-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aeso-unitcommitmentdata-api-v2-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/aeso/mcp/aeso-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/aeso-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aeso/agentic-access/aeso-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aeso-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aeso/security/aeso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aeso-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aeso/authentication/aeso-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aeso-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.aeso.ca/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer-apim.aeso.ca/
- group: docs
  title: ''
  type: Documentation
  url: https://www.aeso.ca/market/market-and-system-reporting/aeso-application-programming-interface-api/
- group: start
  title: ''
  type: Onboarding
  url: https://www.aeso.ca/assets/downloads/external/api/API-Access-Instructions-APIM-API-Gateway.pdf
- group: start
  title: ''
  type: SignUp
  url: https://developer-apim.aeso.ca/signup
- group: other
  title: ''
  type: SignIn
  url: https://developer-apim.aeso.ca/signin
- group: commercial
  title: ''
  type: Plans
  url: https://developer-apim.aeso.ca/products
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aeso.ca/legal/
- group: operate
  title: ''
  type: Support
  url: mailto:info@aeso.ca
- group: company
  title: ''
  type: Blog
  url: https://www.aeso.ca/aeso/newsroom/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/25743
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/theaeso
- group: docs
  title: ''
  type: APIReference
  url: https://developer-apim.aeso.ca/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://www.aeso.ca/assets/downloads/external/api/API-Access-Instructions-APIM-API-Gateway.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aeso.ca/privacy/
- group: commercial
  href: https://artifacts.apis.io/aeso/plans/aeso-plans.yml
  title: ''
  type: Plans
  url: plans/aeso-plans.yml
- group: operate
  href: https://artifacts.apis.io/aeso/changelog/aeso-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aeso-changelog.yml
- group: design
  href: https://artifacts.apis.io/aeso/lifecycle/aeso-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aeso-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aeso/conventions/aeso-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aeso-conventions.yml
- group: design
  href: https://artifacts.apis.io/aeso/errors/aeso-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aeso-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aeso/conformance/aeso-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aeso-conformance.yml
- group: design
  href: https://artifacts.apis.io/aeso/data-model/aeso-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aeso-data-model.yml
- group: build
  href: https://artifacts.apis.io/aeso/examples/aeso-examples.yml
  title: ''
  type: Examples
  url: examples/aeso-examples.yml
- group: start
  href: https://artifacts.apis.io/aeso/sandbox/aeso-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/aeso-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/aeso/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aeso/arazzo/aeso-market-snapshot.yaml
  title: AESO live market snapshot
  type: Arazzo
  url: arazzo/aeso-market-snapshot.yaml
- group: design
  href: https://artifacts.apis.io/aeso/arazzo/aeso-asset-drilldown.yaml
  title: AESO asset drilldown
  type: Arazzo
  url: arazzo/aeso-asset-drilldown.yaml
- group: design
  href: https://artifacts.apis.io/aeso/arazzo/aeso-price-formation.yaml
  title: AESO price formation trace
  type: Arazzo
  url: arazzo/aeso-price-formation.yaml
- group: commercial
  href: https://artifacts.apis.io/aeso/terms/aeso-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aeso-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aeso/privacy/aeso-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aeso-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/aeso/data-license/aeso-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aeso-data-license.yml
coverage:
  checked: '2026-12-07'
  detail: Provider's developer portal only serves HTML pages without machine‑readable OpenAPI or other contract files.
  evidence:
  - status: 200
    url: https://developer-apim.aeso.ca/apis
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-27'
description: 'The Alberta Electric System Operator (AESO) is the independent, not-for-profit system and market operator for Alberta''s electricity system — a statutory body created under Alberta''s Electric Utilities Act that dispatches generation and operates the Alberta Interconnected Electric System twenty-four hours a day for roughly five million Albertans, plans the transmission system, administers grid connections, and runs Alberta''s energy-only wholesale market including price settlement and market rules. It sits in the middle of the value chain: it does not own generation, wires or retail customers, it clears the pool, publishes the Pool Price, and holds the market-wide operational data every generator, retailer and trader in Alberta depends on. Its API posture is unusually clean for the sector and is the exact opposite of a compliance story — there is no mandate on AESO at all. Alberta has no Consumer Data Right, no Green Button regulation (that is Ontario''s, by regulation, and
  Nova Scotia''s), and no consumer energy-data obligation of any kind, and AESO holds no retail customer usage or billing data, so the consumer-data half of this sector simply does not exist here. What AESO publishes voluntarily is a genuinely open market-data surface in two layers: the legacy Energy Trading System report servlets at ets.aeso.ca, which return real CSV and HTML market reports — current supply and demand, pool price, system marginal price, daily averages, outages — anonymously with no key, no account and no licence click-through; and a modern Azure API Management gateway at apimgw.aeso.ca fronting fourteen documented JSON APIs whose full reference, operations, schemas and OpenAPI export can be read anonymously from the public developer portal, and whose keys are issued self-serve — email confirmation, subscribe to the single "AESO Public API" product, keys generated instantly, no approval step. Authentication is a single API-KEY request header (or a subscription-key query
  parameter). The one real friction is legal rather than technical: AESO''s site terms permit non-commercial, personal or educational use only, and any other use requires written permission.'
finops:
- has_sources: true
  method: derived
  name: AESO Finops
  primary_unit: ''
  service_category: ''
  slug: aeso-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aeso.png
json_schemas:
- name: ActualForecastAILReport
  property_count: 1
  slug: aeso-actual-forecast-ailreport
- name: AIESReportVO
  property_count: 3
  slug: aeso-aiesreport-vo
- name: AssetListVO
  property_count: 8
  slug: aeso-asset-list-vo
- name: CSDAssetGenerationReport
  property_count: 3
  slug: aeso-csdasset-generation-report
- name: CSDSummaryDataVOv2
  property_count: 16
  slug: aeso-csdsummary-data-vov2
- name: EnergyMeritOrderReport
  property_count: 1
  slug: aeso-energy-merit-order-report
- name: InterchangeReport
  property_count: 5
  slug: aeso-interchange-report
- name: LoadOutageVO
  property_count: 1
  slug: aeso-load-outage-vo
- name: MarketPriceDemandDataReport
  property_count: 1
  slug: aeso-market-price-demand-data-report
- name: MeteredVolumeReport
  property_count: 2
  slug: aeso-metered-volume-report
- name: OperatingReserveOfferControlReport
  property_count: 1
  slug: aeso-operating-reserve-offer-control-report
- name: OutagesReport
  property_count: 1
  slug: aeso-outages-report
- name: PoolParticipantVO
  property_count: 4
  slug: aeso-pool-participant-vo
- name: SystemMarginalPriceDataReport
  property_count: 1
  slug: aeso-system-marginal-price-data-report
- name: UnitCommitmentDataV2Report
  property_count: 1
  slug: aeso-unit-commitment-data-v2-report
jsonld:
- class_count: 47
  name: Aeso Context
  property_count: 127
  slug: aeso-context
layout: provider
modified: '2026-07-27'
name: AESO
nav: Providers
network: true
overview: 'AESO publishes 14 API contracts indexed on the [APIs.io](https://apis.io/) network, including AIES Gen Capacity API, Csd API, Interchange API, and 11 more. Tagged areas include Energy, Canada, Alberta, Electricity, and Energy Markets.


  The AESO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AESO''s developer surface includes pricing, authentication, documentation, signup flow, support, engineering blog, API reference, and 51 more developer resources.'
plans:
- name: AESO Plans Pricing
  plan_count: 8
  slug: aeso-plans-pricing
- name: AESO Plans
  plan_count: 1
  slug: aeso-plans
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: AESO API Rules
  rule_count: 56
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 4
  slug: aeso-rules
score:
  band: developing
  composite: 49.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 13.2
      score: 17.7
      weight: 0.15
    base: 48.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.44
  coverage:
    artifact_dirs: 43
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 32.5
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 49.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 13
      marker_coverage: 100.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/aeso/aeso-2026-08-07T161010.png
security:
- kind: authentication
  name: AESO Authentication
  slug: aeso-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: AESO Domain Security
  slug: aeso-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: aeso-asset-and-participant-reference
  slug: aeso-asset-and-participant-reference
  url: https://artifacts.apis.io/aeso/skills/aeso-asset-and-participant-reference.md
- name: aeso-dispatch-and-intertie-transparency
  slug: aeso-dispatch-and-intertie-transparency
  url: https://artifacts.apis.io/aeso/skills/aeso-dispatch-and-intertie-transparency.md
- name: aeso-grid-conditions-snapshot
  slug: aeso-grid-conditions-snapshot
  url: https://artifacts.apis.io/aeso/skills/aeso-grid-conditions-snapshot.md
- name: aeso-market-price-analysis
  slug: aeso-market-price-analysis
  url: https://artifacts.apis.io/aeso/skills/aeso-market-price-analysis.md
slug: aeso
tags:
- Energy
- Canada
- Alberta
- Electricity
- Energy Markets
- Grid
- System Operator
- Market Operator
- Open Energy Data
- Wholesale Power
- Demand Response
- Renewables
- Utilities
website: https://www.aeso.ca/
---
