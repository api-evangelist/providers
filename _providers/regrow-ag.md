---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Regrow Agentic Access
  operation_count: 40
  slug: regrow-ag-agentic-access
  summary_line: 40 operations · 19 acting
api_count: 2
apis:
- baseURL: https://api.regrow.ag/monitor-api/
  baseurl_source: declared
  description: The OGC API - General API from Regrow — 1 operation(s) for ogc api - general.
  name: Regrow OGC API - General API
  slug: regrow-ag-ogc-api-general-api
- baseURL: https://api.regrow.ag/monitor-api/
  baseurl_source: declared
  description: The OGC API - Processes API from Regrow — 4 operation(s) for ogc api - processes.
  name: Regrow OGC API - Processes API
  slug: regrow-ag-ogc-api-processes-api
- baseURL: https://api.regrow.ag/dndc-scenarios-service
  baseurl_source: contract
  description: 'Explore API allows users to predict or forecast the emissions impact of adopting a regenerative agricultural practice, or *intervention*, for a specific field. Explore uses the DNDC model to simulate '
  name: Regrow V0 Explore API - Intervention API
  slug: regrow-ag-v0-explore-api-intervention-api
- baseURL: https://api.regrow.ag/dndc-scenarios-service
  baseurl_source: contract
  description: Measure API is composed of modules. This module is called `Intervention`, and to learn more about the API consult the documentation at https://help.regrow.ag/intervention-module-integration-guide.
  name: Regrow V0 Measure API - Intervention API
  slug: regrow-ag-v0-measure-api-intervention-api
- baseURL: https://api.regrow.ag/dndc-scenarios-service
  baseurl_source: contract
  description: Measure API is composed of modules. This module is called `Inventory`, and to learn more about the API consult the documentation at https://help.regrow.ag/inventory-module-integration-overview.
  name: Regrow V0 Measure API - Inventory API
  slug: regrow-ag-v0-measure-api-inventory-api
- baseURL: https://api.regrow.ag/dndc-scenarios-service
  baseurl_source: contract
  description: Measure API is composed of modules. This module is called `Enteric`, and to learn more about the API consult the documentation at https://help.regrow.ag/.
  name: Regrow V1 Measure API - Enteric API
  slug: regrow-ag-v1-measure-api-enteric-api
artifact_total: 45
common:
- group: commercial
  href: https://artifacts.apis.io/regrow-ag/finops/regrow-ag-finops.yml
  title: ''
  type: FinOps
  url: finops/regrow-ag-finops.yml
- group: build
  href: https://artifacts.apis.io/regrow-ag/integrations/regrow-ag-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/regrow-ag-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/regrow-ag/capabilities/regrow-ag-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/regrow-ag-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/regrow-ag/agentic-access/regrow-ag-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/regrow-ag-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/regrow-ag/rate-limits/regrow-ag-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/regrow-ag-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/regrow-ag/rules/regrow-ag-rules.yml
  title: ''
  type: Spectral
  url: rules/regrow-ag-rules.yml
- group: design
  href: https://artifacts.apis.io/regrow-ag/json-ld/regrow-ag-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/regrow-ag-context.jsonld
- group: design
  href: https://artifacts.apis.io/regrow-ag/vocabulary/regrow-ag-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/regrow-ag-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/regrow-ag/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/regrow-ag/data-model/regrow-ag-data-model.yml
  title: ''
  type: DataModel
  url: data-model/regrow-ag-data-model.yml
- group: operate
  href: https://artifacts.apis.io/regrow-ag/changelog/regrow-ag-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/regrow-ag-changelog.yml
- group: design
  href: https://artifacts.apis.io/regrow-ag/conventions/regrow-ag-conventions.yml
  title: ''
  type: Conventions
  url: conventions/regrow-ag-conventions.yml
- group: auth
  href: https://artifacts.apis.io/regrow-ag/authentication/regrow-ag-authentication.yml
  title: ''
  type: Authentication
  url: authentication/regrow-ag-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://help.regrow.ag/versioning-of-measure-api-and-explore-api
- group: design
  href: https://artifacts.apis.io/regrow-ag/lifecycle/regrow-ag-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/regrow-ag-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/regrow-ag/errors/regrow-ag-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/regrow-ag-problem-types.yml
- group: design
  href: https://artifacts.apis.io/regrow-ag/conformance/regrow-ag-conformance.yml
  title: ''
  type: Conformance
  url: conformance/regrow-ag-conformance.yml
- group: other
  href: https://artifacts.apis.io/regrow-ag/overlays/regrow-ag-measure-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/regrow-ag-measure-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/regrow-ag/hosts/regrow-ag-hosts.yml
  title: ''
  type: Hosts
  url: hosts/regrow-ag-hosts.yml
- group: other
  href: https://artifacts.apis.io/regrow-ag/vendors/regrow-ag-vendors.yml
  title: ''
  type: Vendors
  url: vendors/regrow-ag-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.regrow.ag/new-client-onboarding-to-measure-api
- group: company
  title: ''
  type: Website
  url: https://www.regrow.ag
- group: auth
  href: https://artifacts.apis.io/regrow-ag/security/regrow-ag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regrow-ag-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.regrow.ag/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.regrow.ag/apis
- group: start
  title: ''
  type: Login
  url: https://app.regrow.ag
- group: company
  title: ''
  type: Blog
  url: https://www.regrow.ag/resources/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.regrow.ag/resources/news
- group: other
  title: ''
  type: Leadership
  url: https://www.regrow.ag/tags/team
- group: operate
  title: ''
  type: Support
  url: https://help.regrow.ag/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.regrow.ag/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.regrow.ag/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.regrow.ag/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/regrowag
- group: company
  title: ''
  type: Twitter
  url: https://www.twitter.com/regrowag
- group: commercial
  href: https://artifacts.apis.io/regrow-ag/terms/regrow-ag-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/regrow-ag-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/regrow-ag/privacy/regrow-ag-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/regrow-ag-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/regrow-ag/deprecation/regrow-ag-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/regrow-ag-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/regrow-ag/compliance/regrow-ag-compliance.yml
  title: ''
  type: Attestations
  url: compliance/regrow-ag-compliance.yml
- group: other
  href: https://artifacts.apis.io/regrow-ag/eligibility/regrow-ag-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/regrow-ag-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/regrow-ag/ai-preferences/regrow-ag-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/regrow-ag-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/regrow-ag/data-license/regrow-ag-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/regrow-ag-data-license.yml
coverage:
  checked: '2026-12-03'
  detail: Regrow's Apigee developer portal lists only Monitor, Explore and Measure (Intervention, Inventory, Enteric) API products, each manual-approval with reference docs behind portal sign-in; no agricultural inputs management API is published.
  evidence:
  - status: 200
    url: https://developers.regrow.ag/portals/api/sites/flurosat-154904-regrowdeveloper/liveportal/apis
  reason: partner-login
  state: gated
created: '2026-10-18'
description: Regrow (regrow.ag) runs an Agriculture Resilience Platform that helps food and agriculture companies measure, report, and reduce on-farm greenhouse gas emissions, cut scope 3 emissions and work toward net zero goals. Its developer portal at developers.regrow.ag lists the Explore API (baseline GHG emissions and the modeled impact of regenerative practices), the Measure API Enteric, Intervention and Inventory modules, and the Monitor API (remote-sensing based field crop and management practice verification). The API documentation requires signing in to the portal.
finops:
- has_sources: true
  method: derived
  name: Regrow Finops
  primary_unit: ''
  service_category: ''
  slug: regrow-ag-finops
  template: true
image: https://cdn.prod.website-files.com/6886e3608592c9b2ccef36f2/6a34a2ce44d27a821ee6e49c_9ee0b697532cf0b5851d72e412be4d7a_home-og.jpg
json_schemas:
- name: DeleteProjectResponse
  property_count: 1
  slug: regrow-ag-delete-project-response
- name: EntericListProjectsResponseWithStats
  property_count: 1
  slug: regrow-ag-enteric-list-projects-response-with-stats
- name: EntericProjectResponse
  property_count: 3
  slug: regrow-ag-enteric-project-response
- name: ExecuteProcessRequestBody[MonitorFieldBoundaryIdInputs]
  property_count: 5
  slug: regrow-ag-execute-process-request-body-monitor-field-boundary-id-inputs
- name: ExecuteProcessRequestBody[MonitorFieldGeojsonInputs]
  property_count: 5
  slug: regrow-ag-execute-process-request-body-monitor-field-geojson-inputs
- name: ExploreAPIFieldSimulationStatusResponse
  property_count: 1
  slug: regrow-ag-explore-apifield-simulation-status-response
- name: ExploreAPIInput
  property_count: 6
  slug: regrow-ag-explore-apiinput
- name: ExploreAPIResultsResponse
  property_count: 5
  slug: regrow-ag-explore-apiresults-response
- name: FieldRequestIdOutputResponse
  property_count: 3
  slug: regrow-ag-field-request-id-output-response
- name: FinalizeProjectResponse
  property_count: 1
  slug: regrow-ag-finalize-project-response
- name: HealthCheck
  property_count: 3
  slug: regrow-ag-health-check
- name: InterventionInput
  property_count: 4
  slug: regrow-ag-intervention-input
- name: JobResultResponse
  property_count: 0
  slug: regrow-ag-job-result-response
- name: JobStatusResponse
  property_count: 12
  slug: regrow-ag-job-status-response
- name: ListFieldRequestOutputResponse
  property_count: 1
  slug: regrow-ag-list-field-request-output-response
- name: MonitorFieldBoundaryIdOutputs
  property_count: 1
  slug: regrow-ag-monitor-field-boundary-id-outputs
- name: ProjectInventoryResponse
  property_count: 3
  slug: regrow-ag-project-inventory-response
- name: ProjectScope1CreditShareResponse
  property_count: 2
  slug: regrow-ag-project-scope1-credit-share-response
- name: ProjectScope1Response
  property_count: 2
  slug: regrow-ag-project-scope1-response
- name: ProjectScope3CreditShareResponse
  property_count: 2
  slug: regrow-ag-project-scope3-credit-share-response
- name: ProjectScope3Response
  property_count: 2
  slug: regrow-ag-project-scope3-response
- name: RancherIdOutputResponse
  property_count: 2
  slug: regrow-ag-rancher-id-output-response
- name: RancherInput
  property_count: 4
  slug: regrow-ag-rancher-input
jsonld:
- class_count: 120
  name: Regrow Ag Context
  property_count: 191
  slug: regrow-ag-context
layout: provider
modified: '2026-10-18'
name: Regrow
nav: Providers
network: true
overview: 'Regrow publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including OGC API - General API, OGC API - Processes API, V0 Explore API - Intervention API, and 3 more. Tagged areas include Company, Agriculture, Sustainability, Greenhouse Gas Emissions, and Carbon.


  The Regrow catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Regrow''s developer surface includes changelog, authentication, getting-started guide, API reference, engineering blog, support, and 36 more developer resources.'
plans:
- name: Regrow Plans Pricing
  plan_count: 0
  slug: regrow-ag-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: Regrow Rate Limits
  slug: regrow-ag-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Regrow API Rules
  rule_count: 46
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 13
  slug: regrow-ag-rules
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.76
  coverage:
    artifact_dirs: 46
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -4.9
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 67.3
    developer_ergonomics: 41.3
    discoverability: 69.6
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 66.7
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/regrow-ag/regrow-ag-2026-11-03T142129.png
security:
- kind: authentication
  name: Regrow Authentication
  slug: regrow-ag-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Regrow Domain Security
  slug: regrow-ag-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 8
skills:
- name: regrow-ag-create-and-manage-project-with-fields
  slug: regrow-ag-create-and-manage-project-with-fields
- name: regrow-ag-enteric-project-management
  slug: regrow-ag-enteric-project-management
- name: regrow-ag-explore-field-estimates
  slug: regrow-ag-explore-field-estimates
- name: regrow-ag-intervention-project
  slug: regrow-ag-intervention-project
- name: regrow-ag-measure-inventory-project
  slug: regrow-ag-measure-inventory-project
- name: regrow-ag-monitor-field-and-retrieve-results
  slug: regrow-ag-monitor-field-and-retrieve-results
- name: regrow-ag-monitor-field
  slug: regrow-ag-monitor-field
- name: regrow-ag-upload-field-and-retrieve-estimates
  slug: regrow-ag-upload-field-and-retrieve-estimates
slug: regrow-ag
tags:
- Company
- Agriculture
- Sustainability
- Greenhouse Gas Emissions
- Carbon
- Regenerative Agriculture
- Remote Sensing
- Climate
website: https://www.regrow.ag
---
