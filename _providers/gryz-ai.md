---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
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
    idempotency: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Gryz API as documented publicly: 17 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Gryz API
  slug: gryz-ai-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/gryz-ai/plans/gryz-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gryz-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gryz-ai/rules/gryz-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/gryz-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/gryz-ai/json-ld/gryz-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gryz-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/gryz-ai/vocabulary/gryz-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gryz-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gryz-ai/data-model/gryz-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gryz-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/gryz-ai/conventions/gryz-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gryz-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/gryz-ai/conventions/gryz-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gryz-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/gryz-ai/authentication/gryz-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gryz-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/gryz-ai/conformance/gryz-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gryz-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gryz-ai/llms/gryz-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gryz-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/gryz-ai/well-known/gryz-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gryz-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/gryz-ai/hosts/gryz-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gryz-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/gryz-ai/vendors/gryz-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gryz-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gryz.ai/terms/
- group: operate
  title: ''
  type: Support
  url: https://www.gryz.ai/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gryz.ai/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gryz.ai/pricing/
- group: start
  title: ''
  type: Login
  url: https://www.gryz.ai/login/?next=/my-docs/memory/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/grtwo-jcansler
- group: docs
  title: ''
  type: Documentation
  url: https://www.gryz.ai/docs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.gryz.ai/changelog/
- group: docs
  title: ''
  type: APIReference
  url: https://www.gryz.ai/docs/reference/document-types/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.gryz.ai/docs/mcp/setup
- group: auth
  href: https://artifacts.apis.io/gryz-ai/security/gryz-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gryz-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gryz.ai/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://www.gryz.ai/api/mcp
  - status: 200
    url: https://gryz.ai/
  reason: partner-login
  state: gated
created: '2026-11-10'
description: Gryz provides a shared context platform for AI agent teams, allowing agents to save decisions, read documentation, pick up tasks, and load skills in one place. The web app connects to Claude, ChatGPT, Cursor, Codex, and any MCP app, enabling teammates to collaborate seamlessly on AI-driven projects.
image: https://www.gryz.ai/opengraph-image?7a30b55df8ca2017
json_schemas:
- name: GetApiDocumentsSlugRevisionsResponse
  property_count: 4
  slug: gryz-ai-get-api-documents-slug-revisions-response
- name: PostApiDocumentsSlugAppendRequest
  property_count: 5
  slug: gryz-ai-post-api-documents-slug-append-request
- name: PostApiDocumentsSlugAppendResponse
  property_count: 7
  slug: gryz-ai-post-api-documents-slug-append-response
- name: PostApiDocumentsSlugEditRequest
  property_count: 5
  slug: gryz-ai-post-api-documents-slug-edit-request
- name: PostApiDocumentsSlugEditResponse
  property_count: 12
  slug: gryz-ai-post-api-documents-slug-edit-response
- name: PostApiMemoryRequest
  property_count: 5
  slug: gryz-ai-post-api-memory-request
jsonld:
- class_count: 18
  name: Gryz Ai Context
  property_count: 34
  slug: gryz-ai-context
layout: provider
modified: '2026-11-10'
name: Gryz
nav: Providers
network: true
overview: 'Gryz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Collaboration, Context, Memory, and Shared.


  The Gryz catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gryz''s developer surface includes authentication, support, pricing, documentation, changelog, API reference, getting-started guide, and 18 more developer resources.'
plans:
- name: Gryz Plans Pricing
  plan_count: 3
  slug: gryz-ai-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Gryz API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: gryz-ai-rules
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 39.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.92
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.9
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gryz-ai/gryz-ai-2026-12-08T213457.png
security:
- kind: authentication
  name: Gryz Authentication
  slug: gryz-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Gryz Domain Security
  slug: gryz-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: gryz-ai
tags:
- Artificial Intelligence
- Collaboration
- Context
- Memory
- Shared
website: https://gryz.ai/
---
