---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CafeDev Agentic Access
  operation_count: 4
  slug: cafedev-co-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://api.cafedev.co/v1
  baseurl_source: declared
  description: The Companies API from CafeDev — 2 operation(s) for companies.
  name: CafeDev Companies API
  slug: cafedev-co-companies-api
- baseURL: https://api.cafedev.co/v1
  baseurl_source: declared
  description: The Jobs API from CafeDev — 2 operation(s) for jobs.
  name: CafeDev Jobs API
  slug: cafedev-co-jobs-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/cafedev-co/capabilities/cafedev-co-capability-edges.yml
  title: CafeDev Business Capability Map
  type: CapabilityMap
  url: capabilities/cafedev-co-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cafedev-co/agentic-access/cafedev-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cafedev-co-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cafedev-co/rules/cafedev-co-rules.yml
  title: ''
  type: Spectral
  url: rules/cafedev-co-rules.yml
- group: design
  href: https://artifacts.apis.io/cafedev-co/json-ld/cafedev-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cafedev-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/cafedev-co/vocabulary/cafedev-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cafedev-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cafedev-co/data-model/cafedev-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cafedev-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/cafedev-co/errors/cafedev-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cafedev-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cafedev-co/conformance/cafedev-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cafedev-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cafedev-co/llms/cafedev-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cafedev-co-llms.txt
- group: other
  href: https://artifacts.apis.io/cafedev-co/hosts/cafedev-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cafedev-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/cafedev-co/vendors/cafedev-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cafedev-co-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://api.cafedev.co/docs
- group: company
  title: ''
  type: Blog
  url: https://cafedev.co/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://cafedev.co/developers/
- group: auth
  href: https://artifacts.apis.io/cafedev-co/security/cafedev-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cafedev-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cafedev.co/
created: '2026-11-03'
description: CafeDev is a job aggregation platform focused on tech roles in Latin America. It collects real tech job listings directly from company career pages and hiring platforms, presenting them in Spanish with filters for remote, technology, and seniority. The service is free for job seekers, without sponsored listings, and provides email alerts for new matches.
json_schemas:
- name: Company
  property_count: 11
  slug: cafedev-co-company
- name: JobDetail
  property_count: 26
  slug: cafedev-co-job-detail
- name: Job
  property_count: 21
  slug: cafedev-co-job
jsonld:
- class_count: 3
  name: Cafedev Co Context
  property_count: 32
  slug: cafedev-co-context
layout: provider
modified: '2026-11-03'
name: CafeDev
nav: Providers
network: true
overview: 'CafeDev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Companies API and Jobs API. Tagged areas include Company, Technology, Job, Latin America, and Aggregator.


  The CafeDev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CafeDev''s developer surface includes documentation, engineering blog, API reference, and 13 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: CafeDev API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: cafedev-co-rules
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 27.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.39
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 42.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 57.9
    developer_ergonomics: 18.6
    discoverability: 69.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/cafedev-co/cafedev-co-2026-12-08T195149.png
security:
- kind: domain-security
  name: CafeDev Domain Security
  slug: cafedev-co-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cafedev-co
tags:
- Company
- Technology
- Job
- Latin America
- Aggregator
- Free
website: https://cafedev.co/
---
