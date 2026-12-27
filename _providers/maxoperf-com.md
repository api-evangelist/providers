---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.9
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: API reference for MaxoPerf performance testing platform
  name: MaxoPerf API
  slug: maxoperf-api
- baseURL: https://demo.maxoperf.com
  baseurl_source: declared
  description: 'MaxoPerf Overview API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MaxoPerf Overview API
  slug: academy-api
- baseURL: https://demo.maxoperf.com
  baseurl_source: declared
  description: 'MaxoPerf core API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MaxoPerf core API
  slug: core-api
- baseURL: https://demo.maxoperf.com
  baseurl_source: declared
  description: 'MaxoPerf Overview API as documented publicly: 13 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MaxoPerf Overview API
  slug: dependencies-api
- baseURL: https://demo.maxoperf.com
  baseurl_source: declared
  description: 'MaxoPerf how to API as documented publicly: 20 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MaxoPerf how to API
  slug: how-to-api
artifact_total: 17
common:
- group: commercial
  href: https://artifacts.apis.io/maxoperf-com/plans/maxoperf-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maxoperf-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/maxoperf-com/rules/maxoperf-com-rules.yml
  title: ''
  type: Spectral
  url: rules/maxoperf-com-rules.yml
- group: design
  href: https://artifacts.apis.io/maxoperf-com/json-ld/maxoperf-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/maxoperf-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/maxoperf-com/vocabulary/maxoperf-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/maxoperf-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/maxoperf-com/data-model/maxoperf-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/maxoperf-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/maxoperf-com/changelog/maxoperf-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/maxoperf-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/maxoperf-com/authentication/maxoperf-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maxoperf-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/maxoperf-com/conformance/maxoperf-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/maxoperf-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/maxoperf-com/llms/maxoperf-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maxoperf-com-llms.txt
- group: other
  href: https://artifacts.apis.io/maxoperf-com/hosts/maxoperf-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maxoperf-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://maxoperf.com/security/
- group: operate
  title: ''
  type: ChangeLog
  url: https://maxoperf.com/docs/release-notes/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MaxoPerf
- group: auth
  href: https://artifacts.apis.io/maxoperf-com/security/maxoperf-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maxoperf-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maxoperf.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://maxoperf.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://maxoperf.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://maxoperf.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://maxoperf.com/docs/how-to/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://maxoperf.com/support/
- group: company
  title: ''
  type: Blog
  url: https://maxoperf.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://maxoperf.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maxoperf.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maxoperf.com/legal/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.maxoperf.com
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/maxoperf/agent-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/maxoperf/mcp
coverage:
  checked: '2026-11-18'
  detail: API reference page provides documentation but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://maxoperf.com/docs/reference/api-reference/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MaxoPerf provides a cloud-based performance testing platform that offers load testing, browser-based testing, and real-time analytics. It enables developers and teams to simulate traffic, measure response times, and identify bottlenecks across web applications, APIs, and mobile apps. The service includes a free tier, pay-as-you-go pricing, and integrations with CI/CD pipelines, supporting a wide range of testing scenarios for enterprises and startups alike.
image: https://maxoperf.com/og-default.svg
json_schemas:
- name: GetItemsIdResponse
  property_count: 3
  slug: maxoperf-com-get-items-id-response
- name: GetV1RunsRunidDependenciesResponse
  property_count: 1
  slug: maxoperf-com-get-v1-runs-runid-dependencies-response
- name: GetV1RunsRunidResponse
  property_count: 3
  slug: maxoperf-com-get-v1-runs-runid-response
- name: PostItemsRequest
  property_count: 2
  slug: maxoperf-com-post-items-request
- name: PostItemsResponse
  property_count: 1
  slug: maxoperf-com-post-items-response
- name: PostV1FleetsResponse
  property_count: 7
  slug: maxoperf-com-post-v1-fleets-response
- name: PutItemsIdRequest
  property_count: 2
  slug: maxoperf-com-put-items-id-request
jsonld:
- class_count: 7
  name: Maxoperf Com Context
  property_count: 13
  slug: maxoperf-com-context
layout: provider
modified: '2026-11-18'
name: MaxoPerf
nav: Providers
network: true
overview: 'MaxoPerf is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Overview API, core API, and 3 more. Tagged areas include Company, Performance Testing, Load Testing, and Cloud.


  The MaxoPerf catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MaxoPerf''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 20 more developer resources.'
plans:
- name: MaxoPerf Plans Pricing
  plan_count: 4
  slug: maxoperf-com-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: MaxoPerf API Rules
  rule_count: 45
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 4
  slug: maxoperf-com-rules
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 44.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.38
  coverage:
    artifact_dirs: 22
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.3
    developer_ergonomics: 62.1
    discoverability: 60.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maxoperf-com/maxoperf-com-2026-12-08T230355.png
security:
- kind: authentication
  name: MaxoPerf Authentication
  slug: maxoperf-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MaxoPerf Domain Security
  slug: maxoperf-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: maxoperf-com
tags:
- Company
- Performance Testing
- Load Testing
- Cloud
website: https://maxoperf.com/
---
