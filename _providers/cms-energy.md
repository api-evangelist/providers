---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 1
  name: CMS Energy Agentic Access
  operation_count: 19
  slug: cms-energy-agentic-access
  summary_line: 19 operations · 1 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The Consumers Energy Green Button Connect My Data API exposes customer-authorized electric and natural-gas usage data to registered third parties using the NAESB ESPI / Green Button standard. Authoriz
  name: Consumers Energy Green Button Connect My Data API
  slug: consumers-green-button-api
- baseURL: https://utilityapi.com/api/v2
  baseurl_source: declared
  description: The Authorizations API from CMS Energy — 2 operation(s) for authorizations.
  name: CMS Energy Authorizations API
  phrasing_intents:
  - id: listAuthorizations
    intent: List data authorizations
    question: Which customers have authorized third-party access to their energy data?
  - id: getAuthorization
    intent: Get one data authorization
    question: What does a single customer authorization contain?
  - id: deleteAuthorization
    intent: Revoke a data authorization
    question: How do I revoke a customer's authorization to share their energy data?
  phrasing_ops: 3
  slug: cms-energy-authorizations-api
- baseURL: https://utilityapi.com/api/v2
  baseurl_source: declared
  description: The Bills API from CMS Energy — 1 operation(s) for bills.
  name: CMS Energy Bills API
  phrasing_intents:
  - id: listBills
    intent: List a customer's bills
    question: What bills have been issued for my meters?
  phrasing_ops: 1
  slug: cms-energy-bills-api
- baseURL: https://utilityapi.com/DataCustodian/espi/1_1/resource
  baseurl_source: declared
  description: The GreenButton API from CMS Energy — 1 operation(s) for greenbutton.
  name: CMS Energy GreenButton API
  phrasing_intents:
  - id: getEspiBatch
    intent: Get Green Button usage data as a batch
    question: How do I download a Green Button batch of usage data for a meter?
  phrasing_ops: 1
  slug: cms-energy-greenbutton-api
- baseURL: https://utilityapi.com/api/v2
  baseurl_source: declared
  description: The Intervals API from CMS Energy — 1 operation(s) for intervals.
  name: CMS Energy Intervals API
  phrasing_intents:
  - id: listIntervals
    intent: List interval usage data
    question: How do I get my interval usage data for a meter?
  phrasing_ops: 1
  slug: cms-energy-intervals-api
- baseURL: https://utilityapi.com/api/v2
  baseurl_source: declared
  description: The Meters API from CMS Energy — 2 operation(s) for meters.
  name: CMS Energy Meters API
  phrasing_intents:
  - id: listMeters
    intent: List meters
    question: Which meters does a customer have?
  - id: getMeter
    intent: Get a meter
    question: What is the reading and status of one meter?
  phrasing_ops: 2
  slug: cms-energy-meters-api
- baseURL: https://www.consumersenergy.com/arcgispublic/rest
  baseurl_source: declared
  description: Consumers Energy publishes its outage map data as an anonymous Esri ArcGIS Server 11.5 REST Services Directory on its own domain — no key, no account, no registration. CEOutageMap carries seven layers
  name: Consumers Energy Outage Map ArcGIS REST API
  phrasing_intents:
  - id: describeOutageMapService
    intent: Describe the outage map service
    question: What layers does the Consumers Energy outage map service expose?
  - id: describeOutageMapLayer
    intent: Describe an outage map layer
    question: What does a specific outage map layer show, like the percentage of customers affected?
  - id: queryOutageMapLayer
    intent: Query the outage map layer
    question: How many customers are affected by an outage in a given area?
  phrasing_ops: 3
  slug: cms-energy-outage-map-api
- baseURL: https://www.consumersenergy.com/arcgispublic/rest
  baseurl_source: contract
  description: Service discovery — folders, services and server version information.
  name: CMS Energy Catalog API
  phrasing_intents:
  - id: getServerInfo
    intent: Get ArcGIS Server information
    question: What version is the ArcGIS Server running?
  - id: listServices
    intent: List published services and folders
    question: Which services and folders are published anonymously on the public map server?
  - id: listFolderServices
    intent: List services in a folder
    question: What services are in a particular folder of the public map server?
  phrasing_ops: 3
  slug: cms-energy-catalog-api
- baseURL: https://www.consumersenergy.com/arcgispublic/rest
  baseurl_source: contract
  description: County- and city-level outage rollups published as map and feature layers.
  name: CMS Energy Service Dashboard API
  phrasing_intents:
  - id: describeServiceDashboardMapService
    intent: Describe the ServiceDashboard map service
    question: What capabilities does the ServiceDashboard map service expose?
  - id: describeServiceDashboardLayer
    intent: Describe one ServiceDashboard layer
    question: What fields does a specific ServiceDashboard layer expose?
  - id: queryServiceDashboardLayer
    intent: Query a ServiceDashboard layer
    question: How many customers are out in each county right now?
  - id: describeServiceDashboardFeatureService
    intent: Describe the ServiceDashboard feature service
    question: What editing capabilities does the ServiceDashboard feature service advertise?
  - id: queryServiceDashboardFeatureLayer
    intent: Query a ServiceDashboard feature layer
    question: Can I query the ServiceDashboard feature layer for city outages?
  phrasing_ops: 5
  slug: cms-energy-service-dashboard-api
artifact_total: 29
asyncapis:
- description: ''
  name: Cms Energy Webhooks
  slug: cms-energy-webhooks
collections:
- collection_type: open
  name: Consumers Energy Green Button Connect My Data API (UtilityAPI) Authorizations API
  slug: open-cms-energy-authorizations-api
- collection_type: open
  name: Consumers Energy Green Button Connect My Data API (UtilityAPI) Authorizations Bills API
  slug: open-cms-energy-bills-api
- collection_type: open
  name: Consumers Energy Green Button Connect My Data API (UtilityAPI) Authorizations GreenButton API
  slug: open-cms-energy-greenbutton-api
- collection_type: open
  name: Consumers Energy Green Button Connect My Data API (UtilityAPI) Authorizations Intervals API
  slug: open-cms-energy-intervals-api
- collection_type: open
  name: Consumers Energy Green Button Connect My Data API (UtilityAPI) Authorizations Meters API
  slug: open-cms-energy-meters-api
- collection_type: open
  name: Consumers Energy Green Button Connect My Data API (UtilityAPI)
  slug: open-cms-energy
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://greenbutton.consumersenergy.com/
- group: agent
  href: https://artifacts.apis.io/cms-energy/agentic-access/cms-energy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cms-energy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cms-energy/security/cms-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cms-energy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cms-energy/authentication/cms-energy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cms-energy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cms-energy/scopes/cms-energy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cms-energy-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.cmsenergy.com
- group: company
  title: Consumers Energy
  type: Website
  url: https://www.consumersenergy.com
- group: docs
  title: Consumers Energy on UtilityAPI
  type: Documentation
  url: https://utilityapi.com/docs/utilities/consumersenergy
- group: company
  title: About Consumers Energy
  type: About
  url: https://www.cmsenergy.com/about-cms-energy/consumers-energy/
- group: operate
  title: Contact Us
  type: Support
  url: https://www.cmsenergy.com/contact-us/default.aspx
- group: commercial
  title: Privacy Statement
  type: PrivacyPolicy
  url: https://www.cmsenergy.com/privacy-statement/default.aspx
- group: other
  title: CMS Energy on X
  type: X
  url: https://twitter.com/CMSEnergy
- group: company
  title: CMS Energy on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/cms-energy/
- group: agent
  href: https://artifacts.apis.io/cms-energy/well-known/cms-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cms-energy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cms-energy/well-known/cms-energy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cms-energy-security.txt
- group: auth
  href: https://artifacts.apis.io/cms-energy/security/cms-energy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cms-energy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cms-energy/security/cms-energy-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cms-energy-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/cms-energy/conformance/cms-energy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cms-energy-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cms-energy/conformance/cms-energy-conformance.yml
  title: ''
  type: Compliance
  url: conformance/cms-energy-conformance.yml
- group: design
  href: https://artifacts.apis.io/cms-energy/errors/cms-energy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cms-energy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cms-energy/lifecycle/cms-energy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cms-energy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cms-energy/conventions/cms-energy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cms-energy-conventions.yml
- group: start
  href: https://artifacts.apis.io/cms-energy/sandbox/cms-energy-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cms-energy-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cms-energy/data-model/cms-energy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cms-energy-data-model.yml
- group: build
  href: https://artifacts.apis.io/cms-energy/packages/cms-energy-packages.yml
  title: ''
  type: Packages
  url: packages/cms-energy-packages.yml
- group: agent
  href: https://artifacts.apis.io/cms-energy/mcp/cms-energy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cms-energy-mcp.yml
- group: design
  href: https://artifacts.apis.io/cms-energy/asyncapi/cms-energy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cms-energy-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/cms-energy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cms-energy/llms/cms-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cms-energy-llms.txt
- group: operate
  href: https://artifacts.apis.io/cms-energy/rate-limits/cms-energy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cms-energy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cms-energy/plans/cms-energy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cms-energy-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/cms-energy/finops/cms-energy-finops.yml
  title: ''
  type: FinOps
  url: finops/cms-energy-finops.yml
- group: start
  title: Consumers Energy Green Button Connect
  type: DeveloperPortal
  url: https://greenbutton.consumersenergy.com/
- group: docs
  title: Green Button program API reference
  type: APIReference
  url: https://utilityapi.com/docs/api
- group: start
  title: Quickstart
  type: GettingStarted
  url: https://utilityapi.com/docs/quickstart
- group: start
  title: Third Party Registration
  type: SignUp
  url: https://greenbutton.consumersenergy.com/third-party/register
- group: commercial
  title: Third Party Agreement
  type: TermsOfService
  url: https://greenbutton.consumersenergy.com/third-party/terms
- group: commercial
  title: Consumers Energy Privacy Policy
  type: PrivacyPolicy
  url: https://www.consumersenergy.com/privacy
- group: operate
  title: Consumers Energy Contact Us
  type: Support
  url: https://www.consumersenergy.com/contact-us
- group: commercial
  href: https://artifacts.apis.io/cms-energy/terms/cms-energy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cms-energy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cms-energy/privacy/cms-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cms-energy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cms-energy/eligibility/cms-energy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cms-energy-eligibility.yml
created: '2026-03-21'
description: CMS Energy is an energy holding company whose primary subsidiary is Consumers Energy, an electric and natural gas utility serving customers in Michigan. Consumers Energy participates in the Green Button Connect My Data (GBCMD) program, exposing customer-authorized energy usage data to third parties via OAuth 2.0 - typically brokered through UtilityAPI - for use in energy management, demand response, EV charging, solar, and sustainability applications.
finops:
- has_sources: true
  method: derived
  name: CMS Energy Finops
  primary_unit: ''
  service_category: ''
  slug: cms-energy-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cms-energy.png
layout: provider
mcp_servers:
- description: CANDIDATE MCP tool surface for CMS Energy. Neither CMS Energy, Consumers Energy, nor the platform operating its Green Button Connect My Data program publishes an MCP server. A third-party MCP catalogu
  name: CMS Energy MCP Server
  slug: cms-energy-mcp-yml
modified: '2026-09-06'
name: CMS Energy
nav: Providers
network: true
overview: 'CMS Energy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Authorizations API, Bills API, GreenButton API, and 6 more. Tagged areas include Electric, Energy, Green Button, Michigan, and Natural Gas.


  The CMS Energy catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  CMS Energy''s developer surface includes pricing, authentication, documentation, support, sandbox, API reference, getting-started guide, and 35 more developer resources.'
plans:
- name: CMS Energy Plans Pricing
  plan_count: 2
  slug: cms-energy-plans-pricing
press:
- date: ''
  title: CMS) boosts Q1 2026 profit, maps $24.1B clean-energy ...
  url: https://www.stocktitan.net/sec-filings/CMS/10-q-cms-energy-corp-quarterly-earnings-report-15fb12484bdd.html
- date: ''
  title: CMS Energy Announces the Early Results and Upsizing of ...
  url: https://www.cmsenergy.com/investor-relations/news-releases/news-release-details/2025/CMS-Energy-Announces-the-Early-Results-and-Upsizing-of-its-Cash-Tender-Offer-for-Certain-Outstanding-Debt-Securities/default.aspx
- date: ''
  title: CMS Energy Corp. and Terry Woolley
  url: https://www.sec.gov/enforcement-litigation/administrative-proceedings/33-8403
- date: ''
  title: Consumers Energy Selected by U.S. Department of ...
  url: https://www.cmsenergy.com/investor-relations/news-releases/news-release-details/2024/Consumers-Energy-Selected-by-U.S.-Department-of-Energy-for-Nearly-20-Million-to-Add-Real-Time-Visibility-to-Grid/default.aspx
- date: ''
  title: CMS Energy Exceeds Earnings Guidance in 2025, Raises ...
  url: https://www.prnewswire.com/news-releases/cms-energy-exceeds-earnings-guidance-in-2025-raises-2026-adjusted-eps-guidance-302679615.html
random_paper: 18
rate_limits:
- limit_count: 4
  name: CMS Energy Rate Limits
  slug: cms-energy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: CMS Energy API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: cms-energy-rules
scopes:
- name: CMS Energy Scopes
  scope_count: 10
  slug: cms-energy-scopes
  summary_line: 10 scopes
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.7
      facet: regulatory
      mean: 13.2
      score: 51.2
      weight: 0.15
    base: 51.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.75
  coverage:
    artifact_dirs: 38
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 64.9
    contract_governance: 13.6
    contract_quality: 42.6
    developer_ergonomics: 57.6
    discoverability: 83.9
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 37.5
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: espi
    - jurisdiction: US
      standard: green-button
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 51.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/cms-energy/cms-energy-2026-06-20T174637.png
security:
- kind: authentication
  name: CMS Energy Authentication
  slug: cms-energy-authentication
  summary_line: none/http/oauth2 · 4 schemes
- kind: domain-security
  name: CMS Energy Domain Security
  slug: cms-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CMS Energy Vulnerability Disclosure
  slug: cms-energy-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 3
skills:
- name: cms-energy-check-outages
  slug: cms-energy-check-outages
  url: https://artifacts.apis.io/cms-energy/skills/cms-energy-check-outages.md
- name: cms-energy-greenbutton-authorization
  slug: cms-energy-greenbutton-authorization
  url: https://artifacts.apis.io/cms-energy/skills/cms-energy-greenbutton-authorization.md
- name: cms-energy-pull-usage-data
  slug: cms-energy-pull-usage-data
  url: https://artifacts.apis.io/cms-energy/skills/cms-energy-pull-usage-data.md
slug: cms-energy
tags:
- Electric
- Energy
- Green Button
- Michigan
- Natural Gas
- Utility
- Fortune 500
website: https://www.cmsenergy.com
---
