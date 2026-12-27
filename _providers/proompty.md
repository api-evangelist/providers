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
    agentic_access: derived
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Proompty Agentic Access
  operation_count: 14
  slug: proompty-agentic-access
  summary_line: 14 operations · 8 acting
api_count: 1
apis:
- baseURL: https://app.proompty.com/api/
  baseurl_source: declared
  description: The Chat API from Proompty — 1 operation(s) for chat.
  name: Proompty Chat API
  slug: proompty-chat-api
- baseURL: https://app.proompty.com/api/
  baseurl_source: declared
  description: The Documents API from Proompty — 2 operation(s) for documents.
  name: Proompty Documents API
  slug: proompty-documents-api
- baseURL: https://app.proompty.com/api/
  baseurl_source: declared
  description: The Me API from Proompty — 1 operation(s) for me.
  name: Proompty Me API
  slug: proompty-me-api
- baseURL: https://app.proompty.com/api/
  baseurl_source: declared
  description: The Prompt API from Proompty — 2 operation(s) for prompt.
  name: Proompty Prompt API
  slug: proompty-prompt-api
- baseURL: https://app.proompty.com/api/
  baseurl_source: declared
  description: The Prompts API from Proompty — 3 operation(s) for prompts.
  name: Proompty Prompts API
  slug: proompty-prompts-api
- baseURL: https://app.proompty.com/api/
  baseurl_source: declared
  description: The Topic API from Proompty — 6 operation(s) for topic.
  name: Proompty Topic API
  slug: proompty-topic-api
- baseURL: https://app.proompty.com/api/
  baseurl_source: declared
  description: The Topics API from Proompty — 7 operation(s) for topics.
  name: Proompty Topics API
  slug: proompty-topics-api
artifact_total: 22
collections:
- collection_type: open
  name: Proompty Chat API
  slug: open-proompty-chat-api
- collection_type: open
  name: Proompty Chat Documents API
  slug: open-proompty-documents-api
- collection_type: open
  name: Proompty Chat Me API
  slug: open-proompty-me-api
- collection_type: open
  name: Proompty Chat Prompt API
  slug: open-proompty-prompt-api
- collection_type: open
  name: Proompty Chat Prompts API
  slug: open-proompty-prompts-api
- collection_type: open
  name: Proompty Chat Topic API
  slug: open-proompty-topic-api
- collection_type: open
  name: Proompty Chat Topics API
  slug: open-proompty-topics-api
- collection_type: open
  name: Proompty Chat Uploads API
  slug: open-proompty-uploads-api
- collection_type: open
  name: Proompty Chat User API
  slug: open-proompty-user-api
common:
- group: commercial
  href: https://artifacts.apis.io/proompty/plans/proompty-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proompty-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/proompty/rate-limits/proompty-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/proompty-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/proompty/finops/proompty-finops.yml
  title: ''
  type: FinOps
  url: finops/proompty-finops.yml
- group: company
  title: ''
  type: Website
  url: https://proompty.com
- group: agent
  href: https://artifacts.apis.io/proompty/agentic-access/proompty-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/proompty-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/proompty/security/proompty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proompty-domain-security.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://app.proompty.com/docs/api
created: '2024-06-06'
description: Proompty is a web-based platform that offers customizable prompts and exercises to inspire creativity and productivity. Users can access a wide range of prompts, from writing exercises to drawing challenges, designed to spark new ideas and break through mental blocks.
finops:
- has_sources: false
  method: generated
  name: Proompty Finops
  primary_unit: request
  service_category: API
  slug: proompty-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/proompty.png
layout: provider
modified: '2026-09-16'
name: Proompty
nav: Providers
network: true
overview: 'Proompty publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Chat API, Documents API, Me API, and 4 more. Tagged areas include Artificial Intelligence and Prompts.


  The Proompty catalog on APIs.io includes 1 Spectral governance ruleset.


  Proompty''s developer surface includes getting-started guide and 6 more developer resources.'
plans:
- name: Proompty Plans Pricing
  plan_count: 3
  slug: proompty-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: Proompty Rate Limits
  slug: proompty-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Proompty API Rules
  rule_count: 49
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 2
  slug: proompty-rules
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.03
  coverage:
    artifact_dirs: 13
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.5
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 24.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/proompty/proompty-2026-06-20T192204.png
security:
- kind: domain-security
  name: Proompty Domain Security
  slug: proompty-domain-security
  summary_line: TLSv1.3
slug: proompty
tags:
- Artificial Intelligence
- Prompts
website: https://proompty.com
---
