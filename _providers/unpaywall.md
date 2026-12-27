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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Unpaywall Agentic Access
  operation_count: 2
  slug: unpaywall-agentic-access
  summary_line: 2 operations
api_count: 2
apis:
- baseURL: https://api.unpaywall.org/v2
  baseurl_source: declared
  description: Look up open access status by DOI
  name: Unpaywall DOI Lookup API
  slug: unpaywall-doi-lookup-api
- baseURL: https://api.unpaywall.org/v2
  baseurl_source: declared
  description: Search articles by title
  name: Unpaywall Search API
  slug: unpaywall-search-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Tag your own text with OpenAlex topics and keywords (/text)
  name: Unpaywall Aboutness API
  slug: unpaywall-aboutness-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Kinds of author on a byline (human, organization, software agent)
  name: Unpaywall Author Types API
  slug: unpaywall-author-types-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: People who create scholarly works
  name: Unpaywall Authors API
  slug: unpaywall-authors-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Fast typeahead search for any entity type
  name: Unpaywall Autocomplete API
  slug: unpaywall-autocomplete-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Research grants and funding awards
  name: Unpaywall Awards API
  slug: unpaywall-awards-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Saved, named sets of entities; see https://help.openalex.org/api/collections/
  name: Unpaywall Collections API
  slug: unpaywall-collections-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Legacy taxonomy of research areas (deprecated - use Topics instead)
  name: Unpaywall Concepts API
  slug: unpaywall-concepts-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Geographic continents (7 total)
  name: Unpaywall Continents API
  slug: unpaywall-continents-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: CRediT roles each author played on a work (14 total)
  name: Unpaywall Contributor Roles API
  slug: unpaywall-contributor-roles-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Geographic countries for filtering research by location
  name: Unpaywall Countries API
  slug: unpaywall-countries-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Corrections to OpenAlex data, submitted on user.openalex.org
  name: Unpaywall Curations API
  slug: unpaywall-curations-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Top-level categories in the topic hierarchy (4 total)
  name: Unpaywall Domains API
  slug: unpaywall-domains-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Second-level categories in the topic hierarchy (26 total)
  name: Unpaywall Fields API
  slug: unpaywall-fields-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Organizations that fund research
  name: Unpaywall Funders API
  slug: unpaywall-funders-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Bibliographic indexes that list works (Crossref, PubMed, DataCite, DOAJ, arXiv)
  name: Unpaywall Indexes API
  slug: unpaywall-indexes-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Types of institutions (education, healthcare, company, etc.)
  name: Unpaywall Institution Types API
  slug: unpaywall-institution-types-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Universities, research organizations, and other affiliations
  name: Unpaywall Institutions API
  slug: unpaywall-institutions-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Short phrases identified from works' topics
  name: Unpaywall Keywords API
  slug: unpaywall-keywords-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Languages of scholarly works
  name: Unpaywall Languages API
  slug: unpaywall-languages-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Open access licenses (CC BY, CC BY-SA, etc.)
  name: Unpaywall Licenses API
  slug: unpaywall-licenses-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Kinds of link between two works (citation, review, translation, part-of, pull notices)
  name: Unpaywall Link Types API
  slug: unpaywall-link-types-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Work-to-work links (citations, reviews, translations, part-of, pull notices), one work at a time
  name: Unpaywall Links API
  slug: unpaywall-links-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Every harvested copy of a work, one row per copy
  name: Unpaywall Locations API
  slug: unpaywall-locations-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Companies and organizations that publish scholarly works
  name: Unpaywall Publishers API
  slug: unpaywall-publishers-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Your key's daily budget, usage and per-second limits (/rate-limit)
  name: Unpaywall Rate Limits API
  slug: unpaywall-rate-limits-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Distinct affiliation strings as printed, with the institutions they resolve to
  name: Unpaywall Raw Affiliation Strings API
  slug: unpaywall-raw-affiliation-strings-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Saved searches and email alerts for new works (no credits); see https://help.openalex.org/api/alerts/
  name: Unpaywall Saved Searches API
  slug: unpaywall-saved-searches-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: UN Sustainable Development Goals (17 total)
  name: Unpaywall SDGs API
  slug: unpaywall-sdgs-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Curated lists of sources (e.g. DOAJ, Scopus, core)
  name: Unpaywall Source Lists API
  slug: unpaywall-source-lists-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Types of sources (journal, repository, conference, etc.)
  name: Unpaywall Source Types API
  slug: unpaywall-source-types-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Journals, repositories, and other venues where works are hosted
  name: Unpaywall Sources API
  slug: unpaywall-sources-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Research designs a work can have (randomized controlled trial, systematic review, ...)
  name: Unpaywall Study Designs API
  slug: unpaywall-study-designs-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Third-level categories in the topic hierarchy (254 total)
  name: Unpaywall Subfields API
  slug: unpaywall-subfields-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Research topics automatically assigned to works
  name: Unpaywall Topics API
  slug: unpaywall-topics-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Types of scholarly works (article, book, dataset, etc.)
  name: Unpaywall Work Types API
  slug: unpaywall-work-types-api
- baseURL: https://api.openalex.org
  baseurl_source: declared
  description: Scholarly documents like journal articles, books, datasets, and theses
  name: Unpaywall Works API
  slug: unpaywall-works-api
artifact_total: 131
collections:
- collection_type: open
  name: Unpaywall DOI Lookup API
  slug: open-unpaywall-doi-lookup-api
- collection_type: open
  name: Unpaywall DOI Lookup Search API
  slug: open-unpaywall-search-api
- collection_type: open
  name: Unpaywall API
  slug: open-unpaywall
common:
- group: other
  href: https://artifacts.apis.io/unpaywall/vendors/unpaywall-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unpaywall-vendors.yml
- group: design
  href: https://artifacts.apis.io/unpaywall/rules/unpaywall-rules.yml
  title: ''
  type: Spectral
  url: rules/unpaywall-rules.yml
- group: design
  href: https://artifacts.apis.io/unpaywall/rules/unpaywall-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/unpaywall-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/unpaywall/json-ld/unpaywall-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unpaywall-context.jsonld
- group: design
  href: https://artifacts.apis.io/unpaywall/vocabulary/unpaywall-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unpaywall-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/unpaywall/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/unpaywall/data-model/unpaywall-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unpaywall-data-model.yml
- group: design
  href: https://artifacts.apis.io/unpaywall/conventions/unpaywall-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unpaywall-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://help.openalex.org/security/
- group: auth
  href: https://artifacts.apis.io/unpaywall/authentication/unpaywall-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unpaywall-authentication.yml
- group: design
  href: https://artifacts.apis.io/unpaywall/errors/unpaywall-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unpaywall-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unpaywall/conformance/unpaywall-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unpaywall-conformance.yml
- group: agent
  href: https://artifacts.apis.io/unpaywall/llms/unpaywall-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unpaywall-llms.txt
- group: other
  href: https://artifacts.apis.io/unpaywall/hosts/unpaywall-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unpaywall-hosts.yml
- group: build
  href: https://artifacts.apis.io/unpaywall/integrations/unpaywall-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/unpaywall-integration-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.openalex.org/quickstart/
- group: auth
  href: https://artifacts.apis.io/unpaywall/security/unpaywall-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unpaywall-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/unpaywall/plans/unpaywall-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unpaywall-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/unpaywall/rate-limits/unpaywall-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unpaywall-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unpaywall/finops/unpaywall-finops.yml
  title: ''
  type: FinOps
  url: finops/unpaywall-finops.yml
- group: other
  href: https://artifacts.apis.io/unpaywall/capabilities/unpaywall-capability-edges.yml
  title: Unpaywall Business Capability Map
  type: CapabilityMap
  url: capabilities/unpaywall-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/unpaywall/agentic-access/unpaywall-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unpaywall-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/unpaywall/security/unpaywall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unpaywall-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ourresearch
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/impactstory
- group: company
  title: ''
  type: Website
  url: https://unpaywall.org
- group: docs
  title: ''
  type: Documentation
  url: https://unpaywall.org/products/api
- group: other
  title: ''
  type: DataFormat
  url: https://unpaywall.org/data-format
- group: operate
  title: ''
  type: Support
  url: https://support.unpaywall.org
- group: agent
  title: ''
  type: LlmsText
  url: https://unpaywall.org/llms.txt
coverage:
  checked: '2026-12-11'
  detail: Unpaywall's API documentation pages render only JavaScript shells and provide no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://unpaywall.org/products/api
  reason: js-rendered-docs
  state: unreadable
created: '2025-02-06'
description: The Unpaywall REST API gives anyone free, programmatic access to the Unpaywall database of open access scholarly articles. The database covers over 120 million articles with Crossref DOIs and provides free, legal full-text links where available, with metadata on OA status (gold, hybrid, bronze, green), host type (publisher, repository), version (published, accepted, submitted), and license information.
examples:
- key_count: 2
  name: Unpaywall Get Doi Example
  slug: unpaywall-get-doi-example
- key_count: 2
  name: Unpaywall Search Example
  slug: unpaywall-search-example
finops:
- has_sources: false
  method: generated
  name: Unpaywall Finops
  primary_unit: request
  service_category: API
  slug: unpaywall-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unpaywall.png
json_schemas:
- name: Unpaywall Article Object
  property_count: 23
  slug: unpaywall-article
- name: Author
  property_count: 25
  slug: unpaywall-author
- name: AuthorType
  property_count: 8
  slug: unpaywall-author-type
- name: AuthorTypesListResponse
  property_count: 2
  slug: unpaywall-author-types-list-response
- name: AuthorsListResponse
  property_count: 3
  slug: unpaywall-authors-list-response
- name: AutocompleteResponse
  property_count: 2
  slug: unpaywall-autocomplete-response
- name: AwardFull
  property_count: 29
  slug: unpaywall-award-full
- name: AwardsListResponse
  property_count: 2
  slug: unpaywall-awards-list-response
- name: CollectionCreate
  property_count: 6
  slug: unpaywall-collection-create
- name: CollectionImportCreate
  property_count: 4
  slug: unpaywall-collection-import-create
- name: CollectionImport
  property_count: 14
  slug: unpaywall-collection-import
- name: CollectionMembersAdded
  property_count: 3
  slug: unpaywall-collection-members-added
- name: Collection
  property_count: 9
  slug: unpaywall-collection
- name: CollectionUpdate
  property_count: 3
  slug: unpaywall-collection-update
- name: Concept
  property_count: 18
  slug: unpaywall-concept
- name: ConceptsListResponse
  property_count: 2
  slug: unpaywall-concepts-list-response
- name: Continent
  property_count: 8
  slug: unpaywall-continent
- name: ContinentsListResponse
  property_count: 2
  slug: unpaywall-continents-list-response
- name: ContributorRole
  property_count: 9
  slug: unpaywall-contributor-role
- name: ContributorRolesListResponse
  property_count: 2
  slug: unpaywall-contributor-roles-list-response
- name: CountriesListResponse
  property_count: 2
  slug: unpaywall-countries-list-response
- name: Country
  property_count: 16
  slug: unpaywall-country
- name: CurationRequest
  property_count: 5
  slug: unpaywall-curation-request
- name: Curation
  property_count: 14
  slug: unpaywall-curation
- name: Domain
  property_count: 12
  slug: unpaywall-domain
- name: DomainsListResponse
  property_count: 2
  slug: unpaywall-domains-list-response
- name: Field
  property_count: 13
  slug: unpaywall-field
- name: FieldsListResponse
  property_count: 2
  slug: unpaywall-fields-list-response
- name: Funder
  property_count: 19
  slug: unpaywall-funder
- name: FundersListResponse
  property_count: 3
  slug: unpaywall-funders-list-response
- name: Index
  property_count: 8
  slug: unpaywall-index
- name: IndexesListResponse
  property_count: 2
  slug: unpaywall-indexes-list-response
- name: Institution
  property_count: 33
  slug: unpaywall-institution
- name: InstitutionType
  property_count: 8
  slug: unpaywall-institution-type
- name: InstitutionTypesListResponse
  property_count: 2
  slug: unpaywall-institution-types-list-response
- name: InstitutionsListResponse
  property_count: 3
  slug: unpaywall-institutions-list-response
- name: Keyword
  property_count: 12
  slug: unpaywall-keyword
- name: KeywordsListResponse
  property_count: 3
  slug: unpaywall-keywords-list-response
- name: Language
  property_count: 7
  slug: unpaywall-language
- name: LanguagesListResponse
  property_count: 2
  slug: unpaywall-languages-list-response
- name: License
  property_count: 9
  slug: unpaywall-license
- name: LicensesListResponse
  property_count: 2
  slug: unpaywall-licenses-list-response
- name: LinkType
  property_count: 8
  slug: unpaywall-link-type
- name: LinkTypesListResponse
  property_count: 2
  slug: unpaywall-link-types-list-response
- name: LinksListResponse
  property_count: 2
  slug: unpaywall-links-list-response
- name: LocationRecord
  property_count: 24
  slug: unpaywall-location-record
- name: LocationRecordsListResponse
  property_count: 2
  slug: unpaywall-location-records-list-response
- name: Publisher
  property_count: 19
  slug: unpaywall-publisher
- name: PublishersListResponse
  property_count: 3
  slug: unpaywall-publishers-list-response
- name: RateLimitResponse
  property_count: 2
  slug: unpaywall-rate-limit-response
- name: RawAffiliationStringsListResponse
  property_count: 2
  slug: unpaywall-raw-affiliation-strings-list-response
- name: ReferencesResponse
  property_count: 1
  slug: unpaywall-references-response
- name: SavedSearchCreate
  property_count: 4
  slug: unpaywall-saved-search-create
- name: SavedSearch
  property_count: 10
  slug: unpaywall-saved-search
- name: SavedSearchUpdate
  property_count: 4
  slug: unpaywall-saved-search-update
- name: SavedSearchesListResponse
  property_count: 2
  slug: unpaywall-saved-searches-list-response
- name: Sdg
  property_count: 11
  slug: unpaywall-sdg
- name: SdgsListResponse
  property_count: 2
  slug: unpaywall-sdgs-list-response
- name: SourceList
  property_count: 13
  slug: unpaywall-source-list
- name: Source
  property_count: 40
  slug: unpaywall-source
- name: SourceType
  property_count: 8
  slug: unpaywall-source-type
- name: SourceTypesListResponse
  property_count: 2
  slug: unpaywall-source-types-list-response
- name: SourcesListResponse
  property_count: 3
  slug: unpaywall-sources-list-response
- name: StudyDesign
  property_count: 8
  slug: unpaywall-study-design
- name: StudyDesignsListResponse
  property_count: 2
  slug: unpaywall-study-designs-list-response
- name: Subfield
  property_count: 14
  slug: unpaywall-subfield
- name: SubfieldsListResponse
  property_count: 2
  slug: unpaywall-subfields-list-response
- name: TextAboutnessResponse
  property_count: 4
  slug: unpaywall-text-aboutness-response
- name: TextKeywordsResponse
  property_count: 2
  slug: unpaywall-text-keywords-response
- name: TextTopicsResponse
  property_count: 3
  slug: unpaywall-text-topics-response
- name: Topic
  property_count: 15
  slug: unpaywall-topic
- name: TopicsListResponse
  property_count: 3
  slug: unpaywall-topics-list-response
- name: Work
  property_count: 61
  slug: unpaywall-work
- name: WorkType
  property_count: 9
  slug: unpaywall-work-type
- name: WorkTypesListResponse
  property_count: 2
  slug: unpaywall-work-types-list-response
- name: WorksListResponse
  property_count: 3
  slug: unpaywall-works-list-response
json_structures:
- name: Unpaywall Article Structure
  property_count: 0
  slug: unpaywall-article-structure
jsonld:
- class_count: 8
  name: Unpaywall Context
  property_count: 37
  slug: unpaywall-context
layout: provider
modified: '2026-05-19'
name: Unpaywall
nav: Providers
network: true
overview: 'Unpaywall publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including DOI Lookup API, Search API, Aboutness API, and 35 more. Tagged areas include Open Access, Scholarly Articles, Research, Academic, and Library.


  The Unpaywall catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Unpaywall''s developer surface includes authentication, getting-started guide, documentation, support, and 26 more developer resources.'
plans:
- name: Unpaywall Plans Pricing
  plan_count: 3
  slug: unpaywall-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Unpaywall Rate Limits
  slug: unpaywall-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Unpaywall — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: unpaywall-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Unpaywall API Rules
  rule_count: 6
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 3
  slug: unpaywall-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 18.4
      score: 21.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.0
  coverage:
    artifact_dirs: 33
    catalog_earned: 67.5
    catalog_earned_first_party: 0.0
    catalog_gap: 47.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 82.8
    developer_ergonomics: 25.0
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 39.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 94.7
      total: 38
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/unpaywall/unpaywall-2026-06-20T200345.png
security:
- kind: authentication
  name: Unpaywall Authentication
  slug: unpaywall-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Unpaywall Domain Security
  slug: unpaywall-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Unpaywall Vulnerability Disclosure
  slug: unpaywall-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: unpaywall-collect-and-populate
  slug: unpaywall-collect-and-populate
  url: https://artifacts.apis.io/unpaywall/skills/unpaywall-collect-and-populate.md
slug: unpaywall
tags:
- Open Access
- Scholarly Articles
- Research
- Academic
- Library
- DOI
- Science
website: https://unpaywall.org
---
