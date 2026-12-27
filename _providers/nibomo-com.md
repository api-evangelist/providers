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
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.nibomo.com
  baseurl_source: declared
  description: 'Nibomo API as documented publicly: 16 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Nibomo API
  slug: nibomo-com-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/nibomo-com/capabilities/nibomo-com-capability-edges.yml
  title: Nibomo Business Capability Map
  type: CapabilityMap
  url: capabilities/nibomo-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/nibomo-com/plans/nibomo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nibomo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nibomo-com/rules/nibomo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nibomo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nibomo-com/json-ld/nibomo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nibomo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nibomo-com/vocabulary/nibomo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nibomo-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nibomo-com/data-model/nibomo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nibomo-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/nibomo-com/conformance/nibomo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nibomo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nibomo-com/llms/nibomo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nibomo-com-llms.txt
- group: other
  href: https://artifacts.apis.io/nibomo-com/hosts/nibomo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nibomo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nibomo-com/vendors/nibomo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nibomo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nibomo.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://nibomo.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nibomo.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://nibomo.com/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://nibomo.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://nibomo.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://nibomo.com/docs/getting-started/
- group: auth
  href: https://artifacts.apis.io/nibomo-com/security/nibomo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nibomo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nibomo.com/
created: '2026-11-19'
description: Free, open-source flashcards with FSRS spaced repetition, AI-assisted card creation, offline study and sync, Home Screen widgets, and self-hosting. Nibomo provides a powerful spaced repetition system for learners, supporting multiple languages and customizable decks, all available for free and self-hosted.
image: https://nibomo.com/opengraph-image
json_schemas:
- name: PostApiAgentVerifyCodeRequest
  property_count: 3
  slug: nibomo-com-post-api-agent-verify-code-request
- name: PostV1AgentReviewsNextRequest
  property_count: 3
  slug: nibomo-com-post-v1-agent-reviews-next-request
- name: PostV1AgentReviewsNextResponse
  property_count: 2
  slug: nibomo-com-post-v1-agent-reviews-next-response
- name: PostV1AgentReviewsRevealRequest
  property_count: 2
  slug: nibomo-com-post-v1-agent-reviews-reveal-request
- name: PostV1AgentReviewsSubmitRequest
  property_count: 4
  slug: nibomo-com-post-v1-agent-reviews-submit-request
- name: PostV1AgentWorkspacesRequest
  property_count: 1
  slug: nibomo-com-post-v1-agent-workspaces-request
jsonld:
- class_count: 10
  name: Nibomo Com Context
  property_count: 16
  slug: nibomo-com-context
layout: provider
modified: '2026-11-19'
name: Nibomo
nav: Providers
network: true
overview: 'Nibomo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Productivity, Open Source, Flashcards, and Spaced Repetition.


  The Nibomo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nibomo''s developer surface includes support, pricing, documentation, engineering blog, getting-started guide, and 14 more developer resources.'
plans:
- name: Nibomo Plans Pricing
  plan_count: 2
  slug: nibomo-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Nibomo API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: nibomo-com-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 18.4
      score: 13.1
      weight: 0.15
    base: 31.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.29
  coverage:
    artifact_dirs: 20
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 28.1
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.3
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nibomo Domain Security
  slug: nibomo-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: nibomo-com
tags:
- Education
- Productivity
- Open Source
- Flashcards
- Spaced Repetition
website: https://nibomo.com/
---
