---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    consent_identity: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.labrica.pro
  baseurl_source: declared
  description: 'LABRICA API as documented publicly: 25 operations. Contract generated from the documentation by API Evangelist (2026-11-14); not the provider''s own document.'
  name: LABRICA API
  slug: labrica-pro-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/labrica-pro/plans/labrica-pro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/labrica-pro-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/labrica-pro/rules/labrica-pro-rules.yml
  title: ''
  type: Spectral
  url: rules/labrica-pro-rules.yml
- group: design
  href: https://artifacts.apis.io/labrica-pro/json-ld/labrica-pro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/labrica-pro-context.jsonld
- group: design
  href: https://artifacts.apis.io/labrica-pro/vocabulary/labrica-pro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/labrica-pro-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/labrica-pro/data-model/labrica-pro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/labrica-pro-data-model.yml
- group: design
  href: https://artifacts.apis.io/labrica-pro/conformance/labrica-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/labrica-pro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/labrica-pro/llms/labrica-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/labrica-pro-llms.txt
- group: agent
  href: https://artifacts.apis.io/labrica-pro/well-known/labrica-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/labrica-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/labrica-pro/hosts/labrica-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/labrica-pro-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://labrica.pro/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://labrica.pro/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://labrica.pro/en/articles/social-media-bio
- group: auth
  href: https://artifacts.apis.io/labrica-pro/security/labrica-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/labrica-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://labrica.pro/
- group: docs
  title: ''
  type: Documentation
  url: https://labrica.pro/about
- group: commercial
  title: ''
  type: Pricing
  url: https://labrica.pro/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.labrica.pro/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.labrica.pro/privacy
- group: operate
  title: ''
  type: Support
  url: https://t.me/labrica_support_bot
- group: company
  title: ''
  type: Blog
  url: https://labrica.pro/articles
created: '2026-11-14'
description: LABRICA is an AI‑studio for social‑media teams, offering automated post creation, image and video generation, content planning, and auto‑posting across Telegram, VK, MAX and other networks. It includes brand‑scan, team collaboration, analytics, and various pricing tiers for businesses.
image: https://labrica.pro/articles-assets/og-labrica.png
json_schemas:
- name: PostApiV1PostsRequest
  property_count: 3
  slug: labrica-pro-post-api-v1-posts-request
- name: PostApiV1WebhooksRequest
  property_count: 2
  slug: labrica-pro-post-api-v1-webhooks-request
- name: PostApiV1WebhooksResponse
  property_count: 1
  slug: labrica-pro-post-api-v1-webhooks-response
jsonld:
- class_count: 3
  name: Labrica Pro Context
  property_count: 6
  slug: labrica-pro-context
layout: provider
modified: '2026-11-14'
name: LABRICA
nav: Providers
network: true
overview: 'LABRICA is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Social Media, Automation, Content Generation, and Marketing.


  The LABRICA catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LABRICA''s developer surface includes getting-started guide, documentation, pricing, support, engineering blog, and 15 more developer resources.'
plans:
- name: LABRICA Plans Pricing
  plan_count: 5
  slug: labrica-pro-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: LABRICA API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: labrica-pro-rules
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 30.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.83
  coverage:
    artifact_dirs: 18
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 29.8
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
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/labrica-pro/labrica-pro-2026-12-08T223807.png
security:
- kind: domain-security
  name: LABRICA Domain Security
  slug: labrica-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: labrica-pro
tags:
- Artificial Intelligence
- Social Media
- Automation
- Content Generation
- Marketing
website: https://labrica.pro/
---
