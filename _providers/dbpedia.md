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
  band: human-only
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Public SPARQL 1.1 query endpoint backed by OpenLink Virtuoso over the DBpedia knowledge graph derived from Wikipedia. Supports up to 10,000 result rows, 120-second query timeout, and 100 requests/seco
  name: DBpedia SPARQL Endpoint
  slug: sparql
- description: 'REST API for entity retrieval and auto-complete over the DBpedia knowledge graph. Resolves plain-text keywords to DBpedia resource URIs. Supports keyword search (/api/search) and prefix/auto-complete '
  name: DBpedia Lookup Service
  slug: lookup
- description: REST API for automatic annotation and entity linking of natural language text to DBpedia resources. Accepts text via HTTP GET or POST and returns mentions linked to DBpedia URIs. Supports multi-langua
  name: DBpedia Spotlight
  slug: spotlight
- description: 'HTTP Linked Data access to DBpedia resources via content negotiation. Dereference any DBpedia entity URI (http://dbpedia.org/resource/{EntityName}) using an Accept header to retrieve RDF descriptions '
  name: DBpedia Linked Data
  slug: linked-data
- description: Real-time SPARQL endpoint and Linked Data access over continuously updated DBpedia data derived from near-real-time Wikipedia edits. SPARQL endpoint at http://live.dbpedia.org/sparql. Provides 19 type
  name: DBpedia Live
  slug: live
- description: Data cataloging, versioning, and publishing platform for DBpedia and community datasets. Exposes a SPARQL API for querying RDF metadata and a Search API for discovering published datasets. Data metada
  name: DBpedia Databus
  slug: databus
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/dbpedia/security/dbpedia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dbpedia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dbpedia.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.dbpedia.org/resources/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/dbpedia
- group: operate
  title: ''
  type: Forums
  url: https://forum.dbpedia.org/
- group: company
  title: ''
  type: Blog
  url: https://www.dbpedia.org/blog/
- group: commercial
  href: https://artifacts.apis.io/dbpedia/plans/dbpedia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dbpedia-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dbpedia/rate-limits/dbpedia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dbpedia-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dbpedia/finops/dbpedia-finops.yml
  title: ''
  type: FinOps
  url: finops/dbpedia-finops.yml
- group: commercial
  href: https://artifacts.apis.io/dbpedia/terms/dbpedia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dbpedia-terms-of-service.yml
created: '2026-06-13'
description: DBpedia is a community project that extracts structured data from Wikipedia and publishes it as Linked Open Data on the Web. It provides a SPARQL endpoint, a Lookup Service for entity resolution, a Spotlight API for text annotation, a Live endpoint for real-time Wikipedia data, and Linked Data access via HTTP content negotiation — forming a queryable cross-linked knowledge graph of Wikipedia-derived facts.
finops:
- has_sources: true
  method: generated
  name: DBpedia Finops
  primary_unit: ''
  service_category: Data and Analytics
  slug: dbpedia-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dbpedia.png
layout: provider
modified: '2026-06-13'
name: DBpedia
nav: Providers
network: true
overview: 'DBpedia is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Linked Data, Knowledge Graph, SPARQL, Semantic Web, and Wikipedia.


  DBpedia''s developer surface includes documentation, GitHub presence, engineering blog, and 7 more developer resources.'
plans:
- name: DBpedia Plans Pricing
  plan_count: 2
  slug: dbpedia-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 7
  name: DBpedia Rate Limits
  slug: dbpedia-rate-limits
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 13.3
      score: 3.7
      weight: 0.15
    base: 14.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.45
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.0
    catalog_earned_first_party: 0.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 71.4
    operational_transparency: 11.9
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dbpedia/dbpedia-2026-06-20T175737.png
security:
- kind: domain-security
  name: DBpedia Domain Security
  slug: dbpedia-domain-security
  summary_line: TLSv1.3 · HSTS
slug: dbpedia
tags:
- Linked Data
- Knowledge Graph
- SPARQL
- Semantic Web
- Wikipedia
- Open Data
- Entity Linking
- RDF
- Ontology
website: https://www.dbpedia.org/
---
