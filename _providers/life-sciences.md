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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Life Sciences Agentic Access
  operation_count: 5
  slug: life-sciences-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: The European Medicines Agency's Clinical Trials Information System (CTIS) and the legacy EU Clinical Trials Register. CTIS is the single entry point for sponsors and regulators across the EU/EEA to su
  name: EU Clinical Trials Register / CTIS
  slug: eu-clinical-trials-register-ctis
- description: A U.S. Food and Drug Administration project that exposes public FDA data via a single Elasticsearch-backed REST/JSON API. Covers adverse-event reports, drug labels, recalls, NDC directory, device 510(
  name: openFDA
  slug: openfda
- description: The National Library of Medicine's authoritative source of FDA-approved Structured Product Labeling (SPL) for prescription and over-the-counter medications marketed in the United States. Exposes a RES
  name: DailyMed
  slug: dailymed
- description: The National Library of Medicine's web service for accessing RxNorm, the standardized nomenclature for clinical drugs that links names of drugs across the major U.S. drug vocabularies. Supports name-t
  name: RxNorm API
  slug: rxnorm-api
- description: A commercial drug knowledge API providing curated pharmacology, pharmacokinetics, drug-drug interaction, indication, and identifier cross-walk data covering small molecules and biologics. Used by clin
  name: DrugBank API
  slug: drugbank-api
- description: The set of nine programmatic interfaces (ESearch, EPost, ESummary, EFetch, ELink, EInfo, EGQuery, ESpell, ECitMatch) that provide unified access to all NCBI databases including PubMed, Gene, Genome, N
  name: NCBI Entrez E-utilities
  slug: ncbi-entrez-e-utilities
- description: The European Bioinformatics Institute's REST/JSON interface to the Ensembl genome browser. Provides programmatic access to genomic annotation, variation, comparative genomics, regulatory data, the Var
  name: Ensembl REST API
  slug: ensembl-rest-api
- description: 'The University of California Santa Cruz Genome Browser''s REST API for programmatic retrieval of assemblies, tracks, sequences, and annotations across the genomes hosted in the UCSC Browser, including '
  name: UCSC Genome Browser REST API
  slug: ucsc-genome-browser-rest-api
- description: The NIH/NLM database of relationships among human genomic variation and phenotype, with supporting evidence. Accessible programmatically via Entrez E-utilities and via a structured FTP feed of XML/JSO
  name: ClinVar (via E-utilities)
  slug: clinvar-via-e-utilities
- description: The NCBI Short Genetic Variations database, the canonical reference for single nucleotide polymorphisms (SNPs) and small insertions/deletions in humans and other organisms. Accessed via Entrez E-utili
  name: dbSNP (via E-utilities)
  slug: dbsnp-via-e-utilities
- description: Fast Healthcare Interoperability Resources (FHIR) is HL7's standard for health care data exchange. The current normative version is R5, released March 2023. Defines roughly 150 resource types covering
  name: HL7 FHIR
  slug: hl7-fhir
- description: An open-spec authorization profile layered on top of FHIR that enables third-party clinical applications to launch within an EHR session with OAuth 2.0 / OpenID Connect scopes scoped to FHIR resources
  name: SMART on FHIR
  slug: smart-on-fhir
- description: Benchling's REST API and webhook platform for its R&D cloud, exposing programmatic access to the Notebook (entries), Registry (registered entities, sequences, plasmids), Inventory (boxes, plates, loca
  name: Benchling Developer Platform
  slug: benchling-developer-platform
- description: A cloud-native scientific data platform that harmonizes instrument and informatics data across pharma R&D. Exposes REST APIs and SDKs for ingesting, querying, and integrating laboratory and computatio
  name: TetraScience Data Platform
  slug: tetrascience-data-platform
- description: Sapio Sciences' platform API providing programmatic access to its Electronic Laboratory Notebook, Laboratory Information Management System, and Scientific Data Cloud, covering samples, experiments, as
  name: Sapio Sciences ELN/LIMS API
  slug: sapio-sciences-elnlims-api
- description: DNAnexus is a cloud bioinformatics platform used by pharma, biotech, and research institutions to run genomic and biomedical compute workflows. Its platform API provides programmatic access to project
  name: DNAnexus Platform API
  slug: dnanexus-platform-api
- description: A multi-cloud bioinformatics platform (now part of Velsera) offering hosted instances of the NCI Cancer Genomics Cloud and other cohort analysis environments. Provides REST APIs for projects, files, t
  name: Seven Bridges (Velsera) Platform API
  slug: seven-bridges-velsera-platform-api
- description: The open-source Galaxy bioinformatics workbench exposes a REST API for managing histories, datasets, workflows, tools, jobs, and users across community Galaxy servers and self-hosted installations.
  name: Galaxy Project API
  slug: galaxy-project-api
- description: The Global Alliance for Genomics and Health publishes a suite of open REST specifications enabling federated access to genomic data and compute. Includes htsget (sequencing reads), DRS (Data Repositor
  name: GA4GH APIs (htsget, DRS, WES, TES, Beacon)
  slug: ga4gh-apis-htsget-drs-wes-tes-beacon
- baseURL: https://clinicaltrials.gov/api/v2/
  baseurl_source: declared
  conformant_ops: 0
  description: The Stats API from Life Sciences — 1 operation(s) for stats.
  name: Life Sciences Stats API
  slug: life-sciences-stats-api
- baseURL: https://clinicaltrials.gov/api/v2/
  baseurl_source: declared
  conformant_ops: 2
  description: The Studies API from Life Sciences — 3 operation(s) for studies.
  name: Life Sciences Studies API
  slug: life-sciences-studies-api
- baseURL: https://clinicaltrials.gov/api/v2/
  baseurl_source: declared
  conformant_ops: 1
  description: The Version API from Life Sciences — 1 operation(s) for version.
  name: Life Sciences Version API
  slug: life-sciences-version-api
artifact_total: 39
collections:
- collection_type: open
  name: ClinicalTrials.gov API v2 Stats API
  slug: open-life-sciences-stats-api
- collection_type: open
  name: ClinicalTrials.gov API v2 Stats Studies API
  slug: open-life-sciences-studies-api
- collection_type: open
  name: ClinicalTrials.gov API v2 Stats Version API
  slug: open-life-sciences-version-api
- collection_type: open
  name: ClinicalTrials.gov API v2
  slug: open-life-sciences
common:
- group: operate
  href: https://artifacts.apis.io/life-sciences/rate-limits/life-sciences-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/life-sciences-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/life-sciences/rules/life-sciences-rules.yml
  title: ''
  type: Spectral
  url: rules/life-sciences-rules.yml
- group: design
  href: https://artifacts.apis.io/life-sciences/rules/life-sciences-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/life-sciences-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/life-sciences/json-ld/life-sciences-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/life-sciences-context.jsonld
- group: design
  href: https://artifacts.apis.io/life-sciences/vocabulary/life-sciences-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/life-sciences-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/life-sciences/data-model/life-sciences-data-model.yml
  title: ''
  type: DataModel
  url: data-model/life-sciences-data-model.yml
- group: operate
  href: https://artifacts.apis.io/life-sciences/changelog/life-sciences-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/life-sciences-changelog.yml
- group: auth
  href: https://artifacts.apis.io/life-sciences/authentication/life-sciences-authentication.yml
  title: ''
  type: Authentication
  url: authentication/life-sciences-authentication.yml
- group: design
  href: https://artifacts.apis.io/life-sciences/errors/life-sciences-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/life-sciences-problem-types.yml
- group: design
  href: https://artifacts.apis.io/life-sciences/conformance/life-sciences-conformance.yml
  title: ''
  type: Conformance
  url: conformance/life-sciences-conformance.yml
- group: other
  href: https://artifacts.apis.io/life-sciences/hosts/life-sciences-hosts.yml
  title: ''
  type: Hosts
  url: hosts/life-sciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/life-sciences/vendors/life-sciences-vendors.yml
  title: ''
  type: Vendors
  url: vendors/life-sciences-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.tetrascience.com/docs/integration-quickstart-guides
- group: other
  href: https://artifacts.apis.io/life-sciences/capabilities/life-sciences-capability-edges.yml
  title: Life Sciences Business Capability Map
  type: CapabilityMap
  url: capabilities/life-sciences-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/FDA/openfda/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/FDA/openfda/blob/master/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/FDA/openfda/blob/master/CONTRIBUTING.txt
- group: commercial
  title: CC0-1.0
  type: License
  url: https://github.com/FDA/openfda/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/life-sciences/agentic-access/life-sciences-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/life-sciences-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/life-sciences/security/life-sciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/life-sciences-domain-security.yml
coverage:
  checked: '2026-12-09'
  detail: Provider documentation pages exist but no OpenAPI/GraphQL/AsyncAPI contracts were found despite probing standard locations.
  evidence:
  - status: 404
    url: https://api.fda.gov/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2025-01-01'
description: 'Industry-vertical index for the life sciences, biotechnology, and pharmaceutical landscape. Catalogs the major public and commercial APIs spanning clinical trial registries, drug and regulatory data, genomic reference data, electronic health record exchange, laboratory informatics systems, and bioinformatics pipeline platforms. The catalog is anchored by shared schemas for the three core records that recur across this domain: the clinical trial, the drug, and the gene.'
examples:
- key_count: 16
  name: Clinical Trial Example
  slug: clinical-trial-example
- key_count: 17
  name: Drug Example
  slug: drug-example
- key_count: 14
  name: Gene Example
  slug: gene-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/life-sciences.png
json_schemas:
- name: ClinicalTrial
  property_count: 17
  slug: clinical-trial
- name: Drug
  property_count: 17
  slug: drug
- name: Gene
  property_count: 14
  slug: gene
jsonld:
- class_count: 16
  name: Life Sciences Context
  property_count: 50
  slug: life-sciences-context
layout: provider
modified: '2026-05-23'
name: Life Sciences
nav: Providers
network: true
overview: 'Life Sciences publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Stats API, Studies API, Version API, and 19 more. Tagged areas include Life Sciences, Biotechnology, Pharma, Healthcare, and Clinical Trials.


  The Life Sciences catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Life Sciences'' developer surface includes changelog, authentication, getting-started guide, and 17 more developer resources.'
random_paper: 26
rate_limits:
- limit_count: 3
  name: Life Sciences Rate Limits
  slug: life-sciences-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Life Sciences — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: life-sciences-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Life Sciences API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: life-sciences-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 12.1
      score: 12.7
      weight: 0.15
    base: 40.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.06
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.4
    catalog_earned_first_party: 12.0
    catalog_gap: 40.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 31.8
    contract_quality: 66.4
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 57.1
  previous_composite: 41.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/life-sciences/life-sciences-2026-06-20T184511.png
security:
- kind: authentication
  name: Life Sciences Authentication
  slug: life-sciences-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Life Sciences Domain Security
  slug: life-sciences-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: life-sciences
tags:
- Life Sciences
- Biotechnology
- Pharma
- Healthcare
- Clinical Trials
- Drug Information
- Genomics
- Bioinformatics
- Electronic Health Records
- FHIR
- Lab Informatics
---
