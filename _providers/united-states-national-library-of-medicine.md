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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: United States National Library of Medicine Agentic Access
  operation_count: 17
  slug: united-states-national-library-of-medicine-agentic-access
  summary_line: 17 operations · 1 acting
api_count: 4
apis:
- baseURL: https://clinicaltrials.gov/api/v2
  baseurl_source: contract
  conformant_ops: 1
  description: API metadata and field definitions
  name: United States National Library of Medicine Metadata API
  slug: united-states-national-library-of-medicine-metadata-api
- baseURL: https://clinicaltrials.gov/api/v2
  baseurl_source: contract
  conformant_ops: 0
  description: Clinical trial study search and retrieval
  name: United States National Library of Medicine Studies API
  slug: united-states-national-library-of-medicine-studies-api
- baseURL: https://blast.ncbi.nlm.nih.gov/blast
  baseurl_source: contract
  description: BLAST sequence search submission and retrieval
  name: United States National Library of Medicine BLAST API
  slug: united-states-national-library-of-medicine-blast-api
- baseURL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils
  baseurl_source: declared
  description: Retrieve records from Entrez databases
  name: United States National Library of Medicine Fetch API
  slug: united-states-national-library-of-medicine-fetch-api
- baseURL: https://api.ncbi.nlm.nih.gov/datasets/v2
  baseurl_source: contract
  description: Gene records and sequence data
  name: United States National Library of Medicine Gene API
  slug: united-states-national-library-of-medicine-gene-api
- baseURL: https://api.ncbi.nlm.nih.gov/datasets/v2
  baseurl_source: contract
  description: Genome assembly data and metadata
  name: United States National Library of Medicine Genome API
  slug: united-states-national-library-of-medicine-genome-api
- baseURL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils
  baseurl_source: declared
  description: Database information and statistics
  name: United States National Library of Medicine Info API
  slug: united-states-national-library-of-medicine-info-api
- baseURL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils
  baseurl_source: declared
  description: Find linked records across databases
  name: United States National Library of Medicine Link API
  slug: united-states-national-library-of-medicine-link-api
- baseURL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils
  baseurl_source: declared
  description: Search Entrez databases
  name: United States National Library of Medicine Search API
  slug: united-states-national-library-of-medicine-search-api
- baseURL: https://api.ncbi.nlm.nih.gov/datasets/v2
  baseurl_source: contract
  description: NCBI taxonomy information
  name: United States National Library of Medicine Taxonomy API
  slug: united-states-national-library-of-medicine-taxonomy-api
artifact_total: 39
collections:
- collection_type: open
  name: NCBI BLAST URL API
  slug: open-ncbi-blast
- collection_type: open
  name: NCBI Datasets REST API
  slug: open-ncbi-datasets
- collection_type: open
  name: NCBI E-Utilities API
  slug: open-ncbi-e-utilities
- collection_type: open
  name: ClinicalTrials.gov API
  slug: open-nlm-clinicaltrials
- collection_type: open
  name: NCBI URL BLAST API
  slug: open-united-states-national-library-of-medicine-blast-api
- collection_type: open
  name: NCBI URL BLAST Fetch API
  slug: open-united-states-national-library-of-medicine-fetch-api
- collection_type: open
  name: NCBI URL BLAST Gene API
  slug: open-united-states-national-library-of-medicine-gene-api
- collection_type: open
  name: NCBI URL BLAST Genome API
  slug: open-united-states-national-library-of-medicine-genome-api
- collection_type: open
  name: NCBI URL BLAST Info API
  slug: open-united-states-national-library-of-medicine-info-api
- collection_type: open
  name: NCBI URL BLAST Link API
  slug: open-united-states-national-library-of-medicine-link-api
- collection_type: open
  name: NCBI URL BLAST Metadata API
  slug: open-united-states-national-library-of-medicine-metadata-api
- collection_type: open
  name: NCBI URL BLAST Search API
  slug: open-united-states-national-library-of-medicine-search-api
- collection_type: open
  name: NCBI URL BLAST Studies API
  slug: open-united-states-national-library-of-medicine-studies-api
- collection_type: open
  name: NCBI URL BLAST Taxonomy API
  slug: open-united-states-national-library-of-medicine-taxonomy-api
common:
- group: commercial
  href: https://artifacts.apis.io/united-states-national-library-of-medicine/plans/united-states-national-library-of-medicine-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/united-states-national-library-of-medicine-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/united-states-national-library-of-medicine/rate-limits/united-states-national-library-of-medicine-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/united-states-national-library-of-medicine-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/united-states-national-library-of-medicine/finops/united-states-national-library-of-medicine-finops.yml
  title: ''
  type: FinOps
  url: finops/united-states-national-library-of-medicine-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.nlm.nih.gov/
- group: other
  href: https://artifacts.apis.io/united-states-national-library-of-medicine/capabilities/united-states-national-library-of-medicine-capability-edges.yml
  title: United States National Library of Medicine Business Capability Map
  type: CapabilityMap
  url: capabilities/united-states-national-library-of-medicine-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ncbi/datasets/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/ncbi/datasets/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/ncbi/datasets/blob/master/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/united-states-national-library-of-medicine/agentic-access/united-states-national-library-of-medicine-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/united-states-national-library-of-medicine-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/united-states-national-library-of-medicine/security/united-states-national-library-of-medicine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/united-states-national-library-of-medicine-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/united-states-national-library-of-medicine/authentication/united-states-national-library-of-medicine-authentication.yml
  title: ''
  type: Authentication
  url: authentication/united-states-national-library-of-medicine-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/national-library-of-medicine-nlm
- group: start
  title: ''
  type: Portal
  url: https://www.ncbi.nlm.nih.gov/home/develop/api/
created: 2024/01/01
description: The United States National Library of Medicine (NLM) is the world's largest biomedical library. It serves as a vital resource for researchers, healthcare professionals, and the general public by providing access to a vast collection of biomedical literature and resources. The NLM offers a wide range of services and resources including online databases, digital archives, and research tools that support medical research, education, and patient care. Key APIs include the NCBI E-Utilities (PubMed, Entrez), NCBI Datasets (genomes, genes), BLAST sequence alignment, and the ClinicalTrials.gov API.
examples:
- key_count: 3
  name: Ncbi Datasets Get Genome Example
  slug: ncbi-datasets-get-genome-example
- key_count: 3
  name: Ncbi Esearch Pubmed Example
  slug: ncbi-esearch-pubmed-example
- key_count: 3
  name: Nlm Clinicaltrials Search Example
  slug: nlm-clinicaltrials-search-example
finops:
- has_sources: false
  method: generated
  name: United States National Library of Medicine Finops
  primary_unit: request
  service_category: API
  slug: united-states-national-library-of-medicine-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/united-states-national-library-of-medicine.png
json_schemas:
- name: NCBI PubMed Article
  property_count: 12
  slug: ncbi-pubmed-article
- name: ClinicalTrials.gov Study
  property_count: 17
  slug: nlm-clinical-trial
json_structures:
- name: Ncbi Pubmed Article Structure
  property_count: 0
  slug: ncbi-pubmed-article-structure
jsonld:
- class_count: 4
  name: United States National Library Of Medicine Context
  property_count: 19
  slug: united-states-national-library-of-medicine-context
layout: provider
modified: '2026-05-19'
name: United States National Library of Medicine
nav: Providers
network: true
overview: 'United States National Library of Medicine publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Metadata API, Studies API, BLAST API, and 7 more. Tagged areas include Federal Government, Biomedical Research, Healthcare, Genomics, and Literature.


  The United States National Library of Medicine catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  United States National Library of Medicine''s developer surface includes authentication, developer portal, and 11 more developer resources.'
plans:
- name: United States National Library of Medicine Plans Pricing
  plan_count: 3
  slug: united-states-national-library-of-medicine-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: United States National Library of Medicine Rate Limits
  slug: united-states-national-library-of-medicine-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 7
  extends: []
  name: United States National Library of Medicine — ncbi e utilities rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 4
  slug: ncbi-e-utilities-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: United States National Library of Medicine — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: united-states-national-library-of-medicine-jsonschema-spectral-rules
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 12.1
      score: 11.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.27
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.3
    catalog_earned_first_party: 0.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 55.9
    developer_ergonomics: 30.2
    discoverability: 71.4
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/united-states-national-library-of-medicine/united-states-national-library-of-medicine-2026-06-20T200054.png
security:
- kind: authentication
  name: United States National Library of Medicine Authentication
  slug: united-states-national-library-of-medicine-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: United States National Library of Medicine Domain Security
  slug: united-states-national-library-of-medicine-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: united-states-national-library-of-medicine
tags:
- Federal Government
- Biomedical Research
- Healthcare
- Genomics
- Literature
website: https://www.nlm.nih.gov/
---
