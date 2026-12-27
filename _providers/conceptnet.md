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
  band: agent-ready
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
    error_semantics: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ConceptNet Agentic Access
  operation_count: 9
  slug: conceptnet-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- description: The ConceptNet REST API exposes the full ConceptNet 5 knowledge graph via JSON-LD endpoints. Consumers can look up concept nodes by language and term, query edges by relation type, retrieve semantical
  name: ConceptNet REST API
  slug: conceptnet-rest-api
- baseURL: https://api.conceptnet.io
  baseurl_source: declared
  description: Look up concept nodes in the knowledge graph
  name: ConceptNet Concepts API
  slug: conceptnet-concepts-api
- baseURL: https://api.conceptnet.io
  baseurl_source: declared
  description: Access individual edge (assertion) records
  name: ConceptNet Edges API
  slug: conceptnet-edges-api
- baseURL: https://api.conceptnet.io
  baseurl_source: declared
  description: Complex multi-parameter edge queries
  name: ConceptNet Query API
  slug: conceptnet-query-api
- baseURL: https://api.conceptnet.io
  baseurl_source: declared
  description: Browse edges grouped by relation type
  name: ConceptNet Relations API
  slug: conceptnet-relations-api
- baseURL: https://api.conceptnet.io
  baseurl_source: declared
  description: Semantic similarity and relatedness using Numberbatch embeddings
  name: ConceptNet Similarity API
  slug: conceptnet-similarity-api
- baseURL: https://api.conceptnet.io
  baseurl_source: declared
  description: Access provenance and source information
  name: ConceptNet Sources API
  slug: conceptnet-sources-api
- baseURL: https://api.conceptnet.io
  baseurl_source: declared
  description: URI normalization and text standardization
  name: ConceptNet Utilities API
  slug: conceptnet-utilities-api
artifact_total: 29
collections:
- collection_type: open
  name: ConceptNet REST Concepts API
  slug: open-conceptnet-concepts-api
- collection_type: open
  name: ConceptNet REST Concepts Edges API
  slug: open-conceptnet-edges-api
- collection_type: open
  name: ConceptNet REST Concepts Query API
  slug: open-conceptnet-query-api
- collection_type: open
  name: ConceptNet REST Concepts Relations API
  slug: open-conceptnet-relations-api
- collection_type: open
  name: ConceptNet REST Concepts Similarity API
  slug: open-conceptnet-similarity-api
- collection_type: open
  name: ConceptNet REST Concepts Sources API
  slug: open-conceptnet-sources-api
- collection_type: open
  name: ConceptNet REST Concepts Utilities API
  slug: open-conceptnet-utilities-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/commonsense/conceptnet5/issues
- group: agent
  href: https://artifacts.apis.io/conceptnet/agentic-access/conceptnet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/conceptnet-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/conceptnet/security/conceptnet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conceptnet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://conceptnet.io
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/commonsense/conceptnet5/wiki/API
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/commonsense/conceptnet5/wiki
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/commonsense
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/commonsense/conceptnet5
- group: commercial
  title: ''
  type: License
  url: https://creativecommons.org/licenses/by-sa/4.0/
- group: other
  title: ''
  type: Downloads
  url: https://github.com/commonsense/conceptnet5/wiki/Downloads
- group: operate
  title: ''
  type: FAQ
  url: https://github.com/commonsense/conceptnet5/wiki/FAQ
- group: operate
  title: ''
  type: Support
  url: https://groups.google.com/g/conceptnet-users
- group: commercial
  href: https://artifacts.apis.io/conceptnet/plans/conceptnet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/conceptnet-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/conceptnet/rate-limits/conceptnet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/conceptnet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/conceptnet/finops/conceptnet-finops.yml
  title: ''
  type: FinOps
  url: finops/conceptnet-finops.yml
created: '2026-06-13'
description: ConceptNet is a freely available multilingual knowledge graph that gives computers access to common-sense knowledge. It represents over 13 million links between concepts across 100+ languages, drawing from crowd-sourced resources (Open Mind Common Sense, Wiktionary), expert-created resources (WordNet, JMDict), and games with a purpose (Verbosity, nadya.jp). The public REST API provides JSON-LD responses and receives over 50,000 daily hits. ConceptNet also powers Numberbatch, a set of multilingual word embeddings aligned across languages that outperform word2vec, GloVe, and fastText on standard benchmarks.
examples:
- key_count: 4
  name: Get Concept Node
  slug: get-concept-node
- key_count: 4
  name: Get Related Concepts
  slug: get-related-concepts
- key_count: 4
  name: Get Relatedness
  slug: get-relatedness
- key_count: 4
  name: Normalize Uri
  slug: normalize-uri
- key_count: 4
  name: Query Edges
  slug: query-edges
finops:
- has_sources: false
  method: generated
  name: ConceptNet Finops
  primary_unit: ''
  service_category: ''
  slug: conceptnet-finops
  template: true
image: https://conceptnet.io/img/conceptnet-logo.png
json_schemas:
- name: ConceptNet Concept Node
  property_count: 4
  slug: concept-node
- name: ConceptNet Edge
  property_count: 9
  slug: edge
- name: ConceptNet Relatedness Result
  property_count: 4
  slug: relatedness
layout: provider
modified: '2026-06-13'
name: ConceptNet
nav: Providers
network: true
overview: 'ConceptNet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Concepts API, Edges API, Query API, and 5 more. Tagged areas include Knowledge Graph, Natural Language Processing, Semantic Web, Common Sense, and Multilingual.


  The ConceptNet catalog on APIs.io includes 1 Spectral governance ruleset.


  ConceptNet''s developer surface includes documentation, getting-started guide, FAQ, support, and 11 more developer resources.'
plans:
- name: ConceptNet Plans Pricing
  plan_count: 2
  slug: conceptnet-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: ConceptNet Rate Limits
  slug: conceptnet-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: ConceptNet — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: conceptnet-jsonschema-spectral-rules
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.0
      facet: regulatory
      mean: 13.3
      score: 0.0
      weight: 0.15
    base: 28.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.92
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.3
    catalog_earned_first_party: 0.0
    catalog_gap: 69.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 54.4
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 26.9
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
    regime: Government & Public Sector
    regime_id: government
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/conceptnet/conceptnet-2026-06-20T174840.png
security:
- kind: domain-security
  name: ConceptNet Domain Security
  slug: conceptnet-domain-security
  summary_line: TLSv1.2
slug: conceptnet
tags:
- Knowledge Graph
- Natural Language Processing
- Semantic Web
- Common Sense
- Multilingual
- Word Embeddings
- Linked Data
- Open Data
website: https://conceptnet.io
---
