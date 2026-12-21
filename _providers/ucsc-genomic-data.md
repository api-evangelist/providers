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
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.4
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: UCSC Genomic Data Agentic Access
  operation_count: 12
  slug: ucsc-genomic-data-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- baseURL: https://api.genome.ucsc.edu
  baseurl_source: declared
  conformant_ops: 1
  description: Genome assembly discovery and search
  name: UCSC Genomic Data Genomes API
  slug: ucsc-genomic-data-genomes-api
- baseURL: https://api.genome.ucsc.edu
  baseurl_source: declared
  conformant_ops: 1
  description: Track hub management
  name: UCSC Genomic Data Hubs API
  slug: ucsc-genomic-data-hubs-api
- baseURL: https://api.genome.ucsc.edu
  baseurl_source: declared
  description: Genome browser search
  name: UCSC Genomic Data Search API
  slug: ucsc-genomic-data-search-api
- baseURL: https://api.genome.ucsc.edu
  baseurl_source: declared
  description: DNA sequence retrieval
  name: UCSC Genomic Data Sequences API
  slug: ucsc-genomic-data-sequences-api
- baseURL: https://api.genome.ucsc.edu
  baseurl_source: declared
  description: Annotation track listings and data retrieval
  name: UCSC Genomic Data Tracks API
  slug: ucsc-genomic-data-tracks-api
artifact_total: 25
collections:
- collection_type: open
  name: UCSC Genome Browser REST Genomes API
  slug: open-ucsc-genomic-data-genomes-api
- collection_type: open
  name: UCSC Genome Browser REST Genomes Hubs API
  slug: open-ucsc-genomic-data-hubs-api
- collection_type: open
  name: UCSC Genome Browser REST Genomes Search API
  slug: open-ucsc-genomic-data-search-api
- collection_type: open
  name: UCSC Genome Browser REST Genomes Sequences API
  slug: open-ucsc-genomic-data-sequences-api
- collection_type: open
  name: UCSC Genome Browser REST Genomes Tracks API
  slug: open-ucsc-genomic-data-tracks-api
- collection_type: open
  name: UCSC Genome Browser REST API
  slug: open-ucsc-genomic-data
common:
- group: other
  href: https://artifacts.apis.io/ucsc-genomic-data/capabilities/ucsc-genomic-data-capability-edges.yml
  title: UCSC Genomic Data Business Capability Map
  type: CapabilityMap
  url: capabilities/ucsc-genomic-data-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/ucsc-genomic-data/plans/ucsc-genomic-data-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ucsc-genomic-data-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ucsc-genomic-data/rate-limits/ucsc-genomic-data-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ucsc-genomic-data-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ucsc-genomic-data/finops/ucsc-genomic-data-finops.yml
  title: ''
  type: FinOps
  url: finops/ucsc-genomic-data-finops.yml
- group: company
  title: ''
  type: Website
  url: https://ucsc.edu
- group: agent
  href: https://artifacts.apis.io/ucsc-genomic-data/agentic-access/ucsc-genomic-data-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ucsc-genomic-data-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ucsc-genomic-data/security/ucsc-genomic-data-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ucsc-genomic-data-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ucsc-genomic-data/security/ucsc-genomic-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ucsc-genomic-data-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ucscgenomebrowser
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ucsc-genomics-institute
- group: company
  title: ''
  type: Blog
  url: https://genome-blog.soe.ucsc.edu/blog/feed
created: '2025-03-01'
description: The UCSC Genome Browser is a widely-used bioinformatics tool providing access to genomic data, sequence information, and annotation tracks for hundreds of organisms. The REST API provides programmatic access to genome assemblies, DNA sequences, annotation tracks, and track hubs. No authentication is required; rate limiting of one request per second is recommended. Data is returned in JSON format.
examples:
- key_count: 2
  name: Ucsc Get Dna Sequence Example
  slug: ucsc-get-dna-sequence-example
- key_count: 2
  name: Ucsc List Tracks Example
  slug: ucsc-list-tracks-example
finops:
- has_sources: false
  method: generated
  name: UCSC Genomic Data Finops
  primary_unit: request
  service_category: API
  slug: ucsc-genomic-data-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ucsc-genomic-data.png
json_schemas:
- name: UCSC DNA Sequence Result
  property_count: 5
  slug: ucsc-genomic-data-sequence
- name: UCSC Genome Browser Track
  property_count: 7
  slug: ucsc-genomic-data-track
json_structures:
- name: UCSC Genomic Data Structure
  property_count: 0
  slug: ucsc-genomic-data-structure
jsonld:
- class_count: 5
  name: Ucsc Genomic Data Context
  property_count: 16
  slug: ucsc-genomic-data-context
layout: provider
modified: '2026-09-16'
name: UCSC Genomic Data
nav: Providers
network: true
overview: 'UCSC Genomic Data publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Genomes API, Hubs API, Search API, and 2 more. Tagged areas include Genomics, Bioinformatics, DNA, Biology, and Research.


  The UCSC Genomic Data catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  UCSC Genomic Data''s developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: UCSC Genomic Data Plans Pricing
  plan_count: 3
  slug: ucsc-genomic-data-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: UCSC Genomic Data Rate Limits
  slug: ucsc-genomic-data-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: UCSC Genomic Data — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ucsc-genomic-data-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: UCSC Genomic Data API Rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: ucsc-genomic-data-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    base: 31.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.63
  coverage:
    artifact_dirs: 19
    catalog_earned: 67.5
    catalog_earned_first_party: 0.0
    catalog_gap: 47.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 66.3
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 31.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.0
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ucsc-genomic-data/ucsc-genomic-data-2026-06-20T195951.png
security:
- kind: domain-security
  name: UCSC Genomic Data Domain Security
  slug: ucsc-genomic-data-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: UCSC Genomic Data Vulnerability Disclosure
  slug: ucsc-genomic-data-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ucsc-genomic-data
tags:
- Genomics
- Bioinformatics
- DNA
- Biology
- Research
- Open Science
website: https://ucsc.edu
---
