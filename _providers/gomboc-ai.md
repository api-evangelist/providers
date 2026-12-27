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
  score: 15.9
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: API reference for Gomboc AI, documented at the company website.
  name: Gomboc AI API
  slug: gomboc-ai-api
- baseURL: https://rules.app.gomboc.ai
  baseurl_source: declared
  description: Gomboc AI core API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-02); not the provider's own document.
  name: Gomboc AI core API
  slug: core-api
- baseURL: https://rules.app.gomboc.ai
  baseurl_source: declared
  description: Gomboc AI orl API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-02); not the provider's own document.
  name: Gomboc AI orl API
  slug: orl-api
- baseURL: https://rules.app.gomboc.ai
  baseurl_source: declared
  description: Gomboc AI policy management API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-02); not the provider's own document.
  name: Gomboc AI policy management API
  slug: policy-management-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/gomboc-ai/capabilities/gomboc-ai-capability-edges.yml
  title: Gomboc AI Business Capability Map
  type: CapabilityMap
  url: capabilities/gomboc-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/gomboc-ai/plans/gomboc-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gomboc-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gomboc-ai/rules/gomboc-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/gomboc-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/gomboc-ai/json-ld/gomboc-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gomboc-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/gomboc-ai/vocabulary/gomboc-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gomboc-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gomboc-ai/data-model/gomboc-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gomboc-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/gomboc-ai/changelog/gomboc-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gomboc-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/gomboc-ai/conformance/gomboc-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gomboc-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/gomboc-ai/hosts/gomboc-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gomboc-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/gomboc-ai/vendors/gomboc-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gomboc-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.gomboc.ai/security/index.html
- group: company
  title: ''
  type: Newsroom
  url: https://www.gomboc.ai/press/index.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.gomboc.ai/docs/changelog/index.html
- group: company
  title: ''
  type: Blog
  url: https://www.gomboc.ai/blog/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.gomboc.ai/docs/getting-started-ce/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gomboc.ai/
- group: auth
  href: https://artifacts.apis.io/gomboc-ai/security/gomboc-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gomboc-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gomboc.ai/
coverage:
  checked: '2026-12-02'
  detail: Documentation is publicly available but no machine‑readable OpenAPI, GraphQL, AsyncAPI, or other contract is published.
  evidence:
  - status: 200
    url: https://www.gomboc.ai/docs/index.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Gomboc AI offers an AI Code Security Assistant (ACSA) that automates remediation of infrastructure‑as‑code (IaC) misconfigurations. The service integrates with existing scanners and development workflows to deliver deterministic, production‑ready code fixes for security and platform engineering teams. It creates reusable remediation policies that can be applied across repositories and pipelines at near‑zero token cost.
json_schemas:
- name: GetApiV1ClassificationsSearchResponse
  property_count: 2
  slug: gomboc-ai-get-api-v1-classifications-search-response
- name: GetApiV1RulesSearchResponse
  property_count: 2
  slug: gomboc-ai-get-api-v1-rules-search-response
- name: PostApiV1ChannelsBatchCreateRequest
  property_count: 2
  slug: gomboc-ai-post-api-v1-channels-batch-create-request
- name: PostApiV1ChannelsBatchUpsertRequest
  property_count: 1
  slug: gomboc-ai-post-api-v1-channels-batch-upsert-request
- name: PostApiV1ChannelsCreateRequest
  property_count: 4
  slug: gomboc-ai-post-api-v1-channels-create-request
- name: PostApiV1ClassificationsCreateRequest
  property_count: 5
  slug: gomboc-ai-post-api-v1-classifications-create-request
- name: PostApiV1RulesCreateRequest
  property_count: 12
  slug: gomboc-ai-post-api-v1-rules-create-request
- name: PostGraphqlRequest
  property_count: 2
  slug: gomboc-ai-post-graphql-request
- name: PutApiV1ChannelsUpdateRequest
  property_count: 4
  slug: gomboc-ai-put-api-v1-channels-update-request
- name: PutApiV1ClassificationsUpdateRequest
  property_count: 5
  slug: gomboc-ai-put-api-v1-classifications-update-request
- name: PutApiV1RulesUpdateRequest
  property_count: 12
  slug: gomboc-ai-put-api-v1-rules-update-request
jsonld:
- class_count: 21
  name: Gomboc Ai Context
  property_count: 22
  slug: gomboc-ai-context
layout: provider
modified: '2026-12-02'
name: Gomboc AI
nav: Providers
network: true
overview: 'Gomboc AI is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including core API, orl API, policy management API, and 1 more. Tagged areas include AI Code Security, IaC Remediation, Platform Engineering, Security Teams, and DevOps.


  The Gomboc AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gomboc AI''s developer surface includes changelog, engineering blog, getting-started guide, documentation, and 14 more developer resources.'
plans:
- name: Gomboc AI Plans Pricing
  plan_count: 2
  slug: gomboc-ai-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Gomboc AI API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 2
  slug: gomboc-ai-rules
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 27.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.52
  coverage:
    artifact_dirs: 21
    catalog_earned: 66.8
    catalog_earned_first_party: 8.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 23.3
    discoverability: 60.7
    operational_transparency: 23.8
  previous_composite: 26.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gomboc-ai/gomboc-ai-2026-12-08T212831.png
security:
- kind: domain-security
  name: Gomboc AI Domain Security
  slug: gomboc-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gomboc-ai
tags:
- AI Code Security
- IaC Remediation
- Platform Engineering
- Security Teams
- DevOps
- Cloud Security
website: https://www.gomboc.ai/
---
