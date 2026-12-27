---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: RunRiva Agentic Access
  operation_count: 14
  slug: runriva-com-agentic-access
  summary_line: 14 operations · 1 acting
api_count: 1
apis:
- baseURL: https://quizbase.runriva.com
  baseurl_source: declared
  description: Authenticated key info and usage.
  name: RunRiva Account API
  slug: runriva-com-account-api
- baseURL: https://quizbase.runriva.com
  baseurl_source: declared
  description: Categories, topics, tags, subcategories, languages, stats.
  name: RunRiva Discovery API
  slug: runriva-com-discovery-api
- baseURL: https://quizbase.runriva.com
  baseurl_source: declared
  description: Quiz content — list, random, by id.
  name: RunRiva Questions API
  slug: runriva-com-questions-api
- baseURL: https://quizbase.runriva.com
  baseurl_source: declared
  description: Public problem reports (no key required).
  name: RunRiva Reports API
  slug: runriva-com-reports-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/runriva-com/capabilities/runriva-com-capability-edges.yml
  title: RunRiva Business Capability Map
  type: CapabilityMap
  url: capabilities/runriva-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/runriva-com/agentic-access/runriva-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/runriva-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/runriva-com/rules/runriva-com-rules.yml
  title: ''
  type: Spectral
  url: rules/runriva-com-rules.yml
- group: design
  href: https://artifacts.apis.io/runriva-com/json-ld/runriva-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/runriva-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/runriva-com/vocabulary/runriva-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/runriva-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/runriva-com/data-model/runriva-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/runriva-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/runriva-com/changelog/runriva-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/runriva-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/runriva-com/errors/runriva-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/runriva-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/runriva-com/conformance/runriva-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runriva-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/runriva-com/llms/runriva-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runriva-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/runriva-com/well-known/runriva-com-roundkit-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/runriva-com-roundkit-security.txt
- group: auth
  href: https://artifacts.apis.io/runriva-com/well-known/runriva-com-quizbase-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/runriva-com-quizbase-security.txt
- group: agent
  href: https://artifacts.apis.io/runriva-com/well-known/runriva-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/runriva-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/runriva-com/hosts/runriva-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/runriva-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/runriva-com/vendors/runriva-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/runriva-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://runriva.com/whats-new/
- group: auth
  href: https://artifacts.apis.io/runriva-com/authentication/runriva-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runriva-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/runriva-com/security/runriva-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runriva-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://runriva.com/
- group: docs
  title: ''
  type: Documentation
  url: https://quizbase.runriva.com/docs
created: '2026-11-24'
description: RunRiva provides a suite of quiz and trivia applications for players, hosts, and developers. Their products include Quiz Apps, RoundKit, RunRiva app, QuizBase, and RunRiva Quiz Show. They also offer a trivia API for developers to integrate quiz content into their own services, with open datasets, versioned questions, and licensing information. The company focuses on engaging quiz experiences and open data for educational and entertainment purposes.
image: https://runriva.com/images/og/home-en.png
json_schemas:
- name: MeResponse
  property_count: 5
  slug: runriva-com-me-response
- name: ReportAcceptedResponse
  property_count: 3
  slug: runriva-com-report-accepted-response
- name: ReportRequest
  property_count: 6
  slug: runriva-com-report-request
- name: StatsResponse
  property_count: 10
  slug: runriva-com-stats-response
- name: TopicDetailResponse
  property_count: 4
  slug: runriva-com-topic-detail-response
- name: UsageResponse
  property_count: 3
  slug: runriva-com-usage-response
jsonld:
- class_count: 51
  name: Runriva Com Context
  property_count: 112
  slug: runriva-com-context
layout: provider
modified: '2026-11-24'
name: RunRiva
nav: Providers
network: true
overview: 'RunRiva publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Discovery API, Questions API, and 1 more. Tagged areas include Quiz, Trivia, Education, and Entertainment.


  The RunRiva catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RunRiva''s developer surface includes changelog, authentication, documentation, and 17 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: RunRiva API Rules
  rule_count: 62
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 9
  slug: runriva-com-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 18.4
      score: 18.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.9
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: RunRiva Authentication
  slug: runriva-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: RunRiva Domain Security
  slug: runriva-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: runriva-com
tags:
- Quiz
- Trivia
- Education
- Entertainment
website: https://runriva.com/
---
