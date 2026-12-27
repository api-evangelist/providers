---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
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
    error_semantics: derived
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
  score: 24.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: National Center for Biotechnology Information (NCBI) Agentic Access
  operation_count: 115
  slug: ncbi-agentic-access
  summary_line: 115 operations · 6 acting
api_count: 2
apis:
- description: The Entrez Programming Utilities (E-utilities) are the public API to the NCBI Entrez system, providing access to over 38 Entrez databases including PubMed, GenBank (Nuccore), Gene, Taxonomy, and Prote
  name: NCBI Entrez E-utilities API
  slug: ncbi-entrez-e-utilities-api
- description: The PubChem Power User Gateway (PUG) REST API provides programmatic access to PubChem's chemical compound, substance, and bioassay data. Developers can retrieve compound properties, structures, synony
  name: PubChem PUG REST API
  slug: pubchem-pug-rest-api
- description: The PubMed Central Open Access API retrieves citation data, licensing details, and FTP download locations for Open Access articles in the PMC archive. Queries accept a PMC identifier and return struct
  name: PMC Open Access API (OA Service)
  slug: pmc-open-access-api-oa-service
- description: The PMC ID Converter API translates between PubMed Central identifiers (PMCID), PubMed identifiers (PMID), Manuscript IDs, and Digital Object Identifiers (DOI). Batch conversion is supported, making i
  name: PMC ID Converter API
  slug: pmc-id-converter-api
- description: The PMC OAI-PMH (Open Archives Initiative Protocol for Metadata Harvesting) service allows bulk harvesting of metadata for all items in the PMC archive and full-text content for articles with Creative
  name: PMC OAI-PMH Service
  slug: pmc-oai-pmh-service
- baseURL: https://api.ncbi.nlm.nih.gov/datasets/v2
  baseurl_source: contract
  description: '#### Options to download BioSample data. This BioSample service allows you to get BioSample data as a data report.'
  name: National Center for Biotechnology Information (NCBI) BioSample API
  slug: ncbi-biosample-api
- baseURL: https://api.ncbi.nlm.nih.gov/datasets/v2
  baseurl_source: contract
  description: '#### Options to download gene data, including the associated sequence and metadata. These gene services allow you to get gene metadata as a data report or download gene, transcript and protein sequenc'
  name: National Center for Biotechnology Information (NCBI) Gene API
  slug: ncbi-gene-api
- baseURL: https://api.ncbi.nlm.nih.gov/datasets/v2
  baseurl_source: contract
  description: '#### Options to download assembled genome data, including the associated sequence, annotation and metadata. These genome services allow you to get genome metadata as a data report or download genome, '
  name: National Center for Biotechnology Information (NCBI) Genome API
  slug: ncbi-genome-api
- baseURL: https://api.ncbi.nlm.nih.gov/datasets/v2
  baseurl_source: contract
  description: '#### Options to download RefSeq organelle genome data, including the associated sequence and metadata. These organelle services allow you to get RefSeq organelle genome metadata as a data report or do'
  name: National Center for Biotechnology Information (NCBI) Organelle API
  slug: ncbi-organelle-api
- baseURL: https://api.ncbi.nlm.nih.gov/datasets/v2
  baseurl_source: contract
  description: '#### Options to download prokaryote gene data, including the associated sequence and metadata. These gene services allow you to download gene and protein sequence, and metadata as a prokaryote gene da'
  name: National Center for Biotechnology Information (NCBI) Prokaryote API
  slug: ncbi-prokaryote-api
- baseURL: https://api.ncbi.nlm.nih.gov/datasets/v2
  baseurl_source: contract
  description: '#### Options to download taxonomy data. These taxonomy services allow you to get taxonomy data as a data report or download taxonomy data as a taxonomy data package, for taxonomic nodes in NCBI Taxono'
  name: National Center for Biotechnology Information (NCBI) Taxonomy API
  slug: ncbi-taxonomy-api
- baseURL: https://api.ncbi.nlm.nih.gov/datasets/v2
  baseurl_source: contract
  conformant_ops: 1
  description: '#### Retrieve the current version of all NCBI Datasets services. NCBI Datasets services follow the [Semantic Versioning 2.0.0 Schema](https://semver.org/spec/v2.0.0.html).'
  name: National Center for Biotechnology Information (NCBI) Version API
  slug: ncbi-version-api
- baseURL: https://api.ncbi.nlm.nih.gov/datasets/v2
  baseurl_source: contract
  description: '#### Options to download virus genome data, including the associated sequence and metadata. These virus services allow you to get virus genome metadata as a data report or download genome and protein '
  name: National Center for Biotechnology Information (NCBI) Virus API
  slug: ncbi-virus-api
- baseURL: https://blast.ncbi.nlm.nih.gov/blast
  baseurl_source: contract
  description: BLAST sequence search submission and retrieval
  name: National Center for Biotechnology Information (NCBI) BLAST API
  slug: ncbi-blast-api
- baseURL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/
  baseurl_source: declared
  description: Retrieve records from Entrez databases
  name: National Center for Biotechnology Information (NCBI) Fetch API
  slug: ncbi-fetch-api
- baseURL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/
  baseurl_source: declared
  description: Database information and statistics
  name: National Center for Biotechnology Information (NCBI) Info API
  slug: ncbi-info-api
- baseURL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/
  baseurl_source: declared
  description: Find linked records across databases
  name: National Center for Biotechnology Information (NCBI) Link API
  slug: ncbi-link-api
- baseURL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/
  baseurl_source: declared
  description: Search Entrez databases
  name: National Center for Biotechnology Information (NCBI) Search API
  slug: ncbi-search-api
artifact_total: 96
collections:
- collection_type: open
  name: NCBI Datasets BioSample API
  slug: open-ncbi-biosample-api
- collection_type: open
  name: NCBI Datasets BioSample Gene API
  slug: open-ncbi-gene-api
- collection_type: open
  name: NCBI Datasets BioSample Genome API
  slug: open-ncbi-genome-api
- collection_type: open
  name: NCBI Datasets BioSample Organelle API
  slug: open-ncbi-organelle-api
- collection_type: open
  name: NCBI Datasets BioSample Prokaryote API
  slug: open-ncbi-prokaryote-api
- collection_type: open
  name: NCBI Datasets BioSample Taxonomy API
  slug: open-ncbi-taxonomy-api
- collection_type: open
  name: NCBI Datasets BioSample Version API
  slug: open-ncbi-version-api
- collection_type: open
  name: NCBI Datasets BioSample Virus API
  slug: open-ncbi-virus-api
common:
- group: design
  href: https://artifacts.apis.io/ncbi/rules/ncbi-rules.yml
  title: ''
  type: Spectral
  url: rules/ncbi-rules.yml
- group: design
  href: https://artifacts.apis.io/ncbi/rules/ncbi-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ncbi-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ncbi/json-ld/ncbi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ncbi-context.jsonld
- group: design
  href: https://artifacts.apis.io/ncbi/vocabulary/ncbi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ncbi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ncbi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ncbi/data-model/ncbi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ncbi-data-model.yml
- group: design
  href: https://artifacts.apis.io/ncbi/errors/ncbi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ncbi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ncbi/conformance/ncbi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ncbi-conformance.yml
- group: other
  href: https://artifacts.apis.io/ncbi/overlays/ncbi-version-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ncbi-version-api-certification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ncbi/hosts/ncbi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ncbi-hosts.yml
- group: build
  href: https://artifacts.apis.io/ncbi/integrations/ncbi-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ncbi-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/ncbi/packages/ncbi-packages.yml
  title: ''
  type: SDKs
  url: packages/ncbi-packages.yml
- group: build
  href: https://artifacts.apis.io/ncbi/packages/ncbi-packages.yml
  title: ''
  type: Packages
  url: packages/ncbi-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nih.gov/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ncbi
- group: commercial
  href: https://artifacts.apis.io/ncbi/plans/blast.yml
  title: ''
  type: Plans
  url: plans/blast.yml
- group: company
  title: ''
  type: Website
  url: https://www.ncbi.nlm.nih.gov/
- group: docs
  title: ''
  type: APIReference
  url: https://www.ncbi.nlm.nih.gov/home/develop/api/
- group: agent
  href: https://artifacts.apis.io/ncbi/agentic-access/ncbi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ncbi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ncbi/security/ncbi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ncbi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ncbi/authentication/ncbi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ncbi-authentication.yml
- group: auth
  title: ''
  type: Authentication
  url: https://www.ncbi.nlm.nih.gov/account/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.ncbi.nlm.nih.gov/home/develop/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ncbi.nlm.nih.gov/home/about/policies/
- group: operate
  title: ''
  type: Support
  url: https://support.nlm.nih.gov/support/create-case/
- group: operate
  title: ''
  type: status
  url: https://ncbiinsights.ncbi.nlm.nih.gov/
- group: company
  title: ''
  type: Blog
  url: https://ncbiinsights.ncbi.nlm.nih.gov/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/NCBI
- group: commercial
  href: https://artifacts.apis.io/ncbi/terms/ncbi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ncbi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ncbi/eligibility/ncbi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ncbi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ncbi/ai-preferences/ncbi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ncbi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ncbi/data-license/ncbi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ncbi-data-license.yml
created: '2026-06-13'
description: The National Center for Biotechnology Information (NCBI) provides a suite of free, publicly accessible REST APIs for querying and retrieving biological and biomedical data. Offerings include the Entrez Programming Utilities (E-utilities) for searching and fetching records across 38 databases including PubMed, GenBank, Gene, and Taxonomy; the BLAST URL API for homology sequence searching; the NCBI Datasets API for downloading genomic, gene, and taxonomy data; and PubChem APIs for chemical compound data. PMC developer tools provide Open Access article retrieval, metadata harvesting, identifier conversion, and citation export.
examples:
- key_count: 7
  name: Gene Accession Report
  slug: gene-accession-report
- key_count: 7
  name: Gene Ortholog Report
  slug: gene-ortholog-report
- key_count: 7
  name: Genome Accession Download Summary
  slug: genome-accession-download-summary
- key_count: 7
  name: Taxonomy Name Report
  slug: taxonomy-name-report
- key_count: 7
  name: Virus Genome Download
  slug: virus-genome-download
finops:
- has_sources: false
  method: generated
  name: Overview
  primary_unit: ''
  service_category: ''
  slug: overview
  template: true
image: https://www.ncbi.nlm.nih.gov/favicon.ico
json_schemas:
- name: ESearchResult
  property_count: 1
  slug: ncbi-esearch-result
- name: ESummaryResult
  property_count: 1
  slug: ncbi-esummary-result
- name: v2AssemblyDatasetReportsRequest
  property_count: 16
  slug: ncbi-v2-assembly-dataset-reports-request
- name: v2AssemblyDatasetRequest
  property_count: 5
  slug: ncbi-v2-assembly-dataset-request
- name: v2AssemblySequenceReportsRequest
  property_count: 9
  slug: ncbi-v2-assembly-sequence-reports-request
- name: v2DownloadSummary
  property_count: 8
  slug: ncbi-v2-download-summary
- name: v2GeneChromosomeSummaryReply
  property_count: 1
  slug: ncbi-v2-gene-chromosome-summary-reply
- name: v2GeneDatasetReportsRequest
  property_count: 16
  slug: ncbi-v2-gene-dataset-reports-request
- name: v2GeneDatasetRequest
  property_count: 9
  slug: ncbi-v2-gene-dataset-request
- name: v2GenomeAnnotationRequest
  property_count: 13
  slug: ncbi-v2-genome-annotation-request
- name: v2OrganelleDownloadRequest
  property_count: 3
  slug: ncbi-v2-organelle-download-request
- name: v2OrganelleMetadataRequest
  property_count: 12
  slug: ncbi-v2-organelle-metadata-request
- name: v2OrganismQueryRequest
  property_count: 5
  slug: ncbi-v2-organism-query-request
- name: v2OrthologRequest
  property_count: 5
  slug: ncbi-v2-ortholog-request
- name: v2ProkaryoteGeneRequest
  property_count: 4
  slug: ncbi-v2-prokaryote-gene-request
- name: v2Sars2ProteinDatasetRequest
  property_count: 14
  slug: ncbi-v2-sars2-protein-dataset-request
- name: v2TaxonomyFilteredSubtreeRequest
  property_count: 6
  slug: ncbi-v2-taxonomy-filtered-subtree-request
- name: v2TaxonomyMetadataRequest
  property_count: 8
  slug: ncbi-v2-taxonomy-metadata-request
- name: v2TaxonomyRelatedIdRequest
  property_count: 6
  slug: ncbi-v2-taxonomy-related-id-request
- name: v2VersionReply
  property_count: 4
  slug: ncbi-v2-version-reply
- name: v2VirusAnnotationReportRequest
  property_count: 5
  slug: ncbi-v2-virus-annotation-report-request
- name: v2VirusDataReportRequest
  property_count: 6
  slug: ncbi-v2-virus-data-report-request
- name: v2VirusDatasetRequest
  property_count: 17
  slug: ncbi-v2-virus-dataset-request
- name: v2reportsAssemblyDataReportPage
  property_count: 5
  slug: ncbi-v2reports-assembly-data-report-page
- name: v2reportsBioSampleDataReportPage
  property_count: 4
  slug: ncbi-v2reports-bio-sample-data-report-page
- name: v2reportsGeneDataReportPage
  property_count: 4
  slug: ncbi-v2reports-gene-data-report-page
- name: v2reportsOrganelleDataReports
  property_count: 4
  slug: ncbi-v2reports-organelle-data-reports
- name: v2reportsTaxonomyDataReportPage
  property_count: 4
  slug: ncbi-v2reports-taxonomy-data-report-page
- name: v2reportsTaxonomyNamesDataReportPage
  property_count: 4
  slug: ncbi-v2reports-taxonomy-names-data-report-page
- name: v2reportsVirusAnnotationReportPage
  property_count: 3
  slug: ncbi-v2reports-virus-annotation-report-page
- name: v2AssemblyDatasetRequest
  property_count: 5
  slug: v2AssemblyDatasetRequest
- name: v2AssemblyLinksReply
  property_count: 1
  slug: v2AssemblyLinksReply
- name: v2DownloadSummary
  property_count: 8
  slug: v2DownloadSummary
- name: v2GeneDatasetRequest
  property_count: 9
  slug: v2GeneDatasetRequest
- name: v2OrthologRequest
  property_count: 5
  slug: v2OrthologRequest
- name: v2TaxonomyDatasetRequest
  property_count: 2
  slug: v2TaxonomyDatasetRequest
- name: v2TaxonomyNode
  property_count: 17
  slug: v2TaxonomyNode
- name: v2VirusDatasetRequest
  property_count: 17
  slug: v2VirusDatasetRequest
jsonld:
- class_count: 49
  name: Ncbi Context
  property_count: 3
  slug: ncbi-context
- class_count: 0
  name: Ncbi Provider Context
  property_count: 0
  slug: ncbi-provider
layout: provider
modified: '2026-06-13'
name: National Center for Biotechnology Information (NCBI)
nav: Providers
network: true
overview: 'National Center for Biotechnology Information (NCBI) publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including BioSample API, Gene API, Genome API, and 15 more. Tagged areas include Bioinformatics, Genomics, Life Sciences, PubMed, and Sequences.


  The National Center for Biotechnology Information (NCBI) catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  National Center for Biotechnology Information (NCBI)''s developer surface includes API reference, authentication, support, status page, engineering blog, and 27 more developer resources.'
plans:
- name: Blast
  plan_count: 1
  slug: blast
- name: Datasets
  plan_count: 1
  slug: datasets
- name: E Utilities
  plan_count: 2
  slug: e-utilities
- name: Pmc Id Converter
  plan_count: 1
  slug: pmc-id-converter
- name: Pmc Oa
  plan_count: 1
  slug: pmc-oa
- name: Pmc Oai Pmh
  plan_count: 1
  slug: pmc-oai-pmh
- name: Pubchem Pug Rest
  plan_count: 1
  slug: pubchem-pug-rest
random_paper: 12
rate_limits:
- limit_count: 0
  name: Blast
  slug: blast
- limit_count: 2
  name: Datasets
  slug: datasets
- limit_count: 3
  name: E Utilities
  slug: e-utilities
- limit_count: 0
  name: Pmc Id Converter
  slug: pmc-id-converter
- limit_count: 0
  name: Pmc Oa
  slug: pmc-oa
- limit_count: 0
  name: Pmc Oai Pmh
  slug: pmc-oai-pmh
- limit_count: 1
  name: Pubchem Pug Rest
  slug: pubchem-pug-rest
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: National Center for Biotechnology Information (NCBI) — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: ncbi-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: National Center for Biotechnology Information (NCBI) API Rules
  rule_count: 61
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 9
  slug: ncbi-rules
score:
  band: developing
  composite: 49.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 12.1
      score: 17.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.4
  coverage:
    artifact_dirs: 35
    catalog_earned: 72.6
    catalog_earned_first_party: 0.0
    catalog_gap: 42.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 67.2
    developer_ergonomics: 64.5
    discoverability: 66.1
    operational_transparency: 30.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 61.5
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ncbi/ncbi-2026-06-20T190109.png
security:
- kind: authentication
  name: National Center for Biotechnology Information (NCBI) Authentication
  slug: ncbi-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: National Center for Biotechnology Information (NCBI) Domain Security
  slug: ncbi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 5
skills:
- name: ncbi-download-genome-package
  slug: ncbi-download-genome-package
  url: https://artifacts.apis.io/ncbi/skills/ncbi-download-genome-package.md
- name: ncbi-gene-download-and-metadata
  slug: ncbi-gene-download-and-metadata
  url: https://artifacts.apis.io/ncbi/skills/ncbi-gene-download-and-metadata.md
- name: ncbi-get-virus-genome
  slug: ncbi-get-virus-genome
  url: https://artifacts.apis.io/ncbi/skills/ncbi-get-virus-genome.md
- name: ncbi-organelle-download-report
  slug: ncbi-organelle-download-report
  url: https://artifacts.apis.io/ncbi/skills/ncbi-organelle-download-report.md
- name: ncbi-taxonomy-fetch-metadata-and-names
  slug: ncbi-taxonomy-fetch-metadata-and-names
  url: https://artifacts.apis.io/ncbi/skills/ncbi-taxonomy-fetch-metadata-and-names.md
slug: ncbi
tags:
- Bioinformatics
- Genomics
- Life Sciences
- PubMed
- Sequences
- BLAST
- Taxonomy
- Chemistry
- Open Access
- Research Data
- OAI-PMH
website: https://www.ncbi.nlm.nih.gov/
---
