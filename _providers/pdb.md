---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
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
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: RCSB PDB Agentic Access
  operation_count: 28
  slug: pdb-agentic-access
  summary_line: 28 operations · 9 acting
api_count: 3
apis:
- description: Provides structured access to the complete RCSB PDB holdings via REST and GraphQL interfaces. Given a known PDB identifier, callers can retrieve rich JSON metadata about entries, polymer entities, non
  name: RCSB PDB Data API
  slug: rcsb-pdb-data-api
- description: GraphQL service providing sequence-level alignments between structural databases and external sequence resources. Exposes two core queries — alignment and annotations — enabling callers to map PDB cha
  name: RCSB PDB Sequence Coordinates API
  slug: rcsb-pdb-sequence-coordinates-api
- description: Asynchronous REST API that performs programmatic structure alignment calculations between PDB entries or user-supplied coordinate files. Callers submit an alignment job via POST /submit (accepting PDB
  name: RCSB PDB Structure Alignment API
  slug: rcsb-pdb-alignment-api
- baseURL: https://data.rcsb.org/rest/v1/core
  baseurl_source: declared
  description: The General API from RCSB PDB — 12 operation(s) for general.
  name: RCSB PDB General API
  slug: pdb-general-api
- baseURL: https://data.rcsb.org/rest/v1/core
  baseurl_source: declared
  description: The Metadata Service API from RCSB PDB — 3 operation(s) for metadata service.
  name: RCSB PDB Metadata Service API
  slug: pdb-metadata-service-api
- baseURL: https://data.rcsb.org/rest/v1/core
  baseurl_source: declared
  description: The Search Service API from RCSB PDB — 2 operation(s) for search service.
  name: RCSB PDB Search Service API
  slug: pdb-search-service-api
- baseURL: https://data.rcsb.org/rest/v1/core
  baseurl_source: declared
  description: The Suggest Service API from RCSB PDB — 1 operation(s) for suggest service.
  name: RCSB PDB Suggest Service API
  slug: pdb-suggest-service-api
artifact_total: 18
collections:
- collection_type: open
  name: ModelServer General API
  slug: open-pdb-general-api
- collection_type: open
  name: ModelServer General Metadata Service API
  slug: open-pdb-metadata-service-api
- collection_type: open
  name: ModelServer General Search Service API
  slug: open-pdb-search-service-api
- collection_type: open
  name: ModelServer General Suggest Service API
  slug: open-pdb-suggest-service-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.rcsb.org/pages/news
- group: agent
  href: https://artifacts.apis.io/pdb/agentic-access/pdb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pdb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pdb/security/pdb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdb-domain-security.yml
- group: design
  href: https://artifacts.apis.io/pdb/json-ld/pdb.json
  title: ''
  type: JSONLD
  url: json-ld/pdb.json
- group: company
  title: ''
  type: Website
  url: https://www.rcsb.org
- group: docs
  title: ''
  type: Documentation
  url: https://www.rcsb.org/docs/programmatic-access/web-apis-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://www.rcsb.org/docs/programmatic-access
- group: other
  title: ''
  type: FileDownloads
  url: https://files.wwpdb.org
- group: build
  title: ''
  type: GitHub
  url: https://github.com/rcsb
- group: build
  title: ''
  type: PythonSDK
  url: https://github.com/rcsb/py-rcsb-api
- group: build
  title: ''
  type: JavaScriptSDK
  url: https://github.com/rcsb/rcsb-api-tools
- group: operate
  title: ''
  type: StatusPage
  url: https://www.rcsb.org/pages/policies
- group: operate
  href: https://artifacts.apis.io/pdb/rate-limits/pdb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pdb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pdb/plans/pdb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pdb-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/pdb/finops/pdb-finops.yml
  title: ''
  type: FinOps
  url: finops/pdb-finops.yml
- group: operate
  title: ''
  type: Contact
  url: mailto:info@rcsb.org
- group: other
  title: ''
  type: MailingList
  url: https://groups.google.com/g/rcsb-pdb-api-announcements
created: '2026-06-13'
description: RCSB Protein Data Bank (RCSB PDB) is a scientific data resource providing free, open access to the 3D structural data of biological macromolecules including proteins, nucleic acids, and complex assemblies. It serves researchers worldwide through a suite of programmatic APIs covering data retrieval, full-text and attribute search, sequence and structure similarity search, molecular model data access, volumetric electron density maps, sequence coordinate alignments, and structure alignment calculations.
finops:
- has_sources: true
  method: generated
  name: RCSB PDB Finops
  primary_unit: request
  service_category: Open Scientific Data API
  slug: pdb-finops
  template: false
graphqls:
- description: The RCSB PDB GraphQL API provides flexible, field-selective access to the complete structural biology holdings of the Protein Data Bank. Callers can retrieve richly nested metadata about entries, poly
  name: RCSB Protein Data Bank GraphQL API
  slug: pdb-graphql
image: https://www.rcsb.org/img/rcsb_logo.png
layout: provider
modified: '2026-10-06'
name: RCSB PDB
nav: Providers
network: true
overview: 'RCSB PDB publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including General API, Metadata Service API, Search Service API, and 4 more. Tagged areas include Structural Biology, Proteomics, Bioinformatics, Genomics, and Life Sciences.


  The RCSB PDB catalog on APIs.io includes 1 Spectral governance ruleset.


  RCSB PDB''s developer surface includes engineering blog, documentation, getting-started guide, GitHub presence, and 13 more developer resources.'
plans:
- name: RCSB PDB Plans Pricing
  plan_count: 1
  slug: pdb-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 7
  name: RCSB PDB Rate Limits
  slug: pdb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: RCSB PDB API Rules
  rule_count: 41
  severity_counts:
    error: 32
    hint: 0
    info: 2
    warn: 7
  slug: pdb-rules
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.58
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.5
    catalog_earned_first_party: 0.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 43.5
    developer_ergonomics: 23.3
    discoverability: 71.4
    operational_transparency: 26.2
  previous_composite: 27.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pdb/pdb-2026-06-20T191514.png
security:
- kind: domain-security
  name: RCSB PDB Domain Security
  slug: pdb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pdb
tags:
- Structural Biology
- Proteomics
- Bioinformatics
- Genomics
- Life Sciences
- Open Data
- Research
- Macromolecules
- Crystallography
- NMR
- Research Data
website: https://www.rcsb.org
---
