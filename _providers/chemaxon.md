---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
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
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 153
  human_in_the_loop: 1
  name: Chemaxon Agentic Access
  operation_count: 258
  slug: chemaxon-agentic-access
  summary_line: 258 operations · 153 acting · 1 human-in-the-loop
api_count: 9
apis:
- baseURL: https://jchem-microservices.chemaxon.com/jws-calculations
  baseurl_source: declared
  description: Amendment related operations
  name: Chemaxon Amendment API
  slug: chemaxon-amendment-api
- baseURL: https://jchem-microservices.chemaxon.com/jws-calculations
  baseurl_source: declared
  description: Audit related operations
  name: Chemaxon Audit API
  slug: chemaxon-audit-api
- baseURL: https://jchem-microservices.chemaxon.com/structure-manipulation
  baseurl_source: declared
  description: This controller lets you assign mapping values to atoms
  name: Chemaxon Auto Mapper API
  slug: chemaxon-automapper-api
- baseURL: https://jchem-microservices.chemaxon.com/jws-checker-fixer
  baseurl_source: declared
  description: The Builtin Checker API from Chemaxon — 65 operation(s) for builtin checker.
  name: Chemaxon Builtin Checker API
  slug: chemaxon-builtin-checker-api
- baseURL: https://jchem-microservices.chemaxon.com/jws-calculations
  baseurl_source: declared
  description: Bulk amendment related operations
  name: Chemaxon Bulk amendment API
  slug: chemaxon-bulk-amendment-api
- baseURL: https://jchem-microservices.chemaxon.com/jws-calculations
  baseurl_source: declared
  description: Bulk registration related operations
  name: Chemaxon Bulk registration API
  slug: chemaxon-bulk-registration-api
- baseURL: https://jchem-microservices.chemaxon.com/jws-calculations
  baseurl_source: declared
  description: Bulk upload related operations
  name: Chemaxon Bulk upload API
  slug: chemaxon-bulk-upload-api
- baseURL: https://jchem-microservices.chemaxon.com/jws-calculations
  baseurl_source: declared
  description: The Calculator API from Chemaxon — 25 operation(s) for calculator.
  name: Chemaxon Calculator API
  slug: chemaxon-calculator-api
- baseURL: https://jchem-microservices.chemaxon.com/jws-checker-fixer
  baseurl_source: declared
  description: The Checker API from Chemaxon — 1 operation(s) for checker.
  name: Chemaxon Checker API
  slug: chemaxon-checker-api
- baseURL: https://jchem-microservices.chemaxon.com/jws-checker-fixer
  baseurl_source: declared
  description: The Checker Descriptor API from Chemaxon — 4 operation(s) for checker descriptor.
  name: Chemaxon Checker Descriptor API
  slug: chemaxon-checker-descriptor-api
- baseURL: https://jchem-microservices.chemaxon.com/jws-checker-fixer
  baseurl_source: declared
  description: The Checker Fixer API from Chemaxon — 3 operation(s) for checker fixer.
  name: Chemaxon Checker Fixer API
  slug: chemaxon-checker-fixer-api
- baseURL: https://jchem-microservices.chemaxon.com/jws-reactor
  baseurl_source: declared
  description: The Chemaxon built-in reactions API from Chemaxon — 2 operation(s) for chemaxon built-in reactions.
  name: Chemaxon Chemaxon built-in reactions API
  slug: chemaxon-chemaxon-built-in-reactions-api
- baseURL: https://jchem-microservices.chemaxon.com/jws-calculations
  baseurl_source: declared
  description: The Chemical-term evaluation API from Chemaxon — 1 operation(s) for chemical-term evaluation.
  name: Chemaxon Chemical-term evaluation API
  slug: chemaxon-chemical-term-evaluation-api
- baseURL: https://jchem-microservices.chemaxon.com/structure-manipulation
  baseurl_source: declared
  description: The CIP Stereo Calculator API from Chemaxon — 1 operation(s) for cip stereo calculator.
  name: Chemaxon CIP Stereo Calculator API
  slug: chemaxon-cip-stereo-calculator-api
- baseURL: https://jchem-microservices.chemaxon.com/jwsdb
  baseurl_source: declared
  description: Endpoint to color substructure hits in molecules
  name: Chemaxon Color substructure hits API
  slug: chemaxon-color-substructure-hits-api
- baseURL: https://jchem-microservices.chemaxon.com/jws-calculations
  baseurl_source: declared
  description: Compound retriever related operations
  name: Chemaxon Compound retriever API
  slug: chemaxon-compound-retriever-api
- baseURL: https://jchem-microservices.chemaxon.com/jwsdb
  baseurl_source: declared
  description: Endpoints to monitor and manage the different database versions and the automatic update process (the so-called "reindexing") from one version to another
  name: Chemaxon Database version management API
  slug: chemaxon-database-version-management-api
- baseURL: https://jchem-microservices.chemaxon.com/jws-taskmanager
  baseurl_source: declared
  description: Use this controller to handle async and background tasks
  name: Chemaxon Db Work queue handler controller API
  slug: chemaxon-db-work-queue-handler-controller-api
- baseURL: https://jchem-microservices.chemaxon.com/jws-calculations
  baseurl_source: declared
  description: Dictionary related operations.
  name: Chemaxon Dictionary API
  slug: chemaxon-dictionary-api
- baseURL: https://jchem-microservices.chemaxon.com/jws-calculations
  baseurl_source: declared
  description: Downstream related operations
  name: Chemaxon Downstream API
  slug: chemaxon-downstream-api
- baseURL: https://jchem-microservices.chemaxon.com/structure-manipulation
  baseurl_source: declared
  description: Endpoint to extract textbox content from molecules
  name: Chemaxon Extractor API
  slug: chemaxon-extractor-api
- baseURL: https://jchem-microservices.chemaxon.com/jws-calculations
  baseurl_source: declared
  description: Information about Forms and Fields
  name: Chemaxon Forms API
  slug: chemaxon-forms-api
- baseURL: https://jchem-microservices.chemaxon.com/structure-manipulation
  baseurl_source: declared
  description: These endpoints can cut molecules into fragments
  name: Chemaxon Fragmenter API
  slug: chemaxon-fragmenter-api
- baseURL: https://jchem-microservices.chemaxon.com/jws-calculations
  baseurl_source: declared
  description: The JSON Converter API from Chemaxon — 2 operation(s) for json converter.
  name: Chemaxon JSON Converter API
  slug: chemaxon-json-converter-api
- baseURL: https://jchem-microservices.chemaxon.com/jws-markush
  baseurl_source: declared
  description: The Markush API from Chemaxon — 1 operation(s) for markush.
  name: Chemaxon Markush API
  slug: chemaxon-markush-api
- baseURL: https://jchem-microservices.chemaxon.com/structure-manipulation
  baseurl_source: declared
  description: The Molecule Cleaner API from Chemaxon — 1 operation(s) for molecule cleaner.
  name: Chemaxon Molecule Cleaner API
  slug: chemaxon-molecule-cleaner-api
- baseURL: https://jchem-microservices.chemaxon.com/jwsio
  baseurl_source: declared
  description: The Molecule format converter API from Chemaxon — 13 operation(s) for molecule format converter.
  name: Chemaxon Molecule format converter API
  slug: chemaxon-molecule-format-converter-api
- baseURL: https://jchem-microservices.chemaxon.com/structure-manipulation
  baseurl_source: declared
  description: The Molecule Standardizer API from Chemaxon — 4 operation(s) for molecule standardizer.
  name: Chemaxon Molecule Standardizer API
  slug: chemaxon-molecule-standardizer-api
- baseURL: https://jchem-microservices.chemaxon.com/jwsdb
  baseurl_source: declared
  description: Use this service to get information about the molecule types. These types specify what to do with a structure during search. You can fine tune the search logic with different aromatization, tautomeriz
  name: Chemaxon Molecule type information API
  slug: chemaxon-molecule-type-information-api
- baseURL: https://jchem-microservices.chemaxon.com/structure-manipulation
  baseurl_source: declared
  description: The Multistep reaction controller API from Chemaxon — 2 operation(s) for multistep reaction controller.
  name: Chemaxon Multistep reaction controller API
  slug: chemaxon-multistep-reaction-controller-api
- baseURL: https://jchem-microservices.chemaxon.com/structure-manipulation
  baseurl_source: declared
  description: Use this controller to create r-group decompositions of targets for given query.
  name: Chemaxon R-group decomposition API
  slug: chemaxon-r-group-decomposition-api
- baseURL: https://jchem-microservices.chemaxon.com/structure-manipulation
  baseurl_source: declared
  description: The Reaction Converter API from Chemaxon — 1 operation(s) for reaction converter.
  name: Chemaxon Reaction Converter API
  slug: chemaxon-reaction-converter-api
- baseURL: https://jchem-microservices.chemaxon.com/jws-reactor
  baseurl_source: declared
  description: The Reactor API from Chemaxon — 2 operation(s) for reactor.
  name: Chemaxon Reactor API
  slug: chemaxon-reactor-api
- baseURL: https://jchem-microservices.chemaxon.com/jws-taskmanager
  baseurl_source: declared
  description: Use this controller to handle async and background tasks
  name: Chemaxon Reactor Work queue handler controller API
  slug: chemaxon-reactor-work-queue-handler-controller-api
- baseURL: https://jchem-microservices.chemaxon.com/jws-calculations
  baseurl_source: declared
  description: Registration related operations
  name: Chemaxon Registration API
  slug: chemaxon-registration-api
- baseURL: https://jchem-microservices.chemaxon.com/jws-calculations
  baseurl_source: declared
  description: Structure search and export related operations.
  name: Chemaxon Search API
  slug: chemaxon-search-api
- baseURL: https://jchem-microservices.chemaxon.com/jwsdb
  baseurl_source: declared
  description: Endpoints to search for query structure in specified list of target structures while using standardization on structures
  name: Chemaxon Standardized molecule search API
  slug: chemaxon-standardized-molecule-search-api
- baseURL: https://jchem-microservices.chemaxon.com/jwsdb
  baseurl_source: declared
  description: Use this controller to manage molecule collections that also has non chemical data assigned to structures. Create (or delete) a collection (a.k.a. ''table''). Insert / delete / update chemical structu
  name: Chemaxon Store and search molecules and non chemical data API
  slug: chemaxon-store-and-search-molecules-and-non-chemical-data-api
- baseURL: https://jchem-microservices.chemaxon.com/jws-calculations
  baseurl_source: declared
  description: Structure details and matching related operations.
  name: Chemaxon Structure details API
  slug: chemaxon-structure-details-api
- baseURL: https://jchem-microservices.chemaxon.com/jws-calculations
  baseurl_source: declared
  description: Structure search and export related queries.
  name: Chemaxon Submission API
  slug: chemaxon-submission-api
artifact_total: 135
common:
- group: other
  href: https://artifacts.apis.io/chemaxon/capabilities/chemaxon-capability-edges.yml
  title: Chemaxon Business Capability Map
  type: CapabilityMap
  url: capabilities/chemaxon-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/chemaxon/agentic-access/chemaxon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chemaxon-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/chemaxon/rules/chemaxon-rules.yml
  title: ''
  type: Spectral
  url: rules/chemaxon-rules.yml
- group: design
  href: https://artifacts.apis.io/chemaxon/json-ld/chemaxon-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chemaxon-context.jsonld
- group: design
  href: https://artifacts.apis.io/chemaxon/vocabulary/chemaxon-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chemaxon-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chemaxon/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chemaxon/data-model/chemaxon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chemaxon-data-model.yml
- group: design
  href: https://artifacts.apis.io/chemaxon/components/chemaxon-components.yml
  title: ''
  type: Components
  url: components/chemaxon-components.yml
- group: operate
  href: https://artifacts.apis.io/chemaxon/changelog/chemaxon-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chemaxon-changelog.yml
- group: design
  href: https://artifacts.apis.io/chemaxon/conventions/chemaxon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chemaxon-conventions.yml
- group: start
  href: https://artifacts.apis.io/chemaxon/sandbox/chemaxon-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/chemaxon-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/chemaxon/authentication/chemaxon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chemaxon-authentication.yml
- group: operate
  href: https://artifacts.apis.io/chemaxon/lifecycle/chemaxon-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/chemaxon-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chemaxon/lifecycle/chemaxon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chemaxon-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chemaxon/errors/chemaxon-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chemaxon-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chemaxon/conformance/chemaxon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chemaxon-conformance.yml
- group: other
  href: https://artifacts.apis.io/chemaxon/overlays/chemaxon-calculations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chemaxon-calculations-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/chemaxon/llms/chemaxon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chemaxon-llms.txt
- group: agent
  href: https://artifacts.apis.io/chemaxon/well-known/chemaxon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chemaxon-well-known.yml
- group: other
  href: https://artifacts.apis.io/chemaxon/hosts/chemaxon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chemaxon-hosts.yml
- group: build
  href: https://artifacts.apis.io/chemaxon/integrations/chemaxon-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chemaxon-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chemaxon/vendors/chemaxon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chemaxon-vendors.yml
- group: build
  href: https://artifacts.apis.io/chemaxon/packages/chemaxon-packages.yml
  title: ''
  type: SDKs
  url: packages/chemaxon-packages.yml
- group: build
  href: https://artifacts.apis.io/chemaxon/packages/chemaxon-packages.yml
  title: ''
  type: Packages
  url: packages/chemaxon-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.certara.com/leadership/
- group: auth
  href: https://artifacts.apis.io/chemaxon/security/chemaxon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chemaxon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chemaxon.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.chemaxon.com/latest/index.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.chemaxon.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.chemaxon.com/jchem/developer/beans/api/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.chemaxon.com/python_api/apidocs/chemaxon.html
- group: operate
  title: ''
  type: Support
  url: https://certara.my.site.com/support/s/
- group: company
  title: ''
  type: Blog
  url: https://www.certara.com/resources/blogs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chemaxon
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.chemaxon.com/latest/legal_terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.chemaxon.com/latest/legal_privacy-policy.html
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.certara.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.certara.com/company/news/
- group: operate
  title: ''
  type: Contact
  url: https://www.certara.com/company/contact/
- group: commercial
  href: https://artifacts.apis.io/chemaxon/terms/chemaxon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chemaxon-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/chemaxon/data-license/chemaxon-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chemaxon-data-license.yml
created: '2026-11-03'
description: Chemaxon is a cheminformatics software company, now part of Certara (chemaxon.com redirects to certara.com/chemaxon), offering 'a complete cheminformatics workbench for molecule design, property calculation, search, data management, and more.' Its products include Marvin chemical drawing, JChem Base and JChem Microservices, Design Hub, Compound Registration, calculators and standardizer toolkits, with developer documentation at docs.chemaxon.com and Java, .NET and Python API references at apidocs.chemaxon.com.
image: https://www.certara.com/wp-content/uploads/2025/03/Chemaxon.png
json_schemas:
- name: AdvancedAutoRegisterRequest
  property_count: 10
  slug: chemaxon-advanced-auto-register-request
- name: AromatizerRequest
  property_count: 5
  slug: chemaxon-aromatizer-request
- name: AuditSummary
  property_count: 6
  slug: chemaxon-audit-summary
- name: AutoMapperRequest
  property_count: 4
  slug: chemaxon-auto-mapper-request
- name: BatchMolConvertRequest
  property_count: 4
  slug: chemaxon-batch-mol-convert-request
- name: BatchMolConvertResponseElement
  property_count: 3
  slug: chemaxon-batch-mol-convert-response-element
- name: BulkAmendStatusRequestParams
  property_count: 3
  slug: chemaxon-bulk-amend-status-request-params
- name: BulkInsertRequest
  property_count: 8
  slug: chemaxon-bulk-insert-request
- name: BulkloaderAnalyzerRequest
  property_count: 3
  slug: chemaxon-bulkloader-analyzer-request
- name: BulkloaderResponse
  property_count: 3
  slug: chemaxon-bulkloader-response
- name: CalculatorsStructureRequestChemTermRequest
  property_count: 3
  slug: chemaxon-calculators-structure-request-chem-term-request
- name: CalculatorsStructureRequestNmrRequest
  property_count: 9
  slug: chemaxon-calculators-structure-request-nmr-request
- name: CalculatorsStructureRequestPkaRequest
  property_count: 10
  slug: chemaxon-calculators-structure-request-pka-request
- name: CalculatorsStructureRequestPolarSurfaceAreaRequest
  property_count: 7
  slug: chemaxon-calculators-structure-request-polar-surface-area-request
- name: CalculatorsStructureRequestStereoisomerRequest
  property_count: 9
  slug: chemaxon-calculators-structure-request-stereoisomer-request
- name: CalculatorsStructureRequestTopologyAnalyserRequest
  property_count: 15
  slug: chemaxon-calculators-structure-request-topology-analyser-request
- name: CheckerDescriptionResponse
  property_count: 4
  slug: chemaxon-checker-description-response
- name: CheckerResponse
  property_count: 16
  slug: chemaxon-checker-response
- name: CheckerWithFixersDescriptionResponse
  property_count: 5
  slug: chemaxon-checker-with-fixers-description-response
- name: CipStereoCalculatorRequest
  property_count: 2
  slug: chemaxon-cip-stereo-calculator-request
- name: CipStereoCalculatorResponse
  property_count: 3
  slug: chemaxon-cip-stereo-calculator-response
- name: DatabaseVersionStatusResponse
  property_count: 6
  slug: chemaxon-database-version-status-response
- name: DbAddStructuresRequest
  property_count: 2
  slug: chemaxon-db-add-structures-request
- name: DbTaskDescriptor
  property_count: 6
  slug: chemaxon-db-task-descriptor
- name: Dictionary
  property_count: 2
  slug: chemaxon-dictionary
- name: DownloadLog
  property_count: 8
  slug: chemaxon-download-log
- name: DownstreamMessageListResponse
  property_count: 1
  slug: chemaxon-downstream-message-list-response
- name: DownstreamStatusResponse
  property_count: 2
  slug: chemaxon-downstream-status-response
- name: ElementalAnalysisCalculatorsStructureRequest
  property_count: 6
  slug: chemaxon-elemental-analysis-calculators-structure-request
- name: EnumerationRequest
  property_count: 9
  slug: chemaxon-enumeration-request
- name: ExportSearchRequest
  property_count: 10
  slug: chemaxon-export-search-request
- name: FailedStructuresResponse
  property_count: 2
  slug: chemaxon-failed-structures-response
- name: FileDescriptor
  property_count: 2
  slug: chemaxon-file-descriptor
- name: FixerDescriptionResponse
  property_count: 4
  slug: chemaxon-fixer-description-response
- name: Form
  property_count: 5
  slug: chemaxon-form
- name: FullFragmentCombinedSearchRequest
  property_count: 10
  slug: chemaxon-full-fragment-combined-search-request
- name: FullFragmentSearchRequest
  property_count: 9
  slug: chemaxon-full-fragment-search-request
- name: HitDisplayRequest
  property_count: 8
  slug: chemaxon-hit-display-request
- name: HitDisplayResponse
  property_count: 2
  slug: chemaxon-hit-display-response
- name: HydrogenizerRequest
  property_count: 5
  slug: chemaxon-hydrogenizer-request
- name: InsertMoleculesResponse
  property_count: 9
  slug: chemaxon-insert-molecules-response
- name: ItemSearchResult
  property_count: 2
  slug: chemaxon-item-search-result
- name: LeverWrapper
  property_count: 1
  slug: chemaxon-lever-wrapper
- name: MarkushFragmentationResponse
  property_count: 2
  slug: chemaxon-markush-fragmentation-response
- name: MarkushReactionFragmentationResponse
  property_count: 2
  slug: chemaxon-markush-reaction-fragmentation-response
- name: MetalloceneCheckerResponse
  property_count: 8
  slug: chemaxon-metallocene-checker-response
- name: MolAppenderRequest
  property_count: 3
  slug: chemaxon-mol-appender-request
- name: MolConvertRequest
  property_count: 3
  slug: chemaxon-mol-convert-request
- name: MolConvertResponse
  property_count: 3
  slug: chemaxon-mol-convert-response
- name: MolSplitterRequest
  property_count: 3
  slug: chemaxon-mol-splitter-request
- name: MolWithPropertiesAppenderRequest
  property_count: 3
  slug: chemaxon-mol-with-properties-appender-request
- name: MoleculeTypeResponse
  property_count: 11
  slug: chemaxon-molecule-type-response
- name: MonitorResponse
  property_count: 5
  slug: chemaxon-monitor-response
- name: MultistepReactionDecomposerRequest
  property_count: 3
  slug: chemaxon-multistep-reaction-decomposer-request
- name: MultistepReactionRequest
  property_count: 4
  slug: chemaxon-multistep-reaction-request
- name: PublishTreesRequest
  property_count: 1
  slug: chemaxon-publish-trees-request
- name: ReactionConverterRequest
  property_count: 3
  slug: chemaxon-reaction-converter-request
- name: ReactionDetailedResponse
  property_count: 18
  slug: chemaxon-reaction-detailed-response
- name: ReactionFragmentationResponse
  property_count: 3
  slug: chemaxon-reaction-fragmentation-response
- name: ReactionListResponse
  property_count: 1
  slug: chemaxon-reaction-list-response
- name: ReactionRequestCombinatorialRequestOptions
  property_count: 8
  slug: chemaxon-reaction-request-combinatorial-request-options
- name: ReactionRequestReactRequestOptions
  property_count: 8
  slug: chemaxon-reaction-request-react-request-options
- name: ReactorAddStructuresRequest
  property_count: 3
  slug: chemaxon-reactor-add-structures-request
- name: ReactorResponse
  property_count: 2
  slug: chemaxon-reactor-response
- name: ReactorTaskCreationRequest
  property_count: 2
  slug: chemaxon-reactor-task-creation-request
- name: ReactorTaskDescriptor
  property_count: 6
  slug: chemaxon-reactor-task-descriptor
- name: RegistryStructure
  property_count: 17
  slug: chemaxon-registry-structure
- name: RgroupDecomposerRequest
  property_count: 3
  slug: chemaxon-rgroup-decomposer-request
- name: SearchRequest
  property_count: 9
  slug: chemaxon-search-request
- name: StandardizedDuplicateFilterRequest
  property_count: 3
  slug: chemaxon-standardized-duplicate-filter-request
- name: StandardizedMolSearchRequest
  property_count: 4
  slug: chemaxon-standardized-mol-search-request
- name: StatelessSimilaritySearchRequest
  property_count: 5
  slug: chemaxon-stateless-similarity-search-request
- name: StructureIdPair
  property_count: 2
  slug: chemaxon-structure-id-pair
- name: StructureWithSimilarity
  property_count: 3
  slug: chemaxon-structure-with-similarity
- name: Submission
  property_count: 0
  slug: chemaxon-submission
- name: SubmissionSearchRequestParams
  property_count: 19
  slug: chemaxon-submission-search-request-params
- name: SubmissionStatus
  property_count: 0
  slug: chemaxon-submission-status
- name: SubstructureCombinedSearchRequest
  property_count: 11
  slug: chemaxon-substructure-combined-search-request
- name: SubstructureSearchRequest
  property_count: 10
  slug: chemaxon-substructure-search-request
- name: UploadSubmissionStatistics
  property_count: 13
  slug: chemaxon-upload-submission-statistics
- name: ValidateAutoRegistrationRequest
  property_count: 10
  slug: chemaxon-validate-auto-registration-request
- name: XmlBasedCheckerFixerRequest
  property_count: 4
  slug: chemaxon-xml-based-checker-fixer-request
jsonld:
- class_count: 120
  name: Chemaxon Context
  property_count: 276
  slug: chemaxon-context
layout: provider
modified: '2026-11-03'
name: Chemaxon
nav: Providers
network: true
overview: 'Chemaxon publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 40 APIs, including Amendment API, Audit API, Auto Mapper API, and 37 more. Tagged areas include Company, Cheminformatics, Chemistry, Drug Discovery, and Life Sciences.


  The Chemaxon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Chemaxon''s developer surface includes changelog, sandbox, authentication, documentation, API reference, support, engineering blog, and 34 more developer resources.'
plans:
- name: Chemaxon Plans Pricing
  plan_count: 0
  slug: chemaxon-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Chemaxon Rate Limits
  slug: chemaxon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Chemaxon API Rules
  rule_count: 44
  severity_counts:
    error: 26
    hint: 0
    info: 4
    warn: 14
  slug: chemaxon-rules
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 12.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 49.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.37
  coverage:
    artifact_dirs: 36
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 35.6
    contract_quality: 62.6
    developer_ergonomics: 57.6
    discoverability: 82.1
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 67.5
      derived: 0
      marker_coverage: 0.0
      total: 40
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/chemaxon/chemaxon-2026-12-08T195917.png
security:
- kind: authentication
  name: Chemaxon Authentication
  slug: chemaxon-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Chemaxon Domain Security
  slug: chemaxon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: calculate-molecular-properties
  slug: chemaxon-calculate-molecular-properties
  url: https://artifacts.apis.io/chemaxon/skills/chemaxon-calculate-molecular-properties.md
- name: check-and-fix-structures
  slug: chemaxon-check-and-fix-structures
  url: https://artifacts.apis.io/chemaxon/skills/chemaxon-check-and-fix-structures.md
- name: convert-chemical-structures
  slug: chemaxon-convert-chemical-structures
  url: https://artifacts.apis.io/chemaxon/skills/chemaxon-convert-chemical-structures.md
- name: register-compound
  slug: chemaxon-register-compound
  url: https://artifacts.apis.io/chemaxon/skills/chemaxon-register-compound.md
- name: run-reaction
  slug: chemaxon-run-reaction
  url: https://artifacts.apis.io/chemaxon/skills/chemaxon-run-reaction.md
- name: search-structure-database
  slug: chemaxon-search-structure-database
  url: https://artifacts.apis.io/chemaxon/skills/chemaxon-search-structure-database.md
slug: chemaxon
tags:
- Company
- Cheminformatics
- Chemistry
- Drug Discovery
- Life Sciences
- Molecular Modeling
- Software Development Kits
website: https://chemaxon.com
---
