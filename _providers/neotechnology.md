---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Neotechnology API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Neotechnology API
  slug: neotechnology-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/neotechnology/plans/neotechnology-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neotechnology-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/neotechnology/rules/neotechnology-rules.yml
  title: ''
  type: Spectral
  url: rules/neotechnology-rules.yml
- group: design
  href: https://artifacts.apis.io/neotechnology/json-ld/neotechnology-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/neotechnology-context.jsonld
- group: design
  href: https://artifacts.apis.io/neotechnology/vocabulary/neotechnology-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/neotechnology-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/neotechnology/data-model/neotechnology-data-model.yml
  title: ''
  type: DataModel
  url: data-model/neotechnology-data-model.yml
- group: operate
  href: https://artifacts.apis.io/neotechnology/changelog/neotechnology-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/neotechnology-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.neo4j.com/
- group: design
  href: https://artifacts.apis.io/neotechnology/conformance/neotechnology-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neotechnology-conformance.yml
- group: agent
  href: https://artifacts.apis.io/neotechnology/llms/neotechnology-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neotechnology-llms.txt
- group: auth
  href: https://artifacts.apis.io/neotechnology/well-known/neotechnology-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/neotechnology-security.txt
- group: auth
  href: https://artifacts.apis.io/neotechnology/well-known/neotechnology-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/neotechnology-help-security.txt
- group: agent
  href: https://artifacts.apis.io/neotechnology/well-known/neotechnology-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neotechnology-well-known.yml
- group: other
  href: https://artifacts.apis.io/neotechnology/hosts/neotechnology-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neotechnology-hosts.yml
- group: other
  href: https://artifacts.apis.io/neotechnology/vendors/neotechnology-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neotechnology-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neo4j.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://support.neo4j.com/s/
- group: start
  title: ''
  type: SignUp
  url: https://neo4j.com/blog/news/register-now-global-graph-celebration-day-40-events-scheduled-worldwide/
- group: auth
  title: ''
  type: Security
  url: https://neo4j.com/blog/security/graphs-for-cybersecurity/
- group: commercial
  title: ''
  type: Pricing
  url: https://neo4j.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://neo4j.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://neo4j.com/leadership/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/neo4j
- group: start
  title: ''
  type: DeveloperPortal
  url: https://neo4j.com/developer/
- group: operate
  title: ''
  type: ChangeLog
  url: https://neo4j.com/release-notes/
- group: company
  title: ''
  type: Blog
  url: https://neo4j.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://neo4j.com/docs/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://neo4j.com/docs/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.neo4j.com/
- group: auth
  href: https://artifacts.apis.io/neotechnology/security/neotechnology-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/neotechnology-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/neotechnology/security/neotechnology-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/neotechnology-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/neotechnology/security/neotechnology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neotechnology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neo4j.com
coverage:
  checked: '2026-12-16'
  detail: The Neo4j documentation site provides extensive API references but no publicly accessible OpenAPI, GraphQL SDL, or other machine‑readable contract.
  evidence:
  - status: 404
    url: https://neo4j.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Neotechnology is a data‑intelligence platform that provides graph‑based solutions for enterprises seeking to integrate, analyze, and operationalize complex relational data. Their offerings include graph database services, AI‑enhanced knowledge layers, and tools for building data‑driven applications across industries such as finance, healthcare, and public sector. The company focuses on enabling real‑time insights, advanced analytics, and scalable graph architectures for large‑scale deployments.
image: https://dist.neo4j.com/wp-content/uploads/20260323085936/neo4j-graph-intelligence-platform-og-image.webp
json_schemas:
- name: GetExamplesUnmanagedColleaguesCypherExecutionKeanu20ReevesRe
  property_count: 1
  slug: neotechnology-get-examples-unmanaged-colleagues-cypher-execution-keanu20-reeves-re
- name: PostDbDatabaseNeo4JQueryV2Request
  property_count: 2
  slug: neotechnology-post-db-database-neo4-jquery-v2-request
- name: PostDbDatabaseNeo4JQueryV2Response
  property_count: 4
  slug: neotechnology-post-db-database-neo4-jquery-v2-response
- name: PostDbNeo4JQueryV2Response
  property_count: 1
  slug: neotechnology-post-db-neo4-jquery-v2-response
- name: PostRequest
  property_count: 2
  slug: neotechnology-post-request
- name: PostResponse
  property_count: 1
  slug: neotechnology-post-response
jsonld:
- class_count: 9
  name: Neotechnology Context
  property_count: 7
  slug: neotechnology-context
layout: provider
modified: '2026-12-16'
name: Neotechnology
nav: Providers
network: true
overview: 'Neotechnology is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Graph Database, Data Intelligence, Artificial Intelligence, Enterprise, and Knowledge Graph.


  The Neotechnology catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Neotechnology''s developer surface includes changelog, support, signup flow, pricing, engineering blog, API reference, getting-started guide, and 25 more developer resources.'
plans:
- name: Neotechnology Plans Pricing
  plan_count: 4
  slug: neotechnology-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Neotechnology API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: neotechnology-rules
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    base: 42.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.21
  coverage:
    artifact_dirs: 19
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 25.2
    developer_ergonomics: 44.2
    discoverability: 78.6
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Neotechnology Domain Security
  slug: neotechnology-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Neotechnology Vulnerability Disclosure
  slug: neotechnology-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Neotechnology Trust Center
  slug: neotechnology-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, GDPR, CSA STAR
slug: neotechnology
tags:
- Graph Database
- Data Intelligence
- Artificial Intelligence
- Enterprise
- Knowledge Graph
website: https://neo4j.com
---
