---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Kyoto Encyclopedia of Genes and Genomes (KEGG) Agentic Access
  operation_count: 13
  slug: kegg-agentic-access
  summary_line: 13 operations
api_count: 1
apis:
- description: 'The KEGG REST API provides unified programmatic access to all KEGG databases through seven operations: INFO (database statistics and release notes), LIST (entry identifiers and names), FIND (keyword a'
  name: KEGG REST API
  slug: kegg-rest-api
- baseURL: https://rest.kegg.jp
  baseurl_source: declared
  description: Convert identifiers between KEGG and external databases
  name: Kyoto Encyclopedia of Genes and Genomes (KEGG) conv API
  slug: kegg-conv-api
- baseURL: https://rest.kegg.jp
  baseurl_source: declared
  description: Find adverse drug-drug interactions
  name: Kyoto Encyclopedia of Genes and Genomes (KEGG) ddi API
  slug: kegg-ddi-api
- baseURL: https://rest.kegg.jp
  baseurl_source: declared
  description: Search entries by keyword or molecular property
  name: Kyoto Encyclopedia of Genes and Genomes (KEGG) Find API
  slug: kegg-find-api
- baseURL: https://rest.kegg.jp
  baseurl_source: declared
  description: Retrieve specific database entries
  name: Kyoto Encyclopedia of Genes and Genomes (KEGG) Get API
  slug: kegg-get-api
- baseURL: https://rest.kegg.jp
  baseurl_source: declared
  description: Display database release information and statistics
  name: Kyoto Encyclopedia of Genes and Genomes (KEGG) Info API
  slug: kegg-info-api
- baseURL: https://rest.kegg.jp
  baseurl_source: declared
  description: Find related entries using database cross-references
  name: Kyoto Encyclopedia of Genes and Genomes (KEGG) Link API
  slug: kegg-link-api
- baseURL: https://rest.kegg.jp
  baseurl_source: declared
  description: Obtain a list of entry identifiers and associated names
  name: Kyoto Encyclopedia of Genes and Genomes (KEGG) List API
  slug: kegg-list-api
artifact_total: 21
collections:
- collection_type: open
  name: KEGG REST conv API
  slug: open-kegg-conv-api
- collection_type: open
  name: KEGG REST conv ddi API
  slug: open-kegg-ddi-api
- collection_type: open
  name: KEGG REST conv find API
  slug: open-kegg-find-api
- collection_type: open
  name: KEGG REST conv get API
  slug: open-kegg-get-api
- collection_type: open
  name: KEGG REST conv info API
  slug: open-kegg-info-api
- collection_type: open
  name: KEGG REST conv link API
  slug: open-kegg-link-api
- collection_type: open
  name: KEGG REST conv list API
  slug: open-kegg-list-api
common:
- group: commercial
  href: https://artifacts.apis.io/kegg/plans/kegg-rest-api.yml
  title: ''
  type: Plans
  url: plans/kegg-rest-api.yml
- group: operate
  href: https://artifacts.apis.io/kegg/rate-limits/kegg-rest-api.yml
  title: ''
  type: RateLimits
  url: rate-limits/kegg-rest-api.yml
- group: commercial
  href: https://artifacts.apis.io/kegg/finops/overview.yml
  title: ''
  type: FinOps
  url: finops/overview.yml
- group: company
  title: ''
  type: Website
  url: https://kegg.jp
- group: agent
  href: https://artifacts.apis.io/kegg/agentic-access/kegg-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kegg-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kegg/security/kegg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kegg-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/kegg/terms/kegg-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kegg-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kegg/eligibility/kegg-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kegg-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kegg/data-license/kegg-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kegg-data-license.yml
created: '2026-06-13'
description: The Kyoto Encyclopedia of Genes and Genomes (KEGG) is an integrated database resource for understanding high-level functions and utilities of biological systems from molecular-level information derived from genome sequencing and other high-throughput experiments. The KEGG REST API at rest.kegg.jp provides programmatic access to KEGG databases covering biological pathways, metabolic networks, molecular interactions, drug targets, disease associations, chemical compounds, genomic sequences, and functional orthologs across thousands of organisms. The API exposes seven core operations — info, list, find, get, conv, link, and ddi — enabling identifier conversion, cross-database linking, keyword and structure searches, and full entry retrieval in text, KGML, and JSON formats. Academic use is free via the REST API; FTP and commercial access require subscriptions managed through NPO Bioinformatics Japan and Pathway Solutions.
finops:
- has_sources: false
  method: generated
  name: Overview
  primary_unit: ''
  service_category: ''
  slug: overview
  template: true
image: https://www.kegg.jp/favicon.ico
layout: provider
modified: '2026-09-16'
name: Kyoto Encyclopedia of Genes and Genomes (KEGG)
nav: Providers
network: true
overview: 'Kyoto Encyclopedia of Genes and Genomes (KEGG) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including conv API, ddi API, Find API, and 5 more. Tagged areas include Bioinformatics, Genomics, Life Sciences, Pathways, and Metabolomics.


  The Kyoto Encyclopedia of Genes and Genomes (KEGG) catalog on APIs.io includes 1 Spectral governance ruleset.'
plans:
- name: Kyoto Encyclopedia of Genes and Genomes (KEGG) Rest Api
  plan_count: 4
  slug: kegg-rest-api
random_paper: 14
rate_limits:
- limit_count: 1
  name: Kyoto Encyclopedia of Genes and Genomes (KEGG) Rest Api
  slug: kegg-rest-api
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Kyoto Encyclopedia of Genes and Genomes (KEGG) API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: kegg-rules
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 29.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.08
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 13.6
    contract_quality: 55.6
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 28.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/kegg/kegg-2026-06-20T183941.png
security:
- kind: domain-security
  name: Kyoto Encyclopedia of Genes and Genomes (KEGG) Domain Security
  slug: kegg-domain-security
  summary_line: TLSv1.2
slug: kegg
tags:
- Bioinformatics
- Genomics
- Life Sciences
- Pathways
- Metabolomics
- Drug Targets
- Disease
- Chemical Compounds
- Enzymes
- Orthology
website: https://kegg.jp
---
