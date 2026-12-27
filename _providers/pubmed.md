---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: PubMed Agentic Access
  operation_count: 9
  slug: pubmed-agentic-access
  summary_line: 9 operations · 1 acting
api_count: 1
apis:
- description: The PMC Open Access API provides citation data, license information, and download links for Open Access articles in PubMed Central. Supports filtering by date and license type, returning FTP and HTTPS
  name: PubMed Central OA API
  slug: pubmed-central-oa-api
- description: The PMC OAI-PMH (Open Archives Initiative Protocol for Metadata Harvesting) API enables systematic harvesting of metadata for all PMC archive items and full text for licensed content. Follows the OAI-
  name: PMC OAI-PMH API
  slug: pmc-oai-pmh-api
- description: The BioC API provides full text retrieval of PubMed Central Open Access articles in BioC XML or JSON format, optimized for natural language processing (NLP) and text mining applications. Supports arti
  name: PMC BioC API
  slug: pmc-bioc-api
- description: The PMC ID Converter API translates between different article identifier formats including PubMed IDs (PMIDs), PubMed Central IDs (PMCIDs), Digital Object Identifiers (DOIs), and manuscript IDs. Essen
  name: PMC ID Converter API
  slug: pmc-id-converter-api
- baseURL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/
  baseurl_source: declared
  description: Operations for managing sets of records on the Entrez History server
  name: PubMed History API
  phrasing_intents:
  - id: EPost
    intent: Save UIDs to the Entrez History server
    question: How do I save a batch of PubMed IDs so I can fetch them later?
  phrasing_ops: 1
  slug: pubmed-history-api
- baseURL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/
  baseurl_source: declared
  description: Operations for retrieving database metadata and information
  name: PubMed Info API
  phrasing_intents:
  - id: EInfo
    intent: Get information about an Entrez database
    question: What fields and links does a particular Entrez database support?
  phrasing_ops: 1
  slug: pubmed-info-api
- baseURL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/
  baseurl_source: declared
  description: Operations for finding linked records between databases
  name: PubMed Links API
  phrasing_intents:
  - id: ELink
    intent: Find records linked to PubMed IDs
    question: How do I find articles that cite a given PubMed ID?
  phrasing_ops: 1
  slug: pubmed-links-api
- baseURL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/
  baseurl_source: declared
  description: Operations for retrieving records from Entrez databases
  name: PubMed Retrieval API
  phrasing_intents:
  - id: EFetch
    intent: Retrieve full records from Entrez
    question: How do I fetch full PubMed records for a list of UIDs?
  phrasing_ops: 1
  slug: pubmed-retrieval-api
- baseURL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/
  baseurl_source: declared
  description: Operations for searching Entrez databases
  name: PubMed Search API
  phrasing_intents:
  - id: ESearch
    intent: Search a PubMed database and get UIDs
    question: How do I search PubMed for articles matching a keyword?
  - id: ESpell
    intent: Get spelling suggestions for a search term
    question: Can Entrez suggest the correct spelling for a misspelled PubMed search term?
  - id: EGQuery
    intent: Search all Entrez databases at once
    question: How many results would a search return across every Entrez database?
  - id: ECitMatch
    intent: Match citation strings to PubMed IDs
    question: How do I find the PubMed ID for a citation when I have the journal, year and pages?
  phrasing_ops: 4
  slug: pubmed-search-api
- baseURL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/
  baseurl_source: declared
  description: Operations for retrieving document summaries
  name: PubMed Summary API
  phrasing_intents:
  - id: ESummary
    intent: Get summaries for PubMed records
    question: Can I fetch short summaries for a list of PubMed records by their IDs?
  phrasing_ops: 1
  slug: pubmed-summary-api
artifact_total: 38
collections:
- collection_type: open
  name: NCBI Entrez E-utilities History API
  slug: open-pubmed-history-api
- collection_type: open
  name: NCBI Entrez E-utilities History Info API
  slug: open-pubmed-info-api
- collection_type: open
  name: NCBI Entrez E-utilities History Links API
  slug: open-pubmed-links-api
- collection_type: open
  name: NCBI Entrez E-utilities History Retrieval API
  slug: open-pubmed-retrieval-api
- collection_type: open
  name: NCBI Entrez E-utilities History Search API
  slug: open-pubmed-search-api
- collection_type: open
  name: NCBI Entrez E-utilities History Summary API
  slug: open-pubmed-summary-api
common:
- group: other
  href: https://artifacts.apis.io/pubmed/capabilities/pubmed-capability-edges.yml
  title: PubMed Business Capability Map
  type: CapabilityMap
  url: capabilities/pubmed-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/pubmed/plans/entrez-eutils.yml
  title: ''
  type: Plans
  url: plans/entrez-eutils.yml
- group: operate
  href: https://artifacts.apis.io/pubmed/rate-limits/entrez-eutils.yml
  title: ''
  type: RateLimits
  url: rate-limits/entrez-eutils.yml
- group: commercial
  href: https://artifacts.apis.io/pubmed/finops/entrez-eutils.yml
  title: ''
  type: FinOps
  url: finops/entrez-eutils.yml
- group: agent
  href: https://artifacts.apis.io/pubmed/agentic-access/pubmed-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pubmed-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pubmed/security/pubmed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pubmed-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pubmed/authentication/pubmed-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pubmed-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://ncbiinsights.ncbi.nlm.nih.gov/feed/
created: '2026-06-13'
description: NCBI PubMed is the primary biomedical literature database providing free access to over 35 million citations and abstracts from life science journals and online books. The Entrez Programming Utilities (E-utilities) REST API enables programmatic searching, retrieval, and linking of citations, article metadata, abstracts, full-text links, and MeSH terms across PubMed and 38 other NCBI databases.
examples:
- key_count: 4
  name: Efetch Abstracts
  slug: efetch-abstracts
- key_count: 4
  name: Elink Related Articles
  slug: elink-related-articles
- key_count: 3
  name: Esearch Pubmed
  slug: esearch-pubmed
- key_count: 3
  name: Esummary Pubmed
  slug: esummary-pubmed
finops:
- has_sources: false
  method: generated
  name: Entrez Eutils
  primary_unit: ''
  service_category: ''
  slug: entrez-eutils
  template: true
image: https://www.ncbi.nlm.nih.gov/coreutils/img/ncbilogo.png
json_schemas:
- name: ESearch Response
  property_count: 2
  slug: esearch-response
- name: PubMed Article
  property_count: 23
  slug: pubmed-article
- name: EFetchResult
  property_count: 0
  slug: pubmed-efetch-result
- name: EInfoResult
  property_count: 1
  slug: pubmed-einfo-result
- name: EPostResult
  property_count: 1
  slug: pubmed-epost-result
- name: ESearchResult
  property_count: 1
  slug: pubmed-esearch-result
- name: ESpellResult
  property_count: 1
  slug: pubmed-espell-result
- name: ESummaryResult
  property_count: 1
  slug: pubmed-esummary-result
jsonld:
- class_count: 0
  name: Pubmed Article Example Context
  property_count: 0
  slug: pubmed-article-example
- class_count: 4
  name: Pubmed Context
  property_count: 30
  slug: pubmed-context
layout: provider
modified: '2026-06-13'
name: PubMed
nav: Providers
network: true
overview: 'PubMed publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including History API, Info API, Links API, and 7 more. Tagged areas include Biomedical, Life Sciences, Research, Literature, and Citations.


  The PubMed catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  PubMed''s developer surface includes authentication, engineering blog, and 6 more developer resources.'
plans:
- name: Entrez Eutils
  plan_count: 2
  slug: entrez-eutils
random_paper: 37
rate_limits:
- limit_count: 4
  name: Entrez Eutils
  slug: entrez-eutils
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: PubMed — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: pubmed-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: PubMed API Rules
  rule_count: 70
  severity_counts:
    error: 66
    hint: 0
    info: 2
    warn: 2
  slug: pubmed-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 12.1
      score: 12.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.57
  coverage:
    artifact_dirs: 27
    catalog_earned: 54.5
    catalog_earned_first_party: 0.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.0
  facets:
    access_clarity: 4.3
    contract_governance: 18.2
    contract_quality: 59.8
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 27.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pubmed/pubmed-2026-06-20T192246.png
security:
- kind: authentication
  name: PubMed Authentication
  slug: pubmed-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: PubMed Domain Security
  slug: pubmed-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pubmed
tags:
- Biomedical
- Life Sciences
- Research
- Literature
- Citations
- Abstracts
- Mesh
- Genomics
- PubMed
- NCBI
---
