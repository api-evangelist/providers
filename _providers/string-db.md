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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: half
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 35.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://string-db.org
  baseurl_source: spec
  description: Functional annotations and term lookup
  name: STRING Annotation API
  slug: string-db-annotation-api
- baseURL: https://string-db.org
  baseurl_source: spec
  description: Functional enrichment analysis
  name: STRING Enrichment API
  slug: string-db-enrichment-api
- baseURL: https://string-db.org
  baseurl_source: spec
  description: Protein homology and similarity scores
  name: STRING Homology API
  slug: string-db-homology-api
- baseURL: https://string-db.org
  baseurl_source: spec
  description: Map protein names and synonyms to STRING identifiers
  name: STRING Identifiers API
  slug: string-db-identifiers-api
- baseURL: https://string-db.org
  baseurl_source: spec
  description: Retrieve protein-protein interaction networks
  name: STRING Network API
  slug: string-db-network-api
- baseURL: https://string-db.org
  baseurl_source: spec
  description: Utility endpoints (version, links, API key)
  name: STRING Utility API
  slug: string-db-utility-api
- baseURL: https://string-db.org
  baseurl_source: spec
  description: Values/Ranks GSEA-like enrichment (requires API key)
  name: STRING Valuesranks API
  slug: string-db-valuesranks-api
artifact_total: 28
collections:
- collection_type: open
  name: STRING REST Annotation API
  slug: open-string-db-annotation-api
- collection_type: open
  name: STRING REST Enrichment API
  slug: open-string-db-enrichment-api
- collection_type: open
  name: STRING REST Homology API
  slug: open-string-db-homology-api
- collection_type: open
  name: STRING REST Identifiers API
  slug: open-string-db-identifiers-api
- collection_type: open
  name: STRING REST Network API
  slug: open-string-db-network-api
- collection_type: open
  name: STRING REST Utility API
  slug: open-string-db-utility-api
- collection_type: open
  name: STRING REST Valuesranks API
  slug: open-string-db-valuesranks-api
common:
- group: commercial
  href: https://artifacts.apis.io/string-db/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/string-db/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/string-db/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.string-db.org/blog/
- group: company
  title: ''
  type: Website
  url: https://www.string-db.org/
- group: auth
  href: https://artifacts.apis.io/string-db/security/string-db-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/string-db-domain-security.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://string-db.org/cgi/info?footer_active_subpage=cookies
- group: other
  title: ''
  type: Licensing
  url: https://string-db.org/cgi/access?footer_active_subpage=licensing
- group: docs
  title: ''
  type: UsageGuidelines
  url: https://string-db.org/cgi/access?footer_active_subpage=usage
- group: docs
  title: ''
  type: APIDocumentation
  url: https://string-db.org/help/api/
- group: other
  title: ''
  type: Downloads
  url: https://string-db.org/cgi/download
- group: commercial
  href: https://artifacts.apis.io/string-db/terms/string-db-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/string-db-terms-of-service.yml
- group: docs
  href: https://artifacts.apis.io/string-db/ai-preferences/string-db-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/string-db-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/string-db/data-license/string-db-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/string-db-data-license.yml
description: STRING is a protein-protein interaction network database providing scored associations between proteins across thousands of organisms. The REST API enables programmatic access to interaction scores, network visualizations, functional enrichment analysis, homology data, and protein annotations. STRING integrates data from genomic context, co-expression, text mining, biochemical and genetic experiments, and curated databases.
examples:
- key_count: 3
  name: Functional Enrichment
  slug: functional-enrichment
- key_count: 3
  name: Get Interaction Partners
  slug: get-interaction-partners
- key_count: 3
  name: Get String Ids
  slug: get-string-ids
- key_count: 3
  name: Ppi Enrichment
  slug: ppi-enrichment
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://string-db.org/images/logo/logo_medium.png
json_schemas:
- name: EnrichmentResult
  property_count: 10
  slug: enrichment-result
- name: Interaction
  property_count: 13
  slug: interaction
- name: StringIdMapping
  property_count: 6
  slug: string-id-mapping
jsonld:
- class_count: 0
  name: context Context
  property_count: 38
  slug: context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.string-db.org over HTTP; 17 tools listed.
  name: STRING MCP Server
  slug: string-db
modified: '2026-10-06'
name: STRING
nav: Providers
network: true
overview: 'STRING publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Annotation API, Enrichment API, Homology API, and 4 more. Tagged areas include Bioinformatics, Proteins, Genomics, Life Sciences, and Research.


  The STRING catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  STRING''s developer surface includes engineering blog and 13 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 26
rate_limits:
- limit_count: 2
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: STRING — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: string-db-jsonschema-spectral-rules
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 12.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.56
  coverage:
    artifact_dirs: 20
    catalog_earned: 44.3
    catalog_earned_first_party: 0.0
    catalog_gap: 70.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 9.8
    contract_quality: 59.2
    developer_ergonomics: 18.6
    discoverability: 55.0
    operational_transparency: 4.8
  previous_composite: 28.6
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/string-db/string-db-2026-06-20T194621.png
security:
- kind: domain-security
  name: STRING Domain Security
  slug: string-db-domain-security
  summary_line: TLSv1.3
slug: string-db
tags:
- Bioinformatics
- Proteins
- Genomics
- Life Sciences
- Research
- Open Data
website: https://www.string-db.org/
---
