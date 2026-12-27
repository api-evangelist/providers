---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Picsha AI provides an AI‑powered media engine with image analysis, labeling, moderation and generative transformations.
  name: Picsha AI
  slug: picsha-ai
- baseURL: https://api.picsha.ai/v1
  baseurl_source: declared
  description: 'Picsha AI API as documented publicly: 50 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: Picsha AI API
  slug: picsha-ai-api
artifact_total: 14
asyncapis:
- description: ''
  name: Picsha Ai Webhooks
  slug: picsha-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/picsha-ai/capabilities/picsha-ai-capability-edges.yml
  title: Picsha AI Business Capability Map
  type: CapabilityMap
  url: capabilities/picsha-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/picsha-ai/plans/picsha-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/picsha-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/picsha-ai/rules/picsha-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/picsha-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/picsha-ai/json-ld/picsha-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/picsha-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/picsha-ai/vocabulary/picsha-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/picsha-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/picsha-ai/asyncapi/picsha-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/picsha-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/picsha-ai/data-model/picsha-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/picsha-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/picsha-ai/cli/picsha-ai-cli.yml
  title: ''
  type: CLI
  url: cli/picsha-ai-cli.yml
- group: auth
  href: https://artifacts.apis.io/picsha-ai/authentication/picsha-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/picsha-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/picsha-ai/conformance/picsha-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/picsha-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/picsha-ai/well-known/picsha-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/picsha-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/picsha-ai/hosts/picsha-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/picsha-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/picsha-ai/vendors/picsha-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/picsha-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/picsha-ai/security/picsha-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/picsha-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.picsha.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.picsha.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.picsha.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.picsha.ai/docs/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/picsha-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.picsha.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.picsha.ai/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.picsha.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.picsha.ai/terms
created: '2026-11-20'
description: Picsha AI provides a comprehensive AI‑powered media engine that ingests, stores, and serves rich media assets. It offers hardware‑accelerated encoding, generative editing, semantic tagging, AI summarization, and vector search via a flat REST API and native Model Context Protocol (MCP) for autonomous agents. The platform includes built‑in webhooks, secure asset delivery, and SDKs for React, Node, and Python, targeting developers building AI‑enhanced applications and agents.
json_schemas:
- name: GetAssetsIdResponse
  property_count: 9
  slug: picsha-ai-get-assets-id-response
- name: PostAssetsGenerateRequest
  property_count: 3
  slug: picsha-ai-post-assets-generate-request
- name: PostAssetsRequest
  property_count: 6
  slug: picsha-ai-post-assets-request
- name: PostSearchRequest
  property_count: 12
  slug: picsha-ai-post-search-request
- name: PostSearchResponse
  property_count: 4
  slug: picsha-ai-post-search-response
- name: PostUploadSignRequest
  property_count: 5
  slug: picsha-ai-post-upload-sign-request
jsonld:
- class_count: 59
  name: Picsha Ai Context
  property_count: 79
  slug: picsha-ai-context
layout: provider
modified: '2026-11-20'
name: Picsha AI
nav: Providers
network: true
overview: 'Picsha AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Media, Platform, REST API, and MCP.


  The Picsha AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Picsha AI''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 16 more developer resources.'
plans:
- name: Picsha AI Plans Pricing
  plan_count: 1
  slug: picsha-ai-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Picsha AI API Rules
  rule_count: 42
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 5
  slug: picsha-ai-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 39.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.49
  coverage:
    artifact_dirs: 21
    catalog_earned: 63.8
    catalog_earned_first_party: 8.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 48.8
    discoverability: 53.6
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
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
security:
- kind: authentication
  name: Picsha AI Authentication
  slug: picsha-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Picsha AI Domain Security
  slug: picsha-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: picsha-ai
tags:
- Artificial Intelligence
- Media
- Platform
- REST API
- MCP
website: https://www.picsha.ai/
---
