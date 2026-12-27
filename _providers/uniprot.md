---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 13.3
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Search and retrieve protein entries from UniProtKB, which integrates Swiss-Prot (manually reviewed) and TrEMBL (computationally annotated) databases. Supports full-text and field-specific queries, ret
  name: UniProtKB REST API
  slug: uniprotkb-rest-api
- description: UniRef (UniProt Reference Clusters) groups similar sequences to reduce redundancy. UniRef100 combines identical sequences; UniRef90 clusters sequences sharing 90% identity; UniRef50 clusters at 50%. T
  name: UniRef REST API
  slug: uniref-rest-api
- description: 'UniParc (UniProt Archive) is a comprehensive non-redundant database of publicly available protein sequences. Each unique sequence appears once with a stable UniParc identifier and cross-references to '
  name: UniParc REST API
  slug: uniparc-rest-api
- description: Provides access to UniProt proteomes — the complete or near-complete sets of proteins from fully sequenced organisms. Supports retrieval of reference proteomes and gene-centric proteome data. Useful f
  name: Proteomes REST API
  slug: proteomes-rest-api
- description: 'Maps identifiers between UniProt accessions and over 150 external database identifiers (e.g., RefSeq, Ensembl, PDB, ChEMBL, KEGG, OMIM). Asynchronous job-based service: submit a mapping job, poll for '
  name: ID Mapping REST API
  slug: id-mapping-rest-api
- description: A standards-compliant SPARQL 1.1 endpoint exposing the full UniProt knowledge graph as RDF. The current release contains approximately 232 billion triples across 21 named graphs. Supports complex biol
  name: UniProt SPARQL Endpoint
  slug: uniprot-sparql-endpoint
- description: The EMBL-EBI Proteins API provides integrated access to UniProt protein annotations alongside large-scale study data including variation data from 1000 Genomes, ClinVar, ExAC, COSMIC, gnomAD, and TCGA
  name: EBI Proteins REST API
  slug: ebi-proteins-rest-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/uniprot/hosts/uniprot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uniprot-hosts.yml
- group: build
  href: https://artifacts.apis.io/uniprot/integrations/uniprot-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/uniprot-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/uniprot/packages/uniprot-packages.yml
  title: ''
  type: SDKs
  url: packages/uniprot-packages.yml
- group: build
  href: https://artifacts.apis.io/uniprot/packages/uniprot-packages.yml
  title: ''
  type: Packages
  url: packages/uniprot-packages.yml
- group: commercial
  href: https://artifacts.apis.io/uniprot/plans/free.yml
  title: ''
  type: Plans
  url: plans/free.yml
- group: operate
  href: https://artifacts.apis.io/uniprot/rate-limits/default.yml
  title: ''
  type: RateLimits
  url: rate-limits/default.yml
- group: commercial
  href: https://artifacts.apis.io/uniprot/finops/overview.yml
  title: ''
  type: FinOps
  url: finops/overview.yml
- group: company
  title: ''
  type: Blog
  url: https://www.uniprot.org/blog/
- group: company
  title: ''
  type: Website
  url: https://uniprot.org
- group: auth
  href: https://artifacts.apis.io/uniprot/security/uniprot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uniprot-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.uniprot.org/help/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.uniprot.org/help/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.uniprot.org/help/getting_started
- group: operate
  title: ''
  type: Support
  url: https://www.uniprot.org/help/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uniprot.org/help/license
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uniprot.org/help/privacy
coverage:
  checked: '2026-12-11'
  detail: Provider documentation pages exist but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec was found.
  evidence:
  - status: 404
    url: https://rest.uniprot.org/openapi.json
  - status: 200
    url: https://rest.uniprot.org/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2002-01-01'
description: UniProt is the world's leading high-quality, comprehensive, and freely accessible resource for protein sequence and functional annotation data. Maintained by the UniProt Consortium (EMBL-EBI, SIB, and PIR), it integrates information from experimental literature and computational analysis to provide a single authoritative source on protein function, taxonomy, sequences, cross-references, and disease associations. UniProt exposes a REST API at rest.uniprot.org for searching and retrieving entries from UniProtKB, UniRef, UniParc, Proteomes, and supporting services such as ID mapping. All data is freely available under Creative Commons Attribution 4.0.
finops:
- has_sources: false
  method: generated
  name: Overview
  primary_unit: ''
  service_category: ''
  slug: overview
  template: true
image: https://www.uniprot.org/images/logos/uniprot.svg
jsonld:
- class_count: 0
  name: Apis Context
  property_count: 0
  slug: apis
layout: provider
modified: '2026-10-06'
name: UniProt
nav: Providers
network: true
overview: 'UniProt is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including UniProtKB REST API, and 6 more. Tagged areas include Proteins, Bioinformatics, Genomics, Life Sciences, and Open Data.


  The UniProt catalog on APIs.io includes 1 JSON-LD context.


  UniProt''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, and 11 more developer resources.'
plans:
- name: Free
  plan_count: 1
  slug: free
random_paper: 25
rate_limits:
- limit_count: 3
  name: Default
  slug: default
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 12.1
      score: 10.6
      weight: 0.15
    base: 29.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.6
  coverage:
    artifact_dirs: 15
    catalog_earned: 50.0
    catalog_earned_first_party: 0.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 36.5
    developer_ergonomics: 41.9
    discoverability: 71.4
    operational_transparency: 7.1
  previous_composite: 29.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/uniprot/uniprot-2026-06-20T200029.png
security:
- kind: domain-security
  name: UniProt Domain Security
  slug: uniprot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uniprot
tags:
- Proteins
- Bioinformatics
- Genomics
- Life Sciences
- Open Data
website: https://uniprot.org
---
