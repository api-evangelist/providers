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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 152
  human_in_the_loop: 8
  name: ARCNM Agentic Access
  operation_count: 245
  slug: arcnm-io-agentic-access
  summary_line: 245 operations · 152 acting · 8 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.arcnm.io/api/v1
  baseurl_source: declared
  description: The calculations API from ARCNM — 42 operation(s) for calculations.
  name: ARCNM Calculations API
  slug: arcnm-io-calculations-api
- baseURL: https://api.arcnm.io/api/v1
  baseurl_source: declared
  description: The calibration API from ARCNM — 18 operation(s) for calibration.
  name: ARCNM Calibration API
  slug: arcnm-io-calibration-api
- baseURL: https://api.arcnm.io/api/v1
  baseurl_source: declared
  description: The datasets API from ARCNM — 3 operation(s) for datasets.
  name: ARCNM Datasets API
  slug: arcnm-io-datasets-api
- baseURL: https://api.arcnm.io/api/v1
  baseurl_source: declared
  description: The environments API from ARCNM — 33 operation(s) for environments.
  name: ARCNM Environments API
  slug: arcnm-io-environments-api
- baseURL: https://api.arcnm.io/api/v1
  baseurl_source: declared
  description: The folders API from ARCNM — 5 operation(s) for folders.
  name: ARCNM Folders API
  slug: arcnm-io-folders-api
- baseURL: https://api.arcnm.io/api/v1
  baseurl_source: declared
  description: The geometry API from ARCNM — 2 operation(s) for geometry.
  name: ARCNM Geometry API
  slug: arcnm-io-geometry-api
- baseURL: https://api.arcnm.io/api/v1
  baseurl_source: declared
  description: The import API from ARCNM — 4 operation(s) for import.
  name: ARCNM Import API
  slug: arcnm-io-import-api
- baseURL: https://api.arcnm.io/api/v1
  baseurl_source: declared
  description: The machine-library API from ARCNM — 4 operation(s) for machine-library.
  name: ARCNM Machine Library API
  slug: arcnm-io-machine-library-api
- baseURL: https://api.arcnm.io/api/v1
  baseurl_source: declared
  description: The machines API from ARCNM — 2 operation(s) for machines.
  name: ARCNM Machines API
  slug: arcnm-io-machines-api
- baseURL: https://api.arcnm.io/api/v1
  baseurl_source: declared
  description: The materials API from ARCNM — 22 operation(s) for materials.
  name: ARCNM Materials API
  slug: arcnm-io-materials-api
- baseURL: https://api.arcnm.io/api/v1
  baseurl_source: declared
  description: The nesting API from ARCNM — 13 operation(s) for nesting.
  name: ARCNM Nesting API
  slug: arcnm-io-nesting-api
- baseURL: https://api.arcnm.io/api/v1
  baseurl_source: declared
  description: The parts API from ARCNM — 8 operation(s) for parts.
  name: ARCNM Parts API
  slug: arcnm-io-parts-api
- baseURL: https://api.arcnm.io/api/v1
  baseurl_source: declared
  description: The remnants API from ARCNM — 5 operation(s) for remnants.
  name: ARCNM Remnants API
  slug: arcnm-io-remnants-api
- baseURL: https://api.arcnm.io/api/v1
  baseurl_source: declared
  description: The subcontractors API from ARCNM — 3 operation(s) for subcontractors.
  name: ARCNM Subcontractors API
  slug: arcnm-io-subcontractors-api
- baseURL: https://api.arcnm.io/api/v1
  baseurl_source: declared
  description: The tools API from ARCNM — 11 operation(s) for tools.
  name: ARCNM Tools API
  slug: arcnm-io-tools-api
- baseURL: https://api.arcnm.io/api/v1
  baseurl_source: declared
  description: The upload-links API from ARCNM — 2 operation(s) for upload-links.
  name: ARCNM Upload Links API
  slug: arcnm-io-upload-links-api
- baseURL: https://api.arcnm.io/api/v1
  baseurl_source: declared
  description: The uploads API from ARCNM — 10 operation(s) for uploads.
  name: ARCNM Uploads API
  slug: arcnm-io-uploads-api
artifact_total: 91
common:
- group: other
  href: https://artifacts.apis.io/arcnm-io/capabilities/arcnm-io-capability-edges.yml
  title: ARCNM Business Capability Map
  type: CapabilityMap
  url: capabilities/arcnm-io-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/arcnm-io/well-known/arcnm-io-n8n-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arcnm-io-n8n-security.txt
- group: agent
  href: https://artifacts.apis.io/arcnm-io/agentic-access/arcnm-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arcnm-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/arcnm-io/rate-limits/arcnm-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arcnm-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/arcnm-io/rules/arcnm-io-rules.yml
  title: ''
  type: Spectral
  url: rules/arcnm-io-rules.yml
- group: design
  href: https://artifacts.apis.io/arcnm-io/json-ld/arcnm-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arcnm-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/arcnm-io/vocabulary/arcnm-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arcnm-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/arcnm-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/arcnm-io/data-model/arcnm-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arcnm-io-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://arcnm.io/docs/security
- group: auth
  href: https://artifacts.apis.io/arcnm-io/authentication/arcnm-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arcnm-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/arcnm-io/errors/arcnm-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arcnm-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/arcnm-io/conformance/arcnm-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arcnm-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arcnm-io/llms/arcnm-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arcnm-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/arcnm-io/well-known/arcnm-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arcnm-io-security.txt
- group: auth
  href: https://artifacts.apis.io/arcnm-io/well-known/arcnm-io-omr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arcnm-io-omr-security.txt
- group: agent
  href: https://artifacts.apis.io/arcnm-io/well-known/arcnm-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arcnm-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/arcnm-io/hosts/arcnm-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arcnm-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/arcnm-io/vendors/arcnm-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arcnm-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arcnm.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arcnm.io/privacy
- group: start
  title: ''
  type: SignUp
  url: https://arcnm.io/signup
- group: auth
  href: https://artifacts.apis.io/arcnm-io/security/arcnm-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arcnm-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arcnm-io/security/arcnm-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcnm-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arcnm.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://arcnm.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://arcnm.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.arcnm.io/api/v1/openapi-public.json
- group: start
  title: ''
  type: GettingStarted
  url: https://arcnm.io/docs/connect
- group: operate
  title: ''
  type: Support
  url: mailto:hello@arcnm.io
- group: commercial
  title: ''
  type: Pricing
  url: https://arcnm.io/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arcnm
- group: commercial
  href: https://artifacts.apis.io/arcnm-io/terms/arcnm-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arcnm-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arcnm-io/privacy/arcnm-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arcnm-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arcnm-io/eligibility/arcnm-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arcnm-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arcnm-io/ai-preferences/arcnm-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arcnm-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arcnm-io/data-license/arcnm-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arcnm-io-data-license.yml
created: '2026-11-01'
description: ARCNM (legal name rattle mng GmbH) provides physics‑first should‑cost calculations for manufactured parts. By uploading a STEP model or CAD drawing the service extracts features, simulates process planning, and returns detailed cost breakdowns across lot sizes. It combines physics‑based manufacturing simulation with AI‑driven drawing interpretation, delivering auditable cost data for CNC milling, turning, sheet‑metal, additive manufacturing and more. The platform offers a REST API and MCP server for integration with ERP, PLM, and quoting workflows.
image: https://arcnm.io/web-app-manifest-512x512.png
json_schemas:
- name: MessageResponse
  property_count: 1
  slug: arcnm-io-app-routes-subcontractors-message-response
- name: Body_datasets-upload_dataset
  property_count: 1
  slug: arcnm-io-body-datasets-upload-dataset
- name: CalculationCreate
  property_count: 20
  slug: arcnm-io-calculation-create
- name: CalculationDetailResponse
  property_count: 49
  slug: arcnm-io-calculation-detail-response
- name: CalculationTuningUpdate
  property_count: 34
  slug: arcnm-io-calculation-tuning-update
- name: CalibrationEnvironmentReportResult
  property_count: 8
  slug: arcnm-io-calibration-environment-report-result
- name: CalibrationImportCreate
  property_count: 4
  slug: arcnm-io-calibration-import-create
- name: CalibrationImportCreated
  property_count: 13
  slug: arcnm-io-calibration-import-created
- name: CalibrationImportPriceResult
  property_count: 9
  slug: arcnm-io-calibration-import-price-result
- name: CalibrationImportStatusPublic
  property_count: 12
  slug: arcnm-io-calibration-import-status-public
- name: CalibrationResult
  property_count: 41
  slug: arcnm-io-calibration-result
- name: CuttingToolCreate
  property_count: 14
  slug: arcnm-io-cutting-tool-create
- name: CuttingToolPublic
  property_count: 25
  slug: arcnm-io-cutting-tool-public
- name: DatasetAttach
  property_count: 4
  slug: arcnm-io-dataset-attach
- name: DetachMessage
  property_count: 1
  slug: arcnm-io-detach-message
- name: DrawingUrl
  property_count: 3
  slug: arcnm-io-drawing-url
- name: EnvironmentDetail
  property_count: 45
  slug: arcnm-io-environment-detail
- name: EnvironmentEconomicsUpdate
  property_count: 24
  slug: arcnm-io-environment-economics-update
- name: FacesUrl
  property_count: 3
  slug: arcnm-io-faces-url
- name: FolderSummaryPublic
  property_count: 9
  slug: arcnm-io-folder-summary-public
- name: ImportReportPublic
  property_count: 8
  slug: arcnm-io-import-report-public
- name: LibraryEntryPublic
  property_count: 15
  slug: arcnm-io-library-entry-public
- name: LibraryEntryUpdate
  property_count: 9
  slug: arcnm-io-library-entry-update
- name: LibraryUsageRow
  property_count: 2
  slug: arcnm-io-library-usage-row
- name: MachineImportRequest
  property_count: 2
  slug: arcnm-io-machine-import-request
- name: MachineLibraryEntryCreate
  property_count: 12
  slug: arcnm-io-machine-library-entry-create
- name: MachinePatch
  property_count: 9
  slug: arcnm-io-machine-patch
- name: MachinePublic
  property_count: 17
  slug: arcnm-io-machine-public
- name: MachineUsage
  property_count: 3
  slug: arcnm-io-machine-usage
- name: MaterialGradePublic
  property_count: 18
  slug: arcnm-io-material-grade-public
- name: MovePartsRequest
  property_count: 2
  slug: arcnm-io-move-parts-request
- name: MovePartsResult
  property_count: 3
  slug: arcnm-io-move-parts-result
- name: NestLayoutCheck
  property_count: 10
  slug: arcnm-io-nest-layout-check
- name: NestRevisionDetail
  property_count: 12
  slug: arcnm-io-nest-revision-detail
- name: NestRunDetail
  property_count: 26
  slug: arcnm-io-nest-run-detail
- name: NestRunSummary
  property_count: 19
  slug: arcnm-io-nest-run-summary
- name: NestSavingsTotal
  property_count: 12
  slug: arcnm-io-nest-savings-total
- name: NestingPotential
  property_count: 9
  slug: arcnm-io-nesting-potential
- name: OrgMaterialGradeCreate
  property_count: 7
  slug: arcnm-io-org-material-grade-create
- name: OrgMaterialGradeUpdate
  property_count: 6
  slug: arcnm-io-org-material-grade-update
- name: OrgMaterialOverridePublic
  property_count: 10
  slug: arcnm-io-org-material-override-public
- name: PartCreate
  property_count: 11
  slug: arcnm-io-part-create
- name: PartFolderCreate
  property_count: 2
  slug: arcnm-io-part-folder-create
- name: PartFolderPublic
  property_count: 6
  slug: arcnm-io-part-folder-public
- name: PartFolderUpdate
  property_count: 2
  slug: arcnm-io-part-folder-update
- name: PartPreviewUrl
  property_count: 5
  slug: arcnm-io-part-preview-url
- name: PartPublic
  property_count: 15
  slug: arcnm-io-part-public
- name: PartRevisionDatasetPublic
  property_count: 11
  slug: arcnm-io-part-revision-dataset-public
- name: PartRevisionDatasetUpdate
  property_count: 2
  slug: arcnm-io-part-revision-dataset-update
- name: PartRevisionPublic
  property_count: 7
  slug: arcnm-io-part-revision-public
- name: PartUpdate
  property_count: 10
  slug: arcnm-io-part-update
- name: PartsListPublic
  property_count: 5
  slug: arcnm-io-parts-list-public
- name: PresetSuppressionRequest
  property_count: 1
  slug: arcnm-io-preset-suppression-request
- name: RateCalculatorResult
  property_count: 10
  slug: arcnm-io-rate-calculator-result
- name: RemnantCreate
  property_count: 7
  slug: arcnm-io-remnant-create
- name: RemnantPublic
  property_count: 13
  slug: arcnm-io-remnant-public
- name: RemnantScrap
  property_count: 1
  slug: arcnm-io-remnant-scrap
- name: StockFormatPublic
  property_count: 17
  slug: arcnm-io-stock-format-public
- name: SubcontractorCreate
  property_count: 6
  slug: arcnm-io-subcontractor-create
- name: SubcontractorPublic
  property_count: 11
  slug: arcnm-io-subcontractor-public
- name: SubcontractorUpdate
  property_count: 6
  slug: arcnm-io-subcontractor-update
- name: ToolCatalogueItemPublic
  property_count: 22
  slug: arcnm-io-tool-catalogue-item-public
- name: ToolImportRequest
  property_count: 2
  slug: arcnm-io-tool-import-request
- name: UploadAndQuoteJSON
  property_count: 30
  slug: arcnm-io-upload-and-quote-json
- name: VDI3258Inputs
  property_count: 16
  slug: arcnm-io-vdi3258-inputs
- name: WorkpieceMaterialGroupPublic
  property_count: 11
  slug: arcnm-io-workpiece-material-group-public
jsonld:
- class_count: 120
  name: Arcnm Io Context
  property_count: 514
  slug: arcnm-io-context
layout: provider
modified: '2026-11-01'
name: ARCNM
nav: Providers
network: true
overview: 'ARCNM publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Calculations API, Calibration API, Datasets API, and 14 more. Tagged areas include Manufacturing, Costing, CAD, and Engineering.


  The ARCNM catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ARCNM''s developer surface includes authentication, signup flow, documentation, API reference, getting-started guide, support, pricing, and 30 more developer resources.'
random_paper: 30
rate_limits:
- limit_count: 4
  name: ARCNM Rate Limits
  slug: arcnm-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: ARCNM API Rules
  rule_count: 54
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 10
  slug: arcnm-io-rules
scopes:
- name: ARCNM Scopes
  scope_count: 0
  slug: arcnm-io-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 53.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.52
  coverage:
    artifact_dirs: 35
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 61.6
    developer_ergonomics: 59.8
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 5.9
      total: 17
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 100.0
screenshot: https://apis.io/screenshots/arcnm-io/arcnm-io-2026-12-08T192759.png
security:
- kind: authentication
  name: ARCNM Authentication
  slug: arcnm-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ARCNM Domain Security
  slug: arcnm-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ARCNM Vulnerability Disclosure
  slug: arcnm-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: arcnm-io
tags:
- Manufacturing
- Costing
- CAD
- Engineering
website: https://arcnm.io/
---
