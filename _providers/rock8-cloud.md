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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Rock8Cloud provides a REST API documented at https://docs.rock8.cloud/docs/api.md.
  name: Rock8Cloud API
  slug: rock8cloud-api
- description: 'Rock8Cloud API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Rock8Cloud API
  slug: rock8-cloud-api
artifact_total: 8
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rock8.cloud/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rock8.cloud/privacy
- group: commercial
  href: https://artifacts.apis.io/rock8-cloud/plans/rock8-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rock8-cloud-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rock8-cloud/rules/rock8-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/rock8-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/rock8-cloud/json-ld/rock8-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rock8-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/rock8-cloud/vocabulary/rock8-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rock8-cloud-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rock8-cloud/data-model/rock8-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rock8-cloud-data-model.yml
- group: operate
  href: https://artifacts.apis.io/rock8-cloud/changelog/rock8-cloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rock8-cloud-changelog.yml
- group: auth
  href: https://artifacts.apis.io/rock8-cloud/authentication/rock8-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rock8-cloud-authentication.yml
- group: design
  href: https://artifacts.apis.io/rock8-cloud/conformance/rock8-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rock8-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rock8-cloud/llms/rock8-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rock8-cloud-llms.txt
- group: other
  href: https://artifacts.apis.io/rock8-cloud/a2a/rock8-cloud-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rock8-cloud-a2a.yml
- group: agent
  href: https://artifacts.apis.io/rock8-cloud/well-known/rock8-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rock8-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/rock8-cloud/hosts/rock8-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rock8-cloud-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://rock8.cloud/platform/security
- group: company
  title: ''
  type: Newsroom
  url: https://rock8.cloud/media
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rock8-cloud
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rock8.cloud/developers
- group: auth
  href: https://artifacts.apis.io/rock8-cloud/security/rock8-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rock8-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rock8.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rock8.cloud/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rock8.cloud/
- group: commercial
  title: ''
  type: Pricing
  url: https://rock8.cloud/pricing
- group: company
  title: ''
  type: Blog
  url: https://rock8.cloud/blog
- group: operate
  title: ''
  type: Changelog
  url: https://rock8.cloud/changelog
- group: operate
  title: ''
  type: Support
  url: mailto:support@rock8.cloud
coverage:
  checked: '2026-11-23'
  detail: The developer docs only contain a placeholder markdown page without an OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://docs.rock8.cloud/docs/api.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Rock8Cloud is an AI‑native cloud platform that provides a software‑factory environment for teams to ship applications. It offers deployment, code review, agent sandbox, observability, pages, security, and workflow automation, all powered by AI assistants like Claude, ChatGPT, and Grok. Hosted in EU‑sovereign data centres with GDPR compliance, it supports both SaaS and on‑premise deployments for enterprises. The platform includes pricing plans, extensive documentation, and a public MCP server for integration.
image: https://rock8.cloud/meta-factory-wide.png
json_schemas:
- name: GetApiOrganizationResponse
  property_count: 4
  slug: rock8-cloud-get-api-organization-response
jsonld:
- class_count: 1
  name: Rock8 Cloud Context
  property_count: 4
  slug: rock8-cloud-context
layout: provider
modified: '2026-11-23'
name: Rock8Cloud
nav: Providers
network: true
overview: 'Rock8Cloud is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI-native, Cloud Platform, Deployment, and Code Review.


  The Rock8Cloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rock8Cloud''s developer surface includes changelog, authentication, documentation, API reference, pricing, engineering blog, support, and 19 more developer resources.'
plans:
- name: Rock8Cloud Plans Pricing
  plan_count: 3
  slug: rock8-cloud-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Rock8Cloud API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: rock8-cloud-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 39.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.2
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 19.7
    developer_ergonomics: 44.2
    discoverability: 76.8
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.2
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Rock8Cloud Authentication
  slug: rock8-cloud-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Rock8Cloud Domain Security
  slug: rock8-cloud-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rock8-cloud
tags:
- Company
- AI-native
- Cloud Platform
- Deployment
- Code Review
website: https://rock8.cloud/
---
