---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Reactome Agentic Access
  operation_count: 122
  slug: reactome-agentic-access
  summary_line: 122 operations · 7 acting
api_count: 3
apis:
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: 'Reactome Data: Search engines discovery schema'
  name: Reactome Discover API
  slug: reactome-discover-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: 'Reactome Data: Disease related queries'
  name: Reactome Diseases API
  slug: reactome-diseases-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: Methods to download different views of a result
  name: Reactome Download API
  slug: reactome-download-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: 'Reactome Data: PhysicalEntity queries'
  name: Reactome Entities API
  slug: reactome-entities-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: 'Reactome Data: Queries related to events'
  name: Reactome Events API
  slug: reactome-events-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: 'Reactome Data: Format Exporter'
  name: Reactome Exporter API
  slug: reactome-exporter-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: Queries for only one identifier
  name: Reactome Identifier API
  slug: reactome-identifier-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: Queries for multiple identifiers
  name: Reactome Identifiers API
  slug: reactome-identifiers-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: Imports an external result
  name: Reactome Import API
  slug: reactome-import-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: Molecule interactors
  name: Reactome Interactors API
  slug: reactome-interactors-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: 'Reactome Data: Orthology related queries'
  name: Reactome Orthology API
  slug: reactome-orthology-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: 'Reactome Data: Queries related to participants'
  name: Reactome Participants API
  slug: reactome-participants-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: 'Reactome Data: Pathway related queries'
  name: Reactome Pathways API
  slug: reactome-pathways-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: 'Reactome Data: Person queries'
  name: Reactome Person API
  slug: reactome-person-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: 'Reactome Data: Common data retrieval'
  name: Reactome Query API
  slug: reactome-query-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: 'Reactome xRefs: ReferenceEntity queries'
  name: Reactome References API
  slug: reactome-references-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: Retrieves report files in PDF format
  name: Reactome Report API
  slug: reactome-report-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: 'Reactome Data: Schema class queries'
  name: Reactome Schema API
  slug: reactome-schema-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: Reactome Search
  name: Reactome Search API
  slug: reactome-search-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: Previous queries filter
  name: Reactome Token API
  slug: reactome-token-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: The contact-controller API from Reactome, for contact-controller.
  name: Reactome Contact Controller API
  slug: reactome-contact-controller-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: 'Reactome Data: Content page queries (TOC, DOI, Contributors)'
  name: Reactome Content API
  slug: reactome-content-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: The expression API from Reactome, for expression.
  name: Reactome Expression API
  slug: reactome-expression-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: The Content Service API from Reactome, for content service.
  name: Reactome Content Service API
  slug: reactome-content-service-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: Database info queries
  name: Reactome Database API
  slug: reactome-database-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: Identifiers mapping methods
  name: Reactome Mapping API
  slug: reactome-mapping-api
- baseURL: https://reactome.org/ContentService
  baseurl_source: declared
  description: Species comparison
  name: Reactome Species API
  slug: reactome-species-api
artifact_total: 136
collections:
- collection_type: open
  name: Pathway Analysis Service database API
  slug: open-reactome-database-api
- collection_type: open
  name: Pathway Analysis Service database discover API
  slug: open-reactome-discover-api
- collection_type: open
  name: Pathway Analysis Service database diseases API
  slug: open-reactome-diseases-api
- collection_type: open
  name: Pathway Analysis Service database download API
  slug: open-reactome-download-api
- collection_type: open
  name: Pathway Analysis Service database entities API
  slug: open-reactome-entities-api
- collection_type: open
  name: Pathway Analysis Service database events API
  slug: open-reactome-events-api
- collection_type: open
  name: Pathway Analysis Service database exporter API
  slug: open-reactome-exporter-api
- collection_type: open
  name: Pathway Analysis Service database identifier API
  slug: open-reactome-identifier-api
- collection_type: open
  name: Pathway Analysis Service database identifiers API
  slug: open-reactome-identifiers-api
- collection_type: open
  name: Pathway Analysis Service database import API
  slug: open-reactome-import-api
- collection_type: open
  name: Pathway Analysis Service database interactors API
  slug: open-reactome-interactors-api
- collection_type: open
  name: Pathway Analysis Service database mapping API
  slug: open-reactome-mapping-api
- collection_type: open
  name: Pathway Analysis Service database orthology API
  slug: open-reactome-orthology-api
- collection_type: open
  name: Pathway Analysis Service database participants API
  slug: open-reactome-participants-api
- collection_type: open
  name: Pathway Analysis Service database pathways API
  slug: open-reactome-pathways-api
- collection_type: open
  name: Pathway Analysis Service database person API
  slug: open-reactome-person-api
- collection_type: open
  name: Pathway Analysis Service database query API
  slug: open-reactome-query-api
- collection_type: open
  name: Pathway Analysis Service database references API
  slug: open-reactome-references-api
- collection_type: open
  name: Pathway Analysis Service database report API
  slug: open-reactome-report-api
- collection_type: open
  name: Pathway Analysis Service database schema API
  slug: open-reactome-schema-api
- collection_type: open
  name: Pathway Analysis Service database search API
  slug: open-reactome-search-api
- collection_type: open
  name: Pathway Analysis Service database species API
  slug: open-reactome-species-api
- collection_type: open
  name: Pathway Analysis Service database token API
  slug: open-reactome-token-api
common:
- group: design
  href: https://artifacts.apis.io/reactome/rules/reactome-rules.yml
  title: ''
  type: Spectral
  url: rules/reactome-rules.yml
- group: design
  href: https://artifacts.apis.io/reactome/rules/reactome-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/reactome-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/reactome/json-ld/reactome-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reactome-context.jsonld
- group: design
  href: https://artifacts.apis.io/reactome/vocabulary/reactome-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reactome-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/reactome/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/reactome/data-model/reactome-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reactome-data-model.yml
- group: operate
  href: https://artifacts.apis.io/reactome/changelog/reactome-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/reactome-changelog.yml
- group: design
  href: https://artifacts.apis.io/reactome/errors/reactome-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reactome-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reactome/conformance/reactome-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reactome-conformance.yml
- group: other
  href: https://artifacts.apis.io/reactome/hosts/reactome-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reactome-hosts.yml
- group: other
  href: https://artifacts.apis.io/reactome/vendors/reactome-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/reactome-vendors.yml
- group: build
  href: https://artifacts.apis.io/reactome/packages/reactome-packages.yml
  title: ''
  type: SDKs
  url: packages/reactome-packages.yml
- group: build
  href: https://artifacts.apis.io/reactome/packages/reactome-packages.yml
  title: ''
  type: Packages
  url: packages/reactome-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.reactome.org/
- group: agent
  href: https://artifacts.apis.io/reactome/agentic-access/reactome-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reactome-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/reactome/security/reactome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reactome-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reactome.org/
- group: docs
  title: ''
  type: Documentation
  url: https://reactome.org/documentation
- group: start
  title: ''
  type: DeveloperPortal
  url: https://reactome.org/dev
- group: design
  title: ''
  type: DataModel
  url: https://reactome.org/documentation/data-model
- group: operate
  title: ''
  type: FAQ
  url: https://reactome.org/documentation/faq
- group: build
  title: ''
  type: GitHub
  url: https://github.com/reactome
- group: company
  title: ''
  type: Blog
  url: https://reactome.org/about/news
- group: commercial
  title: ''
  type: License
  url: https://reactome.org/license
- group: operate
  title: ''
  type: Contact
  url: https://reactome.org/about/contact-us
- group: company
  title: ''
  type: About
  url: https://reactome.org/about
- group: commercial
  href: https://artifacts.apis.io/reactome/terms/reactome-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reactome-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/reactome/data-license/reactome-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reactome-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/reactome/reactome-mcp
created: '2026-06-13'
description: Reactome is a free, open-source, curated, and peer-reviewed biological pathway database. It provides comprehensive pathway data covering human biology and orthologous reactions for over 14 non-human species including mouse, rat, yeast, and fruit fly. The platform exposes two primary REST APIs — the Content Service for querying pathway data, molecular interactions, species comparisons, and reaction network visualization, and the Analysis Service for pathway enrichment analysis of gene and protein identifier lists. Both APIs are freely accessible without authentication, fully documented with OpenAPI (Swagger), and cross-referenced with major biological databases including NCBI, Ensembl, UniProt, KEGG, ChEBI, PubMed, and Gene Ontology. Data is authored by expert biologist researchers and maintained by Reactome editorial staff.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reactome.png
json_schemas:
- name: AnalysisResult
  property_count: 8
  slug: analysis-service-analysisresult
- name: AnalysisSummary
  property_count: 11
  slug: analysis-service-analysissummary
- name: Bin
  property_count: 2
  slug: analysis-service-bin
- name: EntityStatistics
  property_count: 11
  slug: analysis-service-entitystatistics
- name: ExpressionSummary
  property_count: 3
  slug: analysis-service-expressionsummary
- name: ExternalAnalysisReaction
  property_count: 3
  slug: analysis-service-externalanalysisreaction
- name: ExternalAnalysisResult
  property_count: 5
  slug: analysis-service-externalanalysisresult
- name: ExternalAnalysisSummary
  property_count: 10
  slug: analysis-service-externalanalysissummary
- name: ExternalExpressionSummary
  property_count: 3
  slug: analysis-service-externalexpressionsummary
- name: ExternalIdentifier
  property_count: 3
  slug: analysis-service-externalidentifier
- name: ExternalInteraction
  property_count: 2
  slug: analysis-service-externalinteraction
- name: ExternalInteractor
  property_count: 3
  slug: analysis-service-externalinteractor
- name: ExternalMainIdentifier
  property_count: 2
  slug: analysis-service-externalmainidentifier
- name: ExternalPathwayNodeData
  property_count: 4
  slug: analysis-service-externalpathwaynodedata
- name: ExternalPathwayNodeSummary
  property_count: 7
  slug: analysis-service-externalpathwaynodesummary
- name: ExternalSpeciesNode
  property_count: 3
  slug: analysis-service-externalspeciesnode
- name: ExternalStatistics
  property_count: 15
  slug: analysis-service-externalstatistics
- name: FoundElements
  property_count: 7
  slug: analysis-service-foundelements
- name: FoundEntities
  property_count: 6
  slug: analysis-service-foundentities
- name: FoundEntity
  property_count: 3
  slug: analysis-service-foundentity
- name: FoundInteractor
  property_count: 4
  slug: analysis-service-foundinteractor
- name: FoundInteractors
  property_count: 4
  slug: analysis-service-foundinteractors
- name: IdentifierMap
  property_count: 2
  slug: analysis-service-identifiermap
- name: IdentifierSummary
  property_count: 2
  slug: analysis-service-identifiersummary
- name: MappedEntity
  property_count: 2
  slug: analysis-service-mappedentity
- name: MappedIdentifier
  property_count: 3
  slug: analysis-service-mappedidentifier
- name: PathwayBase
  property_count: 4
  slug: analysis-service-pathwaybase
- name: PathwaySummary
  property_count: 8
  slug: analysis-service-pathwaysummary
- name: ReactionStatistics
  property_count: 4
  slug: analysis-service-reactionstatistics
- name: ResourceSummary
  property_count: 3
  slug: analysis-service-resourcesummary
- name: SpeciesFilteredResult
  property_count: 3
  slug: analysis-service-speciesfilteredresult
- name: SpeciesSummary
  property_count: 5
  slug: analysis-service-speciessummary
- name: ComponentOf
  property_count: 5
  slug: content-service-componentof
- name: CrossReferenceResult
  property_count: 3
  slug: content-service-crossreferenceresult
- name: CustomInteraction
  property_count: 12
  slug: content-service-custominteraction
- name: CustomPsicquicResource
  property_count: 1
  slug: content-service-custompsicquicresource
- name: DatabaseObject
  property_count: 8
  slug: content-service-databaseobject
- name: DiagramOccurrencesResult
  property_count: 4
  slug: content-service-diagramoccurrencesresult
- name: DiagramResult
  property_count: 3
  slug: content-service-diagramresult
- name: Entry
  property_count: 47
  slug: content-service-entry
- name: EventProjection
  property_count: 20
  slug: content-service-eventprojection
- name: FacetContainer
  property_count: 2
  slug: content-service-facetcontainer
- name: FacetList
  property_count: 2
  slug: content-service-facetlist
- name: FacetMapping
  property_count: 6
  slug: content-service-facetmapping
- name: FireworksOccurrencesResult
  property_count: 2
  slug: content-service-fireworksoccurrencesresult
- name: FireworksResult
  property_count: 4
  slug: content-service-fireworksresult
- name: GroupedResult
  property_count: 5
  slug: content-service-groupedresult
- name: IconPhysicalEntity
  property_count: 5
  slug: content-service-iconphysicalentity
- name: Interactor
  property_count: 7
  slug: content-service-interactor
- name: InteractorEntity
  property_count: 3
  slug: content-service-interactorentity
- name: Interactors
  property_count: 2
  slug: content-service-interactors
- name: PageableObject
  property_count: 6
  slug: content-service-pageableobject
- name: PageMapStringCollectionCrossReferenceResult
  property_count: 11
  slug: content-service-pagemapstringcollectioncrossreferenceresult
- name: Participant
  property_count: 4
  slug: content-service-participant
- name: ParticipantRefEntities
  property_count: 7
  slug: content-service-participantrefentities
- name: PathwayBrowserNode
  property_count: 7
  slug: content-service-pathwaybrowsernode
- name: PsicquicResource
  property_count: 4
  slug: content-service-psicquicresource
- name: Result
  property_count: 4
  slug: content-service-result
- name: SchemaCreator
  property_count: 0
  slug: content-service-schemacreator
- name: SchemaDataCatalog
  property_count: 3
  slug: content-service-schemadatacatalog
- name: SchemaDataDownload
  property_count: 4
  slug: content-service-schemadatadownload
- name: SchemaDataSet
  property_count: 13
  slug: content-service-schemadataset
- name: SchemaNode
  property_count: 3
  slug: content-service-schemanode
- name: ShortCrossReference
  property_count: 3
  slug: content-service-shortcrossreference
- name: SimpleDatabaseObject
  property_count: 5
  slug: content-service-simpledatabaseobject
- name: SimpleEventProjection
  property_count: 9
  slug: content-service-simpleeventprojection
- name: SimpleReferenceObject
  property_count: 3
  slug: content-service-simplereferenceobject
- name: Sort
  property_count: 3
  slug: content-service-sort
- name: Summary
  property_count: 5
  slug: content-service-summary
- name: TargetResult
  property_count: 3
  slug: content-service-targetresult
- name: TupleResult
  property_count: 2
  slug: content-service-tupleresult
- name: AnalysisResult
  property_count: 8
  slug: reactome-analysis-result
- name: DatabaseObject
  property_count: 8
  slug: reactome-database-object
- name: DiagramOccurrencesResult
  property_count: 4
  slug: reactome-diagram-occurrences-result
- name: DiagramResult
  property_count: 3
  slug: reactome-diagram-result
- name: Entry
  property_count: 47
  slug: reactome-entry
- name: FireworksOccurrencesResult
  property_count: 2
  slug: reactome-fireworks-occurrences-result
- name: FireworksResult
  property_count: 4
  slug: reactome-fireworks-result
jsonld:
- class_count: 0
  name: Reactome Context
  property_count: 94
  slug: reactome-context
layout: provider
modified: '2026-06-13'
name: Reactome
nav: Providers
network: true
overview: 'Reactome publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Discover API, Diseases API, Download API, and 24 more. Tagged areas include Biological Pathways, Bioinformatics, Life Sciences, Pathway Analysis, and Gene Enrichment.


  The Reactome catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Reactome''s developer surface includes changelog, documentation, FAQ, GitHub presence, engineering blog, and 24 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Reactome — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: reactome-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Reactome API Rules
  rule_count: 59
  severity_counts:
    error: 29
    hint: 0
    info: 11
    warn: 19
  slug: reactome-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 12.1
      score: 4.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.62
  coverage:
    artifact_dirs: 32
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.9
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 60.5
    developer_ergonomics: 29.7
    discoverability: 71.4
    operational_transparency: 33.3
  previous_composite: 25.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/reactome/reactome-2026-06-20T192632.png
security:
- kind: domain-security
  name: Reactome Domain Security
  slug: reactome-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: reactome-fetch-protein-info
  slug: reactome-fetch-protein-info
  url: https://artifacts.apis.io/reactome/skills/reactome-fetch-protein-info.md
- name: reactome-get-enhanced-entry
  slug: reactome-get-enhanced-entry
  url: https://artifacts.apis.io/reactome/skills/reactome-get-enhanced-entry.md
- name: reactome-get-references-and-cross-references
  slug: reactome-get-references-and-cross-references
  url: https://artifacts.apis.io/reactome/skills/reactome-get-references-and-cross-references.md
slug: reactome
tags:
- Biological Pathways
- Bioinformatics
- Life Sciences
- Pathway Analysis
- Gene Enrichment
- Molecular Interactions
- Systems Biology
- Open Science
website: https://reactome.org/
---
