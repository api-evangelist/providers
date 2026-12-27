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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation for FootballGPT providing access to coaching tools via MCP and REST endpoints.
  name: FootballGPT API
  slug: footballgpt-api
- description: 'FootballGPT API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: FootballGPT API
  slug: footballgpt-co-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/footballgpt-co/plans/footballgpt-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/footballgpt-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/footballgpt-co/rules/footballgpt-co-rules.yml
  title: ''
  type: Spectral
  url: rules/footballgpt-co-rules.yml
- group: design
  href: https://artifacts.apis.io/footballgpt-co/json-ld/footballgpt-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/footballgpt-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/footballgpt-co/vocabulary/footballgpt-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/footballgpt-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/footballgpt-co/data-model/footballgpt-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/footballgpt-co-data-model.yml
- group: auth
  href: https://artifacts.apis.io/footballgpt-co/security/footballgpt-co-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/footballgpt-co-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/footballgpt-co/conformance/footballgpt-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/footballgpt-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/footballgpt-co/llms/footballgpt-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/footballgpt-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/footballgpt-co/well-known/footballgpt-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/footballgpt-co-security.txt
- group: agent
  href: https://artifacts.apis.io/footballgpt-co/well-known/footballgpt-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/footballgpt-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/footballgpt-co/hosts/footballgpt-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/footballgpt-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/footballgpt-co/vendors/footballgpt-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/footballgpt-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://footballgpt.co/terms
- group: operate
  title: ''
  type: Support
  url: https://footballgpt.co/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://footballgpt.co/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://footballgpt.co/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://footballgpt.co/data/press
- group: start
  title: ''
  type: Login
  url: https://footballgpt.co/auth/login
- group: docs
  title: ''
  type: Documentation
  url: https://footballgpt.co/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://footballgpt.co/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://footballgpt.co/fm/fm27/whats-new
- group: company
  title: ''
  type: Blog
  url: https://footballgpt.co/blog
- group: auth
  href: https://artifacts.apis.io/footballgpt-co/security/footballgpt-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/footballgpt-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/footballgpt-co/security/footballgpt-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/footballgpt-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://footballgpt.co/
created: '2026-11-08'
description: FootballGPT provides an AI-powered coaching system for football coaches and Football Manager players, offering session planning, training plans, match notes, and tactical tools for FM27 and FM26. Founded in 2025, it helps clubs and individual coaches improve performance with automated analysis and customizable AI assistance.
image: https://footballgpt.co/opengraph-image?f98aaad392010755
json_schemas:
- name: GetApiFmMetaFeedEmbedResponse
  property_count: 1
  slug: footballgpt-co-get-api-fm-meta-feed-embed-response
- name: GetApiFmMetaFeedResponse
  property_count: 8
  slug: footballgpt-co-get-api-fm-meta-feed-response
- name: GetApiV1AnimationsResponse
  property_count: 3
  slug: footballgpt-co-get-api-v1-animations-response
- name: PostApiV1AnimationsRequest
  property_count: 3
  slug: footballgpt-co-post-api-v1-animations-request
jsonld:
- class_count: 4
  name: Footballgpt Co Context
  property_count: 11
  slug: footballgpt-co-context
layout: provider
modified: '2026-11-08'
name: FootballGPT
nav: Providers
network: true
overview: 'FootballGPT is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Coaching, Session Planning, Football Manager Tools, Club Coaching, and Youth Coaching.


  The FootballGPT catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FootballGPT''s developer surface includes support, pricing, documentation, changelog, engineering blog, and 20 more developer resources.'
plans:
- name: FootballGPT Plans Pricing
  plan_count: 6
  slug: footballgpt-co-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: FootballGPT API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: footballgpt-co-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 38.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.04
  coverage:
    artifact_dirs: 19
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 24.6
    developer_ergonomics: 25.6
    discoverability: 76.8
    operational_transparency: 23.8
  previous_composite: 40.0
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
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/footballgpt-co/footballgpt-co-2026-12-08T210403.png
security:
- kind: domain-security
  name: FootballGPT Domain Security
  slug: footballgpt-co-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: FootballGPT Vulnerability Disclosure
  slug: footballgpt-co-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: footballgpt-co
tags:
- AI Coaching
- Session Planning
- Football Manager Tools
- Club Coaching
- Youth Coaching
website: https://footballgpt.co/
---
