---
access_model:
  confidence: high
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
    openapi_examples: documented
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Elsevier Agentic Access
  operation_count: 106
  slug: elsevier-agentic-access
  summary_line: 106 operations · 1 acting
api_count: 8
apis:
- description: Embase APIs provide access to biomedical and pharmacological abstracts and indexing for life sciences research, drug development, and evidence-based medicine.
  name: Elsevier Embase API
  slug: elsevier-embase-api
- description: Elsevier's COUNTER Code of Practice Release 5 and 5.1 API, delivering standards-compliant usage statistics and reports over SUSHI. Base https://api.elsevier.com/sushi/ for COP5 and https://api.elsevie
  name: Elsevier COUNTER SUSHI API
  slug: elsevier-sushi-api
- baseURL: https://api.elsevier.com
  baseurl_source: declared
  description: The Abstract API from Elsevier — 5 operation(s) for abstract.
  name: Elsevier Abstract API
  phrasing_intents:
  - id: getAbstractByScopusId
    intent: Get an abstract by Scopus ID
    question: How do I fetch the abstract of a paper from its Scopus ID?
  - id: getAbstractByEid
    intent: Get an abstract by EID
    question: How do I retrieve an abstract using its EID?
  - id: getAbstractByDoi
    intent: Get an abstract by DOI
    question: How do I fetch an abstract from its DOI?
  - id: getAbstractByPii
    intent: Get an abstract by PII
    question: How do I fetch an abstract using its PII?
  - id: getAbstractByPubmedId
    intent: Get an abstract by PubMed ID
    question: How do I fetch an abstract using its PubMed ID?
  phrasing_ops: 5
  slug: elsevier-abstract-api
- baseURL: https://api.elsevier.com
  baseurl_source: declared
  description: The Search API from Elsevier — 3 operation(s) for search.
  name: Elsevier Search API
  phrasing_intents:
  - id: scopusSearch
    intent: Search Scopus abstracts
    question: Can I search the Scopus abstracts database with a boolean query?
  - id: authorSearch
    intent: Search Scopus author profiles
    question: Which Scopus author profiles match a researcher's name?
  - id: affiliationSearch
    intent: Search Scopus affiliation profiles
    question: Can I search Scopus for institutions by name?
  phrasing_ops: 3
  slug: elsevier-search-api
- baseURL: https://api.elsevier.com/content
  baseurl_source: declared
  description: Abstract Citation count API
  name: Elsevier Abstract Citation Count API
  phrasing_intents:
  - id: AbstractCitationCount
    intent: Get citation counts for an article
    question: How many times has a given article been cited in Scopus?
  phrasing_ops: 1
  slug: elsevier-abstract-citation-count-api
- baseURL: https://api.elsevier.com/content
  baseurl_source: declared
  description: Abstract Retrieval API
  name: Elsevier Abstract Retrieval API
  phrasing_intents:
  - id: AbstractRetrieval
    intent: Get an abstract by DOI
    question: Can I fetch the abstract of a journal article from its DOI?
  - id: AbstractRetrievalEID
    intent: Get an abstract by EID
    question: How do I retrieve an abstract using an EID instead of a DOI?
  - id: getAbstractPiiByPii
    intent: Get an abstract by PII
    question: Can I fetch a Scopus abstract using a PMID?
  - id: getAbstractPubmedIdByPubmedId
    intent: Get an abstract by PubMed ID
    question: Can I retrieve a Scopus abstract from a PubMed ID?
  - id: getAbstractPuiByPui
    intent: Get an abstract by PUI
    question: What abstract corresponds to a PUI?
  - id: getAbstractScopusIdByScopusId
    intent: Get an abstract by Scopus ID
    question: Can I fetch an abstract from a Scopus ID?
  phrasing_ops: 6
  slug: elsevier-abstract-retrieval-api
- baseURL: https://api.elsevier.com/content
  baseurl_source: declared
  description: Affiliation Retrieval API
  name: Elsevier Affiliation Retrieval API
  phrasing_intents:
  - id: AffiliationRetrieval
    intent: Get an affiliation by ID
    question: How do I look up an affiliation record by its ID?
  - id: getAffiliationEidByEid
    intent: Find the affiliation for an Elsevier ID
    question: Which affiliation is linked to a given Elsevier ID?
  phrasing_ops: 2
  slug: elsevier-affiliation-retrieval-api
- baseURL: https://api.elsevier.com/content
  baseurl_source: declared
  description: Affiliation Search API
  name: Elsevier Affiliation Search API
  phrasing_intents:
  - id: AffiliationSearch
    intent: Search Scopus affiliation profiles
    question: How do I find an institution's profile in Scopus?
  phrasing_ops: 1
  slug: elsevier-affiliation-search-api
- baseURL: https://api.elsevier.com/content
  baseurl_source: declared
  description: Article Entitlement Retrieval API
  name: Elsevier Article Entitlement Retrieval API
  phrasing_intents:
  - id: ArticleEntitlementRetrieval
    intent: Check entitlement for an article by DOI
    question: Can my institution read a specific article from its DOI?
  - id: getArticleEntitlementEidByEid
    intent: Check access to an article by EID
    question: Can my institution access a particular article by its EID?
  - id: getArticleEntitlementPiiByPii
    intent: Check access to an article by PII
    question: Can I see which articles a CrossRef DOI points to and whether we have access?
  - id: getArticleEntitlementPubmedIdByPubmedId
    intent: Check access to an article by PubMed ID
    question: Does our institution have access to the full text of articles by PubMed ID?
  - id: getArticleEntitlementScopusIdByScopusId
    intent: Check access to an article by Scopus ID
    question: Can I check whether our library can read an article through its Scopus record?
  phrasing_ops: 5
  slug: elsevier-article-entitlement-retrieval-api
- baseURL: https://api.elsevier.com/content
  baseurl_source: declared
  description: Article Metadata API
  name: Elsevier Article Metadata API
  phrasing_intents:
  - id: ArticleMetadata
    intent: Search ScienceDirect full-text articles
    question: How do I search full-text articles on ScienceDirect?
  phrasing_ops: 1
  slug: elsevier-article-metadata-api
- baseURL: https://api.elsevier.com/content
  baseurl_source: declared
  description: Article Retrieval API
  name: Elsevier Article Retrieval API
  phrasing_intents:
  - id: ArticleRetrieval
    intent: Get an article by DOI
    question: How do I fetch the full text of a journal article from its DOI?
  - id: getArticleEidByEid
    intent: Get an article by EID
    question: Can I look up an Elsevier journal article by its EID?
  - id: getArticlePiiByPii
    intent: Get an article by PII
    question: Can I retrieve an article by its PII?
  - id: getArticlePubmedIdByPubmedId
    intent: Get an article by PubMed ID
    question: Can I fetch a journal article record using its PubMed ID?
  phrasing_ops: 4
  slug: elsevier-article-retrieval-api
- baseURL: https://api.elsevier.com/content
  baseurl_source: declared
  description: Author Retrieval API
  name: Elsevier Author Retrieval API
  phrasing_intents:
  - id: AuthorRetrieval
    intent: Get an author profile by EID
    question: How do I look up a Scopus author profile by EID?
  - id: AuthorRetrievalid
    intent: Get an author's Scopus profile
    question: What is in a researcher's Scopus author profile?
  phrasing_ops: 2
  slug: elsevier-author-retrieval-api
- baseURL: https://api.elsevier.com/content
  baseurl_source: declared
  description: Author Search API
  name: Elsevier Author Search API
  phrasing_intents:
  - id: AuthorSearch
    intent: Search Scopus author profiles
    question: How do I find an author's Scopus profile by name?
  phrasing_ops: 1
  slug: elsevier-author-search-api
- baseURL: https://api.elsevier.com/content
  baseurl_source: declared
  description: Citations Overview API
  name: Elsevier Citations Overview API
  phrasing_intents:
  - id: CitationsOverview
    intent: Get citation counts for an article
    question: How many times has a given article been cited?
  phrasing_ops: 1
  slug: elsevier-citations-overview-api
- baseURL: https://api.elsevier.com/content
  baseurl_source: declared
  description: Engineering Village Retrieval API
  name: Elsevier Engineering Village Retrieval API
  phrasing_intents:
  - id: fetchRecordUsingGET
    intent: Retrieve an Engineering Village record
    question: How do I fetch one Engineering Village record by its docId?
  phrasing_ops: 1
  slug: elsevier-engineering-village-retrieval-api
- baseURL: https://api.elsevier.com/content
  baseurl_source: declared
  description: Engineering Village Search API
  name: Elsevier Engineering Village Search API
  phrasing_intents:
  - id: expertSearchUsingGET
    intent: Search Engineering Village databases
    question: How do I search Engineering Village databases with a Boolean phrase?
  phrasing_ops: 1
  slug: elsevier-engineering-village-search-api
- baseURL: https://api.elsevier.com/content
  baseurl_source: declared
  description: Nonserial Title API
  name: Elsevier Nonserial Title API
  phrasing_intents:
  - id: NonserialTitleSearch
    intent: Search ScienceDirect nonserial titles
    question: How do I find ScienceDirect books by title?
  - id: NonserialTitleMetadata
    intent: Get a nonserial title by ISBN
    question: How do I get the metadata for a ScienceDirect book from its ISBN?
  phrasing_ops: 2
  slug: elsevier-nonserial-title-api
- baseURL: https://api.elsevier.com/content
  baseurl_source: declared
  description: Object Retrieval API
  name: Elsevier Object Retrieval API
  slug: elsevier-object-retrieval-api
- baseURL: https://api.elsevier.com/content
  baseurl_source: declared
  description: ScienceDirect Search V2 API
  name: Elsevier Science Direct Search V2 API
  phrasing_intents:
  - id: ScienceDirectSearchV2
    intent: Search ScienceDirect articles
    question: How do I search ScienceDirect for a keyword?
  - id: putSearchSciencedirect
    intent: Search ScienceDirect articles with a PUT request
    question: Can I send a ScienceDirect search as a PUT request?
  phrasing_ops: 2
  slug: elsevier-sciencedirect-search-v2-api
- baseURL: https://api.elsevier.com/analytics/scival
  baseurl_source: contract
  description: The SciVal Author Lookup API API from Elsevier — 4 operation(s) for scival author lookup api.
  name: Elsevier SciVal Author Lookup API
  phrasing_intents:
  - id: getAuthorsByInstitutionId
    intent: List an institution's top authors
    question: Which researchers at a given institution have the most scholarly output?
  - id: authorMetrics
    intent: Get metrics for authors
    question: How do I compare the research output of several authors?
  - id: getAuthorByORCID
    intent: Look up an author by ORCID
    question: How do I find a researcher's profile from their ORCID?
  - id: getAuthor
    intent: Look up an author by id
    question: How do I fetch one author's profile by id?
  phrasing_ops: 4
  slug: elsevier-scival-author-lookup-api-api
- baseURL: https://api.elsevier.com/analytics/scival
  baseurl_source: contract
  description: The SciVal Country Group Lookup API V1 API from Elsevier — 3 operation(s) for scival country group lookup api v1.
  name: Elsevier SciVal Country Group Lookup API V1 API
  phrasing_intents:
  - id: countryGroupMetricsV1
    intent: Get country group research metrics
    question: What are the publication and citation metrics for a group of countries?
  - id: countryGroupSearchV1
    intent: Find country groups by name or country
    question: Which country groups exist in a given category?
  - id: getCountryGroup
    intent: Get a country group by id
    question: What are the details of one country group?
  phrasing_ops: 3
  slug: elsevier-scival-country-group-lookup-api-v1-api
- baseURL: https://api.elsevier.com/analytics/scival
  baseurl_source: contract
  description: The SciVal Country Lookup API V1 API from Elsevier — 4 operation(s) for scival country lookup api v1.
  name: Elsevier SciVal Country Lookup API V1 API
  phrasing_intents:
  - id: getCountryByCode
    intent: Look up a country by its code
    question: What is the name of the country with a given country code?
  - id: countryMetrics
    intent: Get research metrics for countries
    question: What is the research output of a country in a given year?
  - id: countrySearch
    intent: Search countries by name, region or code
    question: Which countries match a search term like 'Europe' or 'France'?
  - id: getCountry
    intent: Get a country by id
    question: What details are available for one country by its id?
  phrasing_ops: 4
  slug: elsevier-scival-country-lookup-api-v1-api
- baseURL: https://api.elsevier.com/analytics/scival
  baseurl_source: contract
  description: The SciVal Institution Group Lookup API V1 API from Elsevier — 3 operation(s) for scival institution group lookup api v1.
  name: Elsevier SciVal Institution Group Lookup API V1 API
  phrasing_intents:
  - id: institutionGroupMetrics
    intent: Get metrics for institution groups
    question: What is the research output of a group of institutions over a year?
  - id: institutionGroupSearch
    intent: Find institution groups by name or category
    question: Which institutions are in a particular category?
  - id: getInstitutionGroup
    intent: Get one institution group
    question: What details are stored for a single institution group?
  phrasing_ops: 3
  slug: elsevier-scival-institution-group-lookup-api-v1-api
- baseURL: https://api.elsevier.com/analytics/scival
  baseurl_source: contract
  description: The SciVal Institution Lookup API V1 API from Elsevier — 7 operation(s) for scival institution lookup api v1.
  name: Elsevier SciVal Institution Lookup API V1 API
  phrasing_intents:
  - id: getInstitutions
    intent: List all institutions in SciVal
    question: Which institutions are in the SciVal database?
  - id: institutionCount
    intent: Count institutions in SciVal
    question: How many institutions does SciVal cover?
  - id: getInstitutionsByCountryGroupId
    intent: List institutions in a country group
    question: Which institutions belong to a particular country group?
  - id: getInstitutionsByCountryId
    intent: List institutions in a country
    question: Which universities in a country have the most scholarly output in SciVal?
  - id: institutionMetrics
    intent: Get metrics for institutions
    question: What are the publication and citation metrics for a set of institutions?
  - id: institutionSearch
    intent: Search institutions by name, country or code
    question: How do I find institutions by name or country code?
  - id: getInstitution
    intent: Get one institution by id
    question: What are the details of a single institution?
  phrasing_ops: 7
  slug: elsevier-scival-institution-lookup-api-v1-api
- baseURL: https://api.elsevier.com/analytics/scival
  baseurl_source: contract
  description: The SciVal Publication Lookup API V1 API from Elsevier — 2 operation(s) for scival publication lookup api v1.
  name: Elsevier SciVal Publication Lookup API V1 API
  phrasing_intents:
  - id: publicationMetrics
    intent: Get Scopus publication metrics
    question: What citations and impact metrics does a Scopus publication have?
  - id: getDocument
    intent: Get a Scopus publication
    question: What are the details of a Scopus publication by ID?
  phrasing_ops: 2
  slug: elsevier-scival-publication-lookup-api-v1-api
- baseURL: https://api.elsevier.com/analytics/scival
  baseurl_source: contract
  description: The SciVal Scopus Source Lookup API API from Elsevier — 3 operation(s) for scival scopus source lookup api.
  name: Elsevier SciVal Scopus Source Lookup API
  phrasing_intents:
  - id: sourceMetrics
    intent: Get Scopus source metrics for journals
    question: What CiteScore and SJR does a journal have?
  - id: sourceSearch
    intent: Find journals by name or subject area
    question: Which journals publish in a given subject area?
  - id: getSource
    intent: Get one journal's metrics
    question: What metrics are available for a single journal?
  phrasing_ops: 3
  slug: elsevier-scival-scopus-source-lookup-api-api
- baseURL: https://api.elsevier.com/analytics/scival
  baseurl_source: contract
  description: The SciVal Subject Area Lookup API API from Elsevier — 3 operation(s) for scival subject area lookup api.
  name: Elsevier SciVal Subject Area Lookup API
  phrasing_intents:
  - id: getSubjectAreasByClassification
    intent: List subject areas by classification
    question: Which subject areas exist in a given classification type?
  - id: subjectAreaSearch
    intent: Search subject areas by name
    question: How do I find a subject area by name?
  - id: getSubjectArea
    intent: Get one subject area
    question: What are the details of a single subject area?
  phrasing_ops: 3
  slug: elsevier-scival-subject-area-lookup-api-api
- baseURL: https://api.elsevier.com/analytics/scival
  baseurl_source: contract
  description: The SciVal Topic Cluster Lookup API API from Elsevier — 7 operation(s) for scival topic cluster lookup api.
  name: Elsevier SciVal Topic Cluster Lookup API
  phrasing_intents:
  - id: getTopicClustersByCountryId
    intent: List a country's topic clusters
    question: Which research topic clusters does a country lead in?
  - id: getTopicClustersByInstitutionId
    intent: List an institution's topic clusters
    question: What research topic clusters does a university lead in?
  - id: topicClusterMetrics
    intent: Get metrics for topic clusters
    question: How many publications and citations do several topic clusters have?
  - id: countryTopicClusterMetrics
    intent: Get topic cluster metrics for a country
    question: Which publications and citations does a country have in one topic cluster?
  - id: institutionTopicClusterMetrics
    intent: Get topic cluster metrics for an institution
    question: How does an institution perform in a particular topic cluster?
  - id: getTopicClustersBySourceId
    intent: List topic clusters for a Scopus source
    question: Which topic clusters are most prominent in a Scopus source?
  - id: getTopicCluster
    intent: Get a topic cluster
    question: What are the details of one topic cluster?
  phrasing_ops: 7
  slug: elsevier-scival-topic-cluster-lookup-api-api
- baseURL: https://api.elsevier.com/analytics/scival
  baseurl_source: contract
  description: The SciVal Topic Lookup API API from Elsevier — 7 operation(s) for scival topic lookup api.
  name: Elsevier SciVal Topic Lookup API
  phrasing_intents:
  - id: getTopicsByCountryId
    intent: List a country's top research topics
    question: Which research topics are most prominent in a given country?
  - id: getTopicsByInstitutionId
    intent: List an institution's top research topics
    question: What research topics does a particular university lead in?
  - id: topicMetrics
    intent: Get metrics for research topics
    question: How many publications and citations does a set of research topics have?
  - id: countryTopicMetrics
    intent: Get topic metrics for a country
    question: How do a country's research output and performance rank for a topic?
  - id: institutionTopicMetrics
    intent: Get topic metrics for an institution
    question: What is an institution's performance for a research topic?
  - id: getTopicsBySourceId
    intent: List research topics for a Scopus source
    question: Which topics contribute most to a Scopus source's output?
  - id: getTopic
    intent: Get one research topic
    question: What does a single research topic cover?
  phrasing_ops: 7
  slug: elsevier-scival-topic-lookup-api-api
- baseURL: https://api.elsevier.com/analytics/scival
  baseurl_source: contract
  description: The SciVal World Lookup API API from Elsevier — 1 operation(s) for scival world lookup api.
  name: Elsevier SciVal World Lookup API
  phrasing_intents:
  - id: worldMetrics
    intent: Get world research metrics
    question: What are the world's publication and citation metrics for a subject area?
  phrasing_ops: 1
  slug: elsevier-scival-world-lookup-api-api
- baseURL: https://api.elsevier.com/content
  baseurl_source: declared
  description: Scopus Search API
  name: Elsevier Scopus Search API
  phrasing_intents:
  - id: ScopusSearch
    intent: Search Scopus for documents
    question: How do I search Scopus for documents matching a keyword?
  phrasing_ops: 1
  slug: elsevier-scopus-search-api
- baseURL: https://api.elsevier.com/content
  baseurl_source: declared
  description: Serial Title API
  name: Elsevier Serial Title API
  phrasing_intents:
  - id: SerialTitleSearch
    intent: Search serial titles by title or ISSN
    question: How do I find journals whose title contains a word?
  - id: SerialTitleMetadata
    intent: Get metadata for a serial by ISSN
    question: What is the full metadata record for a serial with a given ISSN?
  phrasing_ops: 2
  slug: elsevier-serial-title-api
artifact_total: 49
collections:
- collection_type: open
  name: Elsevier Scopus APIs Abstract API
  slug: open-elsevier-abstract-api
- collection_type: open
  name: Elsevier Scopus APIs Abstract Search API
  slug: open-elsevier-search-api
- collection_type: open
  name: Elsevier Scopus APIs
  slug: open-elsevier
common:
- group: other
  href: https://artifacts.apis.io/elsevier/capabilities/elsevier-capability-edges.yml
  title: Elsevier Business Capability Map
  type: CapabilityMap
  url: capabilities/elsevier-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/elsevier/finops/elsevier-finops.yml
  title: ''
  type: FinOps
  url: finops/elsevier-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://dev.elsevier.com/support.html
- group: other
  href: https://artifacts.apis.io/elsevier/overlays/elsevier-scopus-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/elsevier-scopus-overlay.yaml
- group: other
  href: https://artifacts.apis.io/elsevier/overlays/elsevier-sciencedirect-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/elsevier-sciencedirect-overlay.yaml
- group: other
  href: https://artifacts.apis.io/elsevier/overlays/elsevier-scival-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/elsevier-scival-overlay.yaml
- group: other
  href: https://artifacts.apis.io/elsevier/overlays/elsevier-engineering-village-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/elsevier-engineering-village-overlay.yaml
- group: other
  href: https://artifacts.apis.io/elsevier/overlays/elsevier-retrieval-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/elsevier-retrieval-overlay.yaml
- group: other
  href: https://artifacts.apis.io/elsevier/overlays/elsevier-metadata-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/elsevier-metadata-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.elsevier.com/
- group: agent
  href: https://artifacts.apis.io/elsevier/agentic-access/elsevier-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/elsevier-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/elsevier/security/elsevier-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elsevier-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/elsevier/authentication/elsevier-authentication.yml
  title: ''
  type: Authentication
  url: authentication/elsevier-authentication.yml
- group: auth
  href: https://artifacts.apis.io/elsevier/scopes/elsevier-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/elsevier-scopes.yml
- group: other
  title: ''
  type: OpenIDConnect
  url: https://id.elsevier.com/.well-known/openid-configuration
- group: agent
  href: https://artifacts.apis.io/elsevier/well-known/elsevier-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elsevier-well-known.yml
- group: design
  href: https://artifacts.apis.io/elsevier/conformance/elsevier-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elsevier-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.elsevier.com/security
- group: design
  href: https://artifacts.apis.io/elsevier/conventions/elsevier-conventions.yml
  title: ''
  type: Conventions
  url: conventions/elsevier-conventions.yml
- group: design
  href: https://artifacts.apis.io/elsevier/errors/elsevier-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/elsevier-problem-types.yml
- group: design
  href: https://artifacts.apis.io/elsevier/lifecycle/elsevier-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/elsevier-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/elsevier/changelog/elsevier-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/elsevier-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://dev.elsevier.com/release_notes.html
- group: design
  href: https://artifacts.apis.io/elsevier/data-model/elsevier-data-model.yml
  title: ''
  type: DataModel
  url: data-model/elsevier-data-model.yml
- group: design
  href: https://artifacts.apis.io/elsevier/components/elsevier-components.yml
  title: ''
  type: Components
  url: components/elsevier-components.yml
- group: commercial
  href: https://artifacts.apis.io/elsevier/plans/elsevier-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elsevier-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/elsevier/rate-limits/elsevier-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/elsevier-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/elsevier/packages/elsevier-packages.yml
  title: ''
  type: Packages
  url: packages/elsevier-packages.yml
- group: build
  href: https://artifacts.apis.io/elsevier/packages/elsevier-packages.yml
  title: ''
  type: SDKs
  url: packages/elsevier-packages.yml
- group: agent
  href: https://artifacts.apis.io/elsevier/llms/elsevier-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elsevier-llms.txt
- group: agent
  href: https://artifacts.apis.io/elsevier/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/elsevier/mcp/elsevier-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/elsevier-mcp.yml
- group: start
  href: https://artifacts.apis.io/elsevier/sandbox/elsevier-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/elsevier-sandbox.yml
- group: start
  title: ''
  type: Console
  url: https://dev.elsevier.com/interactive.html
- group: other
  href: https://artifacts.apis.io/elsevier/wadl/_index.yml
  title: ''
  type: WADL
  url: wadl/_index.yml
- group: build
  href: https://artifacts.apis.io/elsevier/collections/elsevier.postman_collection.json
  title: ''
  type: Postman
  url: collections/elsevier.postman_collection.json
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/elsevier
- group: start
  title: ''
  type: Portal
  url: https://dev.elsevier.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.elsevier.com/api_docs.html
- group: docs
  title: ''
  type: APIReference
  url: https://dev.elsevier.com/api_docs.html
- group: other
  title: ''
  type: UseCases
  url: https://dev.elsevier.com/use_cases.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dev.elsevier.com/api_service_agreement.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.elsevier.com/legal/privacy-policy
- group: build
  title: ''
  type: Examples
  url: https://dev.elsevier.com/examples.html
- group: learn
  title: ''
  type: Tutorials
  url: https://dev.elsevier.com/technical_documentation.html
- group: operate
  title: ''
  type: Support
  url: https://dev.elsevier.com/support.html
- group: start
  title: ''
  type: SignUp
  url: https://dev.elsevier.com/apikey/manage
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ElsevierDev
- group: company
  title: ''
  type: Blog
  url: https://www.elsevier.com/connect
- group: commercial
  href: https://artifacts.apis.io/elsevier/terms/elsevier-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/elsevier-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/elsevier/privacy/elsevier-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/elsevier-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/elsevier/compliance/elsevier-compliance.yml
  title: ''
  type: Attestations
  url: compliance/elsevier-compliance.yml
- group: other
  href: https://artifacts.apis.io/elsevier/eligibility/elsevier-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/elsevier-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/elsevier/ai-preferences/elsevier-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/elsevier-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/elsevier/data-license/elsevier-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/elsevier-data-license.yml
created: '2023-11-22'
description: Elsevier is a Dutch academic publishing company specializing in scientific, technical, and medical content. Its products include journals such as The Lancet and Cell, the ScienceDirect collection of electronic journals, the online citation database Scopus, the SciVal research performance platform, and the ClinicalKey search engine for clinicians. Its Research Products APIs expose Scopus, ScienceDirect, SciVal, Embase, Engineering Village and COUNTER usage reporting over a single host, api.elsevier.com, under an API key plus institutional entitlement model.
finops:
- has_sources: true
  method: derived
  name: Elsevier Finops
  primary_unit: ''
  service_category: ''
  slug: elsevier-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/elsevier.png
layout: provider
modified: '2026-09-06'
name: Elsevier
nav: Providers
network: true
overview: 'Elsevier publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Abstract API, Search API, Abstract Citation Count API, and 29 more. Tagged areas include Content, Journals, Medical, Research, and Scientific.


  The Elsevier catalog on APIs.io includes 1 Spectral governance ruleset.


  Elsevier''s developer surface includes pricing, authentication, changelog, release notes, sandbox, developer console, developer portal, and 48 more developer resources.'
plans:
- name: Elsevier Plans Pricing
  plan_count: 3
  slug: elsevier-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 36
  name: Elsevier Rate Limits
  slug: elsevier-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Elsevier API Rules
  rule_count: 51
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 10
  slug: elsevier-rules
scopes:
- name: Elsevier Scopes
  scope_count: 35
  slug: elsevier-scopes
  summary_line: 35 scopes
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 12.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.14
  coverage:
    artifact_dirs: 43
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 57.7
    developer_ergonomics: 61.0
    discoverability: 71.4
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 93.3
      total: 30
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/elsevier/elsevier-2026-06-20T180616.png
security:
- kind: authentication
  name: Elsevier Authentication
  slug: elsevier-authentication
  summary_line: apiKey/bearer-like-token/oauth2 · 6 schemes
- kind: domain-security
  name: Elsevier Domain Security
  slug: elsevier-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: trust-center
  name: Elsevier Trust Center
  slug: elsevier-trust-center
  summary_line: ISO/IEC 27001
skill_count: 5
skills:
- name: elsevier-author-profile
  slug: elsevier-author-profile
  url: https://artifacts.apis.io/elsevier/skills/elsevier-author-profile.md
- name: elsevier-citation-metrics
  slug: elsevier-citation-metrics
  url: https://artifacts.apis.io/elsevier/skills/elsevier-citation-metrics.md
- name: elsevier-fulltext-entitlement
  slug: elsevier-fulltext-entitlement
  url: https://artifacts.apis.io/elsevier/skills/elsevier-fulltext-entitlement.md
- name: elsevier-literature-search
  slug: elsevier-literature-search
  url: https://artifacts.apis.io/elsevier/skills/elsevier-literature-search.md
- name: elsevier-scival-benchmarking
  slug: elsevier-scival-benchmarking
  url: https://artifacts.apis.io/elsevier/skills/elsevier-scival-benchmarking.md
slug: elsevier
tags:
- Content
- Journals
- Medical
- Research
- Scientific
- Technical
- Elsevier
- Publishing
- Scholarly Publishing
website: https://www.elsevier.com/
---
