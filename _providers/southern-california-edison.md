---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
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
    pagination_ratio: na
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
  score: 40.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SCE's Customer Data Access (CDA) platform, through which a customer can authorize a registered third party to receive their electric usage and billing data. SCE states on its public third-party page t
  name: SCE Green Button Connect My Data
  slug: sce-green-button-connect-my-data
- baseURL: https://drpep.sce.com/arcgis_server/rest/services
  baseurl_source: declared
  description: Undocumented JSON endpoints the DRPEP web app calls directly. Observed answering anonymously; SCE publishes no contract for them.
  name: Southern California Edison DRPEP Portal API
  slug: southern-california-edison-drpep-portal-api
- baseURL: https://drpep.sce.com/arcgis_server/rest/services
  baseurl_source: declared
  description: The 15 hosted FeatureServers and their layer/table descriptors.
  name: Southern California Edison Feature Services API
  slug: southern-california-edison-feature-services-api
- baseURL: https://drpep.sce.com/arcgis_server/rest/services
  baseurl_source: declared
  description: Attribute and spatial queries against a feature layer or table.
  name: Southern California Edison Query API
  slug: southern-california-edison-query-api
- baseURL: https://drpep.sce.com/arcgis_server/rest/services
  baseurl_source: declared
  description: ArcGIS Enterprise server metadata and the service catalog.
  name: Southern California Edison Server API
  slug: southern-california-edison-server-api
artifact_total: 14
collections:
- collection_type: open
  name: SCE DRPEP ArcGIS REST Services
  slug: open-southern-california-edison-drpep-arcgis
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.sce.com/rss.xml
- group: other
  href: https://artifacts.apis.io/southern-california-edison/overlays/southern-california-edison-drpep-arcgis-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/southern-california-edison-drpep-arcgis-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/southern-california-edison/security/southern-california-edison-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/southern-california-edison-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sce.com/
- group: start
  title: ''
  type: Portal
  url: https://www.sce.com/partners/partnerships/thirdpartylandingpage
- group: start
  title: ''
  type: Signup
  url: https://www.sce.com/user-registration?userType=4
- group: docs
  title: ''
  type: Documentation
  url: https://www.sce.com/partners/3rd-party-energy-providers/access-energy-usage-data
- group: docs
  title: ''
  type: Documentation
  url: https://www.sce.com/regulatory/regulatory-information/energy-data-reports-compliances
- group: docs
  title: ''
  type: Documentation
  url: https://www.sce.com/partners/3rd-party-energy-providers/rule-24-faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sce.com/terms-conditions/customer-data-access-terms-conditions
- group: operate
  title: ''
  type: Support
  url: mailto:3RDPARTY@sce.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sce
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sce.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://newsroom.edison.com/
- group: auth
  href: https://artifacts.apis.io/southern-california-edison/authentication/southern-california-edison-authentication.yml
  title: ''
  type: Authentication
  url: authentication/southern-california-edison-authentication.yml
- group: design
  href: https://artifacts.apis.io/southern-california-edison/conventions/southern-california-edison-conventions.yml
  title: ''
  type: Conventions
  url: conventions/southern-california-edison-conventions.yml
- group: design
  href: https://artifacts.apis.io/southern-california-edison/errors/southern-california-edison-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/southern-california-edison-error-codes.yml
- group: design
  href: https://artifacts.apis.io/southern-california-edison/lifecycle/southern-california-edison-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/southern-california-edison-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/southern-california-edison/conformance/southern-california-edison-conformance.yml
  title: ''
  type: Conformance
  url: conformance/southern-california-edison-conformance.yml
- group: design
  href: https://artifacts.apis.io/southern-california-edison/data-model/southern-california-edison-data-model.yml
  title: ''
  type: DataModel
  url: data-model/southern-california-edison-data-model.yml
- group: agent
  href: https://artifacts.apis.io/southern-california-edison/well-known/southern-california-edison-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/southern-california-edison-well-known.yml
- group: agent
  href: https://artifacts.apis.io/southern-california-edison/llms/southern-california-edison-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/southern-california-edison-llms.txt
- group: agent
  href: https://artifacts.apis.io/southern-california-edison/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/southern-california-edison/openapi/_original/southern-california-edison-drpep-arcgis-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/southern-california-edison-drpep-arcgis-openapi.yml
- group: docs
  href: https://artifacts.apis.io/southern-california-edison/json-schema/southern-california-edison-drpep-layers-schema.json
  title: ''
  type: JsonSchema
  url: json-schema/southern-california-edison-drpep-layers-schema.json
- group: commercial
  href: https://artifacts.apis.io/southern-california-edison/terms/southern-california-edison-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/southern-california-edison-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/southern-california-edison/privacy/southern-california-edison-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/southern-california-edison-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/southern-california-edison/eligibility/southern-california-edison-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/southern-california-edison-eligibility.yml
created: '2026-07-27'
description: Southern California Edison (SCE) is the regulated electric utility subsidiary of Edison International, delivering power to roughly 15 million people across a 50,000 square-mile service territory in central, coastal, and southern California. In the United States energy value chain SCE sits at the distribution and retail layer as an investor-owned utility (IOU) regulated by the California Public Utilities Commission, operating the meters, the distribution grid, and the customer of record relationship that every downstream energy-data platform, DER aggregator, demand response provider, and solar installer ultimately depends on. Its API posture splits cleanly in two. Consumer data is mandated but closed to the open web - SCE runs Green Button Connect My Data through its Customer Data Access platform under CPUC tariff Rule 26 (Advice 3087-E, Decision 14-05-016), and states publicly that third parties need OAuth 2.0 and bulk API capability consistent with the NAESB ESPI standard,
  but publishes no developer portal, no base URI, no OpenAPI, and no sandbox - a third party must register with a Taxpayer Identification Number, accept terms, and pass a machine-to-machine connectivity test before any endpoint is disclosed. Grid data is genuinely open - SCE's Distribution Resources Plan External Portal (DRPEP) serves Integration Capacity Analysis, distribution circuit, PSPS, fire map, and load growth layers over an anonymous, unauthenticated ArcGIS REST service catalog that any developer can query today without a key.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/southern-california-edison.png
json_schemas:
- name: SCE DRPEP feature layer attribute schemas
  property_count: 0
  slug: southern-california-edison-drpep-layers
layout: provider
modified: '2026-10-06'
name: Southern California Edison
nav: Providers
network: true
overview: 'Southern California Edison publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including DRPEP Portal API, Feature Services API, Query API, and 2 more. Tagged areas include Energy, United States, Utilities, Electricity, and Smart Metering.


  The Southern California Edison catalog on APIs.io includes 1 Spectral governance ruleset.


  Southern California Edison''s developer surface includes developer portal, signup flow, documentation, support, authentication, and 23 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Southern California Edison API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: southern-california-edison-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 13.2
      score: 16.7
      weight: 0.15
    base: 28.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.68
  coverage:
    artifact_dirs: 26
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 14.8
    developer_ergonomics: 43.6
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 28.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/southern-california-edison/southern-california-edison-2026-09-02T160255.png
security:
- kind: authentication
  name: Southern California Edison Authentication
  slug: southern-california-edison-authentication
  summary_line: none/oauth2/token · 0 schemes
- kind: domain-security
  name: Southern California Edison Domain Security
  slug: southern-california-edison-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Bulk-extract a DRPEP layer from SCE
  slug: southern-california-edison-bulk-extract-layer
  url: https://artifacts.apis.io/southern-california-edison/skills/southern-california-edison-bulk-extract-layer.md
- name: Assess SCE grid needs, deferral opportunities and wildfire/PSPS exposure for a circuit
  slug: southern-california-edison-grid-needs-and-wildfire-exposure
  url: https://artifacts.apis.io/southern-california-edison/skills/southern-california-edison-grid-needs-and-wildfire-exposure.md
- name: Query SCE hosting capacity (ICA) for a circuit or location
  slug: southern-california-edison-query-hosting-capacity
  url: https://artifacts.apis.io/southern-california-edison/skills/southern-california-edison-query-hosting-capacity.md
- name: Obtain SCE customer energy data as a third party (Green Button Connect My Data)
  slug: southern-california-edison-request-customer-data-access
  url: https://artifacts.apis.io/southern-california-edison/skills/southern-california-edison-request-customer-data-access.md
slug: southern-california-edison
tags:
- Energy
- United States
- Utilities
- Electricity
- Smart Metering
- Green Button
- Grid
- Demand Response
- Solar
- DER
- EV Charging
- California
website: https://www.sce.com/
---
