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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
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
  phrasing_intents:
  - id: health_check_status_get
    intent: Check the service health
    question: Is the Monitor API up and responding?
  phrasing_ops: 1
  slug: regrow-ag-ogc-api-general-api
- baseURL: https://api.regrow.ag/monitor-api/
  baseurl_source: declared
  description: The OGC API - Processes API from Regrow — 4 operation(s) for ogc api - processes.
  name: Regrow OGC API - Processes API
  phrasing_intents:
  - id: get_job_status_jobs__job_id__get
    intent: Check the status of a Monitor job
    question: Has my Monitor job finished yet?
  - id: get_job_results_jobs__job_id__results_get
    intent: Download the results of a Monitor job
    question: Where do I download the field data my Monitor job produced?
  - id: Monitor_Field_processes_monitor_fields_boundary_id_execution_post
    intent: Query Monitor data for a field ID
    question: How do I get Monitor field data for a field I already have an ID for?
  - id: Monitor_Field_Geojson_processes_monitor_fields_geojson_execution_post
    intent: Query Monitor data for GeoJSON field boundaries
    question: How do I get Monitor data for a field drawn as GeoJSON?
  phrasing_ops: 4
  slug: regrow-ag-ogc-api-processes-api
- baseURL: https://api.regrow.ag/dndc-scenarios-service
  baseurl_source: contract
  description: 'Explore API allows users to predict or forecast the emissions impact of adopting a regenerative agricultural practice, or *intervention*, for a specific field. Explore uses the DNDC model to simulate '
  name: Regrow V0 Explore API - Intervention API
  phrasing_intents:
  - id: upload_field_v0_explore_api_fields_post
    intent: Model a field's carbon emissions and removals
    question: How do I estimate carbon removals for a field with a practice change?
  - id: list_fields_v0_explore_api_fields_get
    intent: List fields submitted for modeling
    question: Which fields have I submitted for carbon modeling?
  - id: get_raw_input_v0_v0_explore_api_fields__field_request_id__get
    intent: Get a field's submitted input data
    question: What location and management data did I submit for a field?
  - id: get_status_v0_explore_api_fields__field_request_id__status_get
    intent: Check a field modeling request's status
    question: Has my field modeling run finished yet?
  - id: get_estimates_v0_explore_api_fields__field_request_id__results_get
    intent: Get a field's carbon estimates
    question: What are the estimated emissions and removals for a field?
  phrasing_ops: 5
  slug: regrow-ag-v0-explore-api-intervention-api
- baseURL: https://api.regrow.ag/dndc-scenarios-service
  baseurl_source: contract
  description: Measure API is composed of modules. This module is called `Intervention`, and to learn more about the API consult the documentation at https://help.regrow.ag/intervention-module-integration-guide.
  name: Regrow V0 Measure API - Intervention API
  phrasing_intents:
  - id: upload_field_v0_api_projects__project_name__fields_post
    intent: Upload field data for a project
    question: How do I upload field data so it can be simulated?
  - id: list_fields_v0_api_projects__project_name__fields_get
    intent: List the fields in a project
    question: Which fields have I uploaded to a project?
  - id: get_raw_input_v0_api_projects__project_name__fields__field_request_id__get
    intent: Get the raw input of a field
    question: What original inputs did I send for a field?
  - id: delete_field_v0_api_projects__project_name__fields__field_request_id__delete
    intent: Delete a field from a project
    question: Can I delete a field from a project before finalizing?
  - id: list_protocols_v0_api_protocols_get
    intent: List available protocols
    question: What protocols can I choose from when creating a project?
  - id: create_project_v0_api_projects_post
    intent: Create a carbon project
    question: How do I start a new carbon project?
  - id: list_projects_v0_api_projects_get
    intent: List my projects
    question: Which projects have I created?
  - id: delete_project_v0_api_projects__project_name__delete
    intent: Delete a project
    question: Can I delete a project that hasn't been finalized?
  phrasing_ops: 11
  slug: regrow-ag-v0-measure-api-intervention-api
- baseURL: https://api.regrow.ag/dndc-scenarios-service
  baseurl_source: contract
  description: Measure API is composed of modules. This module is called `Inventory`, and to learn more about the API consult the documentation at https://help.regrow.ag/inventory-module-integration-overview.
  name: Regrow V0 Measure API - Inventory API
  phrasing_intents:
  - id: upload_field_v0_inventory_projects__project_name__fields_post
    intent: Add a field to an inventory project
    question: How do I add a new field to an inventory project?
  - id: list_fields_v0_inventory_projects__project_name__fields_get
    intent: List fields in an inventory project
    question: What fields are in my inventory project?
  - id: get_field_v0_inventory_projects__project_name__fields__field_request_id__get
    intent: Get a field in an inventory project
    question: What inputs were used for one field in my project?
  - id: delete_field_v0_inventory_projects__project_name__fields__field_request_id__delete
    intent: Delete a field from an inventory project
    question: Can I remove a field from a project that hasn't been finalized?
  - id: create_project_v0_inventory_projects_post
    intent: Create an inventory project
    question: How do I start a new carbon inventory project?
  - id: list_projects_v0_inventory_projects_get
    intent: List inventory projects
    question: Which inventory projects do I have?
  - id: finalize_project_v0_inventory_projects__project_name__finalize_post
    intent: Finalize an inventory project
    question: How do I freeze an inventory project so it can't be changed?
  - id: delete_project_v0_inventory_projects__project_name__delete
    intent: Delete an inventory project
    question: Can I delete a finalized inventory project?
  phrasing_ops: 9
  slug: regrow-ag-v0-measure-api-inventory-api
- baseURL: https://api.regrow.ag/dndc-scenarios-service
  baseurl_source: contract
  description: Measure API is composed of modules. This module is called `Enteric`, and to learn more about the API consult the documentation at https://help.regrow.ag/.
  name: Regrow V1 Measure API - Enteric API
  phrasing_intents:
  - id: upload_rancher_v1_enteric_projects__project_name__ranchers_post
    intent: Add a rancher to an enteric project
    question: How do I add a new rancher to an enteric project?
  - id: list_ranchers_v1_enteric_projects__project_name__ranchers_get
    intent: List ranchers in an enteric project
    question: Which ranchers are enrolled in my enteric project?
  - id: update_rancher_v1_enteric_projects__project_name__ranchers__rancher_id__put
    intent: Update a rancher in an enteric project
    question: Can I change the practice change on a rancher in an enteric project?
  - id: delete_rancher_v1_enteric_projects__project_name__ranchers__rancher_id__delete
    intent: Delete a rancher from an enteric project
    question: Can I remove a rancher from an enteric project before finalizing it?
  - id: get_rancher_v1_enteric_projects__project_name__ranchers__rancher_id__get
    intent: Get a rancher in an enteric project
    question: What practice change and cohorts did a specific rancher in my enteric project report?
  - id: v1_create_project_v1_enteric_projects_post
    intent: Create an enteric project
    question: How do I start a new enteric project?
  - id: v1_list_projects_v1_enteric_projects_get
    intent: List enteric projects
    question: Which enteric projects do I have?
  - id: finalize_project_v1_enteric_projects__project_name__finalize_post
    intent: Finalize an enteric project
    question: How do I freeze an enteric project so it can't be changed?
  phrasing_ops: 10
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
  title: Regrow Business Capability Map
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
random_paper: 27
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
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.02
  coverage:
    artifact_dirs: 46
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 67.8
    developer_ergonomics: 41.3
    discoverability: 69.6
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.0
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
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
  url: https://artifacts.apis.io/regrow-ag/skills/regrow-ag-create-and-manage-project-with-fields.md
- name: regrow-ag-enteric-project-management
  slug: regrow-ag-enteric-project-management
  url: https://artifacts.apis.io/regrow-ag/skills/regrow-ag-enteric-project-management.md
- name: regrow-ag-explore-field-estimates
  slug: regrow-ag-explore-field-estimates
  url: https://artifacts.apis.io/regrow-ag/skills/regrow-ag-explore-field-estimates.md
- name: regrow-ag-intervention-project
  slug: regrow-ag-intervention-project
  url: https://artifacts.apis.io/regrow-ag/skills/regrow-ag-intervention-project.md
- name: regrow-ag-measure-inventory-project
  slug: regrow-ag-measure-inventory-project
  url: https://artifacts.apis.io/regrow-ag/skills/regrow-ag-measure-inventory-project.md
- name: regrow-ag-monitor-field-and-retrieve-results
  slug: regrow-ag-monitor-field-and-retrieve-results
  url: https://artifacts.apis.io/regrow-ag/skills/regrow-ag-monitor-field-and-retrieve-results.md
- name: regrow-ag-monitor-field
  slug: regrow-ag-monitor-field
  url: https://artifacts.apis.io/regrow-ag/skills/regrow-ag-monitor-field.md
- name: regrow-ag-upload-field-and-retrieve-estimates
  slug: regrow-ag-upload-field-and-retrieve-estimates
  url: https://artifacts.apis.io/regrow-ag/skills/regrow-ag-upload-field-and-retrieve-estimates.md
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
