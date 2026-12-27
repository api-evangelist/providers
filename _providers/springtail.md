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
  score: 17.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Springtail provides a search API for its documentation site.
  name: Springtail API
  slug: springtail-api-2
- description: Springtail API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: Springtail API
  slug: springtail-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/springtail/rules/springtail-rules.yml
  title: ''
  type: Spectral
  url: rules/springtail-rules.yml
- group: design
  href: https://artifacts.apis.io/springtail/json-ld/springtail-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/springtail-context.jsonld
- group: design
  href: https://artifacts.apis.io/springtail/vocabulary/springtail-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/springtail-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/springtail/data-model/springtail-data-model.yml
  title: ''
  type: DataModel
  url: data-model/springtail-data-model.yml
- group: design
  href: https://artifacts.apis.io/springtail/conformance/springtail-conformance.yml
  title: ''
  type: Conformance
  url: conformance/springtail-conformance.yml
- group: agent
  href: https://artifacts.apis.io/springtail/llms/springtail-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/springtail-llms.txt
- group: other
  href: https://artifacts.apis.io/springtail/a2a/springtail-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/springtail-a2a.yml
- group: agent
  href: https://artifacts.apis.io/springtail/well-known/springtail-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/springtail-well-known.yml
- group: other
  href: https://artifacts.apis.io/springtail/hosts/springtail-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/springtail-hosts.yml
- group: other
  href: https://artifacts.apis.io/springtail/vendors/springtail-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/springtail-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.springtail.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Springtail-inc
- group: company
  title: ''
  type: Blog
  url: https://www.springtail.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.springtail.io/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.springtail.io/
- group: auth
  href: https://artifacts.apis.io/springtail/security/springtail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/springtail-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.springtail.io
coverage:
  checked: '2026-12-22'
  detail: Documentation is public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found.
  evidence:
  - status: 200
    url: https://docs.springtail.io/introduction.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Springtail builds tools to scale PostgreSQL read performance without migrations or code changes. After two years of development the team joined Shopify and announced the project will be open‑sourced, allowing the community to benefit from scalable Postgres replicas. The company focuses on simplifying data infrastructure for developers and offers an open‑source solution for high‑performance read scaling.
image: https://cdn.prod.website-files.com/651dd1b284d836e6d5b23cc2/67187a4befef659928aa0f6e_springtail-home.png
json_schemas:
- name: GetConfigResponse
  property_count: 2
  slug: springtail-get-config-response
- name: GetHealthResponse
  property_count: 1
  slug: springtail-get-health-response
- name: GetLoggingResponse
  property_count: 3
  slug: springtail-get-logging-response
- name: PostLoggingRequest
  property_count: 5
  slug: springtail-post-logging-request
- name: PostLoggingResponse
  property_count: 2
  slug: springtail-post-logging-response
jsonld:
- class_count: 5
  name: Springtail Context
  property_count: 9
  slug: springtail-context
layout: provider
modified: '2026-12-22'
name: Springtail
nav: Providers
network: true
overview: 'Springtail is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Database, Open Source, Cloud, Performance, and Developer Tools.


  The Springtail catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Springtail''s developer surface includes engineering blog, getting-started guide, documentation, and 14 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Springtail API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: springtail-rules
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 22.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.52
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Springtail Domain Security
  slug: springtail-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: springtail
tags:
- Database
- Open Source
- Cloud
- Performance
- Developer Tools
- Company
website: https://www.springtail.io
---
