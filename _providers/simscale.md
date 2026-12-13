---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: SimScale Agentic Access
  operation_count: 21
  slug: simscale-agentic-access
  summary_line: 21 operations · 10 acting
api_count: 2
apis:
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: CAD geometry upload and import
  name: SimScale Geometry API
  slug: simscale-geometry-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: Mesh generation and configuration
  name: SimScale Mesh Operations API
  slug: simscale-mesh-operations-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: Simulation project management
  name: SimScale Projects API
  slug: simscale-projects-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: Post-processing and results reporting
  name: SimScale Reports API
  slug: simscale-reports-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: Simulation execution and status
  name: SimScale Simulation Runs API
  slug: simscale-simulation-runs-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: Simulation setup and configuration
  name: SimScale Simulations API
  slug: simscale-simulations-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: File storage management
  name: SimScale Storage API
  slug: simscale-storage-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: Access to AI models and make predictions based on the models.
  name: SimScale AI Models API
  slug: simscale-ai-models-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: Modify a CAD by adding features
  name: SimScale CAD Features API
  slug: simscale-cad-features-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: Create a CAD by importing a file
  name: SimScale CAD Imports API
  slug: simscale-cad-imports-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: Access and modify CAD information
  name: SimScale CADs API
  slug: simscale-cads-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: Read workflow component metadata, groups, versions, schemas, interfaces, and definitions.
  name: SimScale Component Registry API
  slug: simscale-component-registry-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: Upload, download, read, and list workflow data objects.
  name: SimScale Data Repository API
  slug: simscale-data-repository-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: Export simulation results to supported format and download them.
  name: SimScale Export API
  slug: simscale-export-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: Folders constitute the primary content organization element. They are identified by a `folderId`, which is unique across the platform. Folders cannot be copied or shared. Folders cannot be moved to ot
  name: SimScale Folders API
  slug: simscale-folders-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: Access to material groups and materials
  name: SimScale Materials API
  slug: simscale-materials-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: Information about meshes
  name: SimScale Meshes API
  slug: simscale-meshes-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: Access to post-processing functionality
  name: SimScale Postprocessing API
  slug: simscale-postprocessing-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: Permissions are used to control access to Projects.
  name: SimScale Project Permissions API
  slug: simscale-project-permissions-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: Permissions are used to control access to Spaces. Each Space has a set of permissions that define who can access the Space and what actions they can perform.
  name: SimScale Space Permissions API
  slug: simscale-space-permissions-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: Spaces are the largest unit or content organization within SimScale. Each user has a Personal Space and can have access to one or more Team Spaces if they are a member of an Organization. Personal Spa
  name: SimScale Spaces API
  slug: simscale-spaces-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: Import tables
  name: SimScale Table Imports API
  slug: simscale-table-imports-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: Access to SimScale users
  name: SimScale Users API
  slug: simscale-users-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: Access to wind data
  name: SimScale Wind API
  slug: simscale-wind-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: Create, read, update, and list workflows and workflow versions.
  name: SimScale Workflow Repository API
  slug: simscale-workflow-repository-api
- baseURL: https://api.simscale.com
  baseurl_source: declared
  description: Create and track workflow runs, operation runs, and method runs.
  name: SimScale Workflow Runner API
  slug: simscale-workflow-runner-api
artifact_total: 73
collections:
- collection_type: open
  name: SimScale REST Geometry API
  slug: open-simscale-geometry-api
- collection_type: open
  name: SimScale REST Geometry Mesh Operations API
  slug: open-simscale-mesh-operations-api
- collection_type: open
  name: SimScale REST Geometry Projects API
  slug: open-simscale-projects-api
- collection_type: open
  name: SimScale REST Geometry Reports API
  slug: open-simscale-reports-api
- collection_type: open
  name: SimScale REST Geometry Simulation Runs API
  slug: open-simscale-simulation-runs-api
- collection_type: open
  name: SimScale REST Geometry Simulations API
  slug: open-simscale-simulations-api
- collection_type: open
  name: SimScale REST Geometry Storage API
  slug: open-simscale-storage-api
- collection_type: open
  name: SimScale REST API
  slug: open-simscale
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.simscale.com/terms-and-conditions/
- group: design
  href: https://artifacts.apis.io/simscale/rules/simscale-rules.yml
  title: ''
  type: Spectral
  url: rules/simscale-rules.yml
- group: design
  href: https://artifacts.apis.io/simscale/rules/simscale-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/simscale-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/simscale/json-ld/simscale-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/simscale-context.jsonld
- group: design
  href: https://artifacts.apis.io/simscale/vocabulary/simscale-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/simscale-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/simscale/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/simscale/data-model/simscale-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simscale-data-model.yml
- group: design
  href: https://artifacts.apis.io/simscale/errors/simscale-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/simscale-problem-types.yml
- group: design
  href: https://artifacts.apis.io/simscale/conformance/simscale-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simscale-conformance.yml
- group: auth
  href: https://artifacts.apis.io/simscale/well-known/simscale-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/simscale-security.txt
- group: agent
  href: https://artifacts.apis.io/simscale/well-known/simscale-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simscale-well-known.yml
- group: other
  href: https://artifacts.apis.io/simscale/hosts/simscale-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simscale-hosts.yml
- group: build
  href: https://artifacts.apis.io/simscale/integrations/simscale-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/simscale-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/simscale/vendors/simscale-vendors.yml
  title: ''
  type: Vendors
  url: vendors/simscale-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.simscale.com/technology/security/
- group: company
  title: ''
  type: Newsroom
  url: https://www.simscale.com/press/
- group: start
  title: ''
  type: Login
  url: https://www.simscale.com/signin/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.simscale.com/docs/simulation-setup
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/simscale/overview
- group: commercial
  href: https://artifacts.apis.io/simscale/plans/simscale-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simscale-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/simscale/rate-limits/simscale-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/simscale-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/simscale/finops/simscale-finops.yml
  title: ''
  type: FinOps
  url: finops/simscale-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.simscale.com/
- group: agent
  href: https://artifacts.apis.io/simscale/agentic-access/simscale-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/simscale-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/simscale/security/simscale-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/simscale-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/simscale/security/simscale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simscale-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/simscale/authentication/simscale-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simscale-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.simscale.com/blog/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/simscale
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SimScaleGmbH
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.simscale.com/product/api/
- group: docs
  title: ''
  type: Documentation
  url: https://www.simscale.com/docs/
- group: build
  title: ''
  type: PythonSDK
  url: https://github.com/SimScaleGmbH/simscale-python-sdk
- group: commercial
  title: ''
  type: Pricing
  url: https://www.simscale.com/pricing/
created: '2026-05-02'
description: SimScale is a cloud-based computer-aided engineering (CAE) platform offering computational fluid dynamics (CFD), finite element analysis (FEA), and thermal simulation capabilities. The SimScale REST API enables programmatic project management, geometry upload, mesh generation, simulation setup and execution, and results extraction for engineering automation workflows.
examples:
- key_count: 4
  name: SimScale Create Project Example
  slug: simscale-create-project-example
- key_count: 4
  name: SimScale Create Simulation Run Example
  slug: simscale-create-simulation-run-example
finops:
- has_sources: false
  method: generated
  name: SimScale Finops
  primary_unit: request
  service_category: API
  slug: simscale-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/simscale.png
json_schemas:
- name: Cad.CadFeatureRequest
  property_count: 2
  slug: simscale-cad-cad-feature-request
- name: ComponentRegistry.ComponentVersionDependencies
  property_count: 6
  slug: simscale-component-registry-component-version-dependencies
- name: ComponentRegistry.ComponentVersionDependents
  property_count: 6
  slug: simscale-component-registry-component-version-dependents
- name: GeometryImportRequest
  property_count: 3
  slug: simscale-geometry-import-request
- name: GeometryList
  property_count: 2
  slug: simscale-geometry-list
- name: Geometry
  property_count: 7
  slug: simscale-geometry
- name: MeshOperationInput
  property_count: 4
  slug: simscale-mesh-operation-input
- name: MeshOperationList
  property_count: 1
  slug: simscale-mesh-operation-list
- name: MeshOperation
  property_count: 7
  slug: simscale-mesh-operation
- name: ProjectInput
  property_count: 3
  slug: simscale-project-input
- name: ProjectList
  property_count: 2
  slug: simscale-project-list
- name: SimScale Project
  property_count: 8
  slug: simscale-project
- name: SimulationInput
  property_count: 4
  slug: simscale-simulation-input
- name: SimulationList
  property_count: 2
  slug: simscale-simulation-list
- name: SimulationResults
  property_count: 3
  slug: simscale-simulation-results
- name: SimulationRunList
  property_count: 1
  slug: simscale-simulation-run-list
- name: SimulationRun
  property_count: 7
  slug: simscale-simulation-run
- name: SimScale Simulation
  property_count: 7
  slug: simscale-simulation
- name: StorageLocation
  property_count: 2
  slug: simscale-storage-location
- name: WorkflowRunner.OperationRun
  property_count: 14
  slug: simscale-workflow-runner-operation-run
- name: Workflows.SchemaDefinition
  property_count: 20
  slug: simscale-workflows-schema-definition
json_structures:
- name: SimScale Project Structure
  property_count: 0
  slug: simscale-project-structure
jsonld:
- class_count: 25
  name: Simscale Context
  property_count: 4
  slug: simscale-context
layout: provider
modified: '2026-05-02'
name: SimScale
nav: Providers
network: true
overview: 'SimScale publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Geometry API, Mesh Operations API, Projects API, and 23 more. Tagged areas include CAE, CFD, FEA, Simulation, and Engineering.


  The SimScale catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SimScale''s developer surface includes getting-started guide, authentication, engineering blog, documentation, pricing, and 29 more developer resources.'
plans:
- name: SimScale Plans Pricing
  plan_count: 3
  slug: simscale-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: SimScale Rate Limits
  slug: simscale-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SimScale — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: simscale-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: SimScale API Rules
  rule_count: 9
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 6
  slug: simscale-rules
score:
  band: developing
  composite: 45.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 15.1
      score: 22.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.66
  coverage:
    artifact_dirs: 29
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.8
  facets:
    access_clarity: 25.5
    contract_governance: 31.8
    contract_quality: 65.1
    developer_ergonomics: 47.1
    discoverability: 78.6
    operational_transparency: 21.4
  previous_composite: 36.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 26.9
      derived: 0
      marker_coverage: 0.0
      total: 26
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/simscale/simscale-2026-06-20T193939.png
security:
- kind: authentication
  name: SimScale Authentication
  slug: simscale-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SimScale Domain Security
  slug: simscale-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SimScale Vulnerability Disclosure
  slug: simscale-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
skill_count: 5
skills:
- name: simscale-create-and-estimate-simulation
  slug: simscale-create-and-estimate-simulation
- name: simscale-create-and-retrieve-project
  slug: simscale-create-and-retrieve-project
- name: simscale-create-and-run-report
  slug: simscale-create-and-run-report
- name: simscale-run-simulation
  slug: simscale-run-simulation
- name: simscale-upload-data-via-session
  slug: simscale-upload-data-via-session
slug: simscale
tags:
- CAE
- CFD
- FEA
- Simulation
- Engineering
website: https://www.simscale.com/
---
