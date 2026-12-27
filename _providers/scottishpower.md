---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The legacy Opendatasoft Search API v1.0 still served alongside Explore v2.1 on the SP Energy Networks Open Data Portal. Verified anonymously on 2026-07-27: GET /api/datasets/1.0/search/?rows=1 returne'
  name: SP Energy Networks Open Data Search API (v1.0)
  slug: spen-open-data-search-api-v1
- baseURL: https://spenergynetworks.opendatasoft.com/api/explore/v2.1
  baseurl_source: declared
  conformant_ops: 2
  description: API to enumerate datasets
  name: ScottishPower Catalog API
  slug: scottishpower-catalog-api
- baseURL: https://spenergynetworks.opendatasoft.com/api/explore/v2.1
  baseurl_source: declared
  conformant_ops: 1
  description: API to work on records
  name: ScottishPower Dataset API
  slug: scottishpower-dataset-api
artifact_total: 15
collections:
- collection_type: open
  name: Explore API
  slug: open-scottishpower-spen-open-data-explore-api
common:
- group: other
  href: https://artifacts.apis.io/scottishpower/overlays/scottishpower-spen-open-data-explore-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/scottishpower-spen-open-data-explore-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/scottishpower/security/scottishpower-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scottishpower-vulnerability-disclosure.yml
- group: auth
  title: RFC 9116 security.txt served on the API host (Opendatasoft platform contact)
  type: Security
  url: https://spenergynetworks.opendatasoft.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/scottishpower/security/scottishpower-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scottishpower-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/scottishpower/authentication/scottishpower-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scottishpower-authentication.yml
- group: agent
  href: https://artifacts.apis.io/scottishpower/well-known/scottishpower-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scottishpower-well-known.yml
- group: auth
  href: https://artifacts.apis.io/scottishpower/well-known/scottishpower-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scottishpower-security.txt
- group: design
  href: https://artifacts.apis.io/scottishpower/conventions/scottishpower-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scottishpower-conventions.yml
- group: design
  href: https://artifacts.apis.io/scottishpower/conventions/scottishpower-conventions.yml
  title: Read-only contract — GET only, so every operation is safe and idempotent
  type: Idempotency
  url: conventions/scottishpower-conventions.yml
- group: design
  href: https://artifacts.apis.io/scottishpower/errors/scottishpower-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scottishpower-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/scottishpower/rate-limits/scottishpower-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scottishpower-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/scottishpower/lifecycle/scottishpower-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/scottishpower-lifecycle.yml
- group: operate
  title: Versioning and deprecation policy (ODS-Explore-API-Deprecation header)
  type: Deprecation
  url: https://help.opendatasoft.com/apis/ods-explore-v2/
- group: operate
  href: https://artifacts.apis.io/scottishpower/changelog/scottishpower-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scottishpower-changelog.yml
- group: design
  href: https://artifacts.apis.io/scottishpower/conformance/scottishpower-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scottishpower-conformance.yml
- group: design
  href: https://artifacts.apis.io/scottishpower/data-model/scottishpower-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scottishpower-data-model.yml
- group: build
  href: https://artifacts.apis.io/scottishpower/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: build
  href: https://artifacts.apis.io/scottishpower/packages/scottishpower-packages.yml
  title: ''
  type: Packages
  url: packages/scottishpower-packages.yml
- group: design
  href: https://artifacts.apis.io/scottishpower/components/scottishpower-components.yml
  title: ''
  type: Components
  url: components/scottishpower-components.yml
- group: agent
  href: https://artifacts.apis.io/scottishpower/mcp/scottishpower-mcp.yml
  title: Candidate MCP tool surface derived from the OpenAPI (no provider-operated server)
  type: X-MCPServerCandidate
  url: mcp/scottishpower-mcp.yml
- group: build
  href: https://artifacts.apis.io/scottishpower/mcp/scottishpower-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/scottishpower-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/scottishpower/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/scottishpower/llms/scottishpower-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scottishpower-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://spenergynetworks.opendatasoft.com/
- group: docs
  title: ''
  type: APIReference
  url: https://spenergynetworks.opendatasoft.com/api/explore/v2.1/console
- group: start
  title: ''
  type: GettingStarted
  url: https://spenergynetworks.opendatasoft.com/explore/
- group: start
  title: ''
  type: SignUp
  url: https://spenergynetworks.opendatasoft.com/signup/
- group: start
  title: ''
  type: Login
  url: https://spenergynetworks.opendatasoft.com/login/
- group: company
  title: ''
  type: Website
  url: https://www.scottishpower.co.uk/
- group: company
  title: ''
  type: Website
  url: https://www.spenergynetworks.co.uk/
- group: start
  title: ''
  type: PortalHome
  url: https://spenergynetworks.opendatasoft.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.spenergynetworks.co.uk/pages/energy_data_hub.aspx
- group: other
  title: ''
  type: Licensing
  url: https://spenergynetworks.opendatasoft.com/p/sp-energy-networks-open-data-licence/
- group: other
  title: ''
  type: Licensing
  url: https://spenergynetworks.opendatasoft.com/p/sp-energy-networks-shared-data-licence/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spenergynetworks.opendatasoft.com/terms/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spenergynetworks.opendatasoft.com/terms/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://spenergynetworks.opendatasoft.com/pages/support-help-main/
- group: operate
  title: ''
  type: Forum
  url: https://community.scottishpower.co.uk/
- group: operate
  title: ''
  type: FAQ
  url: https://spenergynetworks.opendatasoft.com/p/faq/
- group: commercial
  href: https://artifacts.apis.io/scottishpower/terms/scottishpower-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scottishpower-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scottishpower/privacy/scottishpower-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scottishpower-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scottishpower/eligibility/scottishpower-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scottishpower-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/scottishpower/data-license/scottishpower-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/scottishpower-data-license.yml
created: '2026-07-27'
description: 'ScottishPower (Scottish Power Limited, Glasgow) is one of the "Big Six" British energy companies and has been wholly owned by Spain''s Iberdrola since 2007. It is unusual in the post-liberalisation UK market for still spanning three regulated roles at once: ScottishPower Energy Retail supplies electricity and gas to millions of British homes and businesses; SP Energy Networks is the licensed distribution network operator for central and southern Scotland (SP Distribution), Merseyside, Cheshire and North Wales (SP Manweb), plus the transmission owner for southern Scotland (SP Transmission); and ScottishPower Renewables develops and operates onshore and offshore wind. That structure produces the sharpest possible version of this sector''s split, and the split is the finding. On the consumer side there is nothing — Britain has no Consumer Data Right, no Green Button mandate and no consumer energy data-portability obligation of any kind, and ScottishPower publishes no developer
  portal, no self-serve API programme and no documented way for a third party to obtain an individual customer''s usage or billing data. developer.scottishpower.co.uk, developers.scottishpower.co.uk, data.scottishpower.co.uk and docs.scottishpower.co.uk do not resolve at all, api.scottishpower.co.uk exists in DNS but returns HTTP 403, and www.scottishpower.co.uk returns HTTP 403 to every anonymous client on every path including /robots.txt. The only public account of ScottishPower''s API programme is a WSO2 customer story describing an API Manager deployment used to expose services to commercial partners — an internal, partner-gated estate, not a developer programme. On the network side the picture inverts completely. Ofgem''s Data Best Practice Guidance, made a licence condition under the RIIO-ED2 price control (Special Licence Condition 9.5), obliges electricity network licensees to treat their data as "presumed open", and SP Energy Networks has actually built that: the SP Energy Networks
  Open Data Portal at spenergynetworks.opendatasoft.com serves 150 datasets — embedded capacity register, network flow, historic substation demand, LV monitoring, smart-meter penetration, generation heat maps, flexibility and connections data — through a live, fully anonymous Opendatasoft Explore API v2.1 with a real OpenAPI 3.0.3 contract, CORS wide open, a 5,000 request/day anonymous quota, a DCAT-AP catalogue export, and an SP Energy Networks Open Data Licence based on Creative Commons Attribution 4.0. Britain mandated the infrastructure and the network data, not the data right — ScottishPower is the proof. Its smart-meter obligation runs through the Smart DCC and the Smart Energy Code, which is an infrastructure monopoly for licensed parties rather than a consumer data right, and no public register entry or endpoint for that obligation could be verified from outside.'
examples:
- key_count: 2
  name: ScottishPower Catalog Facets Example
  slug: scottishpower-catalog-facets-example
- key_count: 2
  name: ScottishPower List Datasets Example
  slug: scottishpower-list-datasets-example
- key_count: 2
  name: ScottishPower Query Records Example
  slug: scottishpower-query-records-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-27'
name: ScottishPower
nav: Providers
network: true
overview: 'ScottishPower publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Catalog API, Dataset API, and 1 more. Tagged areas include Energy, United Kingdom, Utilities, Electricity, and Gas.


  The ScottishPower catalog on APIs.io includes 1 Spectral governance ruleset.


  ScottishPower''s developer surface includes authentication, changelog, code examples, API reference, getting-started guide, signup flow, documentation, and 36 more developer resources.'
random_paper: 38
rate_limits:
- limit_count: 2
  name: ScottishPower Rate Limits
  slug: scottishpower-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: ScottishPower API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 2
  slug: scottishpower-rules
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 13.2
      score: 26.1
      weight: 0.15
    base: 39.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.78
  coverage:
    artifact_dirs: 32
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 18.9
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 41.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/scottishpower/scottishpower-2026-09-02T154554.png
security:
- kind: authentication
  name: ScottishPower Authentication
  slug: scottishpower-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: ScottishPower Domain Security
  slug: scottishpower-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ScottishPower Vulnerability Disclosure
  slug: scottishpower-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: Bulk export an SP Energy Networks dataset
  slug: scottishpower-bulk-export-a-dataset
  url: https://artifacts.apis.io/scottishpower/skills/scottishpower-bulk-export-a-dataset.md
- name: Find and query an SP Energy Networks dataset
  slug: scottishpower-find-and-query-a-dataset
  url: https://artifacts.apis.io/scottishpower/skills/scottishpower-find-and-query-a-dataset.md
- name: Harvest the SP Energy Networks catalogue as DCAT
  slug: scottishpower-harvest-catalog-dcat
  url: https://artifacts.apis.io/scottishpower/skills/scottishpower-harvest-catalog-dcat.md
slug: scottishpower
tags:
- Energy
- United Kingdom
- Utilities
- Electricity
- Gas
- Energy Retailer
- Smart Metering
- Grid
- Open Data
- Distribution Network Operator
- Renewables
- Energy Markets
website: https://www.scottishpower.co.uk/
---
