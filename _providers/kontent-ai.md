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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Kontent AI Agentic Access
  operation_count: 5
  slug: kontent-ai-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: Read-only REST API for retrieving published content and previewing the latest content from a Kontent.ai environment.
  name: Kontent.ai Delivery REST API
  slug: delivery-api
- description: GraphQL API providing the same content delivery capabilities as the Delivery REST API with GraphQL query semantics.
  name: Kontent.ai Delivery GraphQL API
  slug: delivery-graphql-api
- description: API for transforming and optimizing images served via the Delivery API, including resizing, cropping, and format conversion.
  name: Kontent.ai Image Transformation API
  slug: image-transformation-api
- description: REST API for managing content, content models, taxonomy, assets, and environment settings programmatically.
  name: Kontent.ai Management API v2
  slug: management-api-v2
- description: Read-only REST API for checking recent content item changes and keeping consuming applications synchronized with content updates.
  name: Kontent.ai Sync API v2
  slug: sync-api
- description: REST API for managing users, projects, and environments within a Kontent.ai subscription.
  name: Kontent.ai Subscription API
  slug: subscription-api
- baseURL: https://deliver.kontent.ai
  baseurl_source: spec
  description: The Assets API from Kontent AI — 1 operation(s) for assets.
  name: Kontent AI Assets API
  slug: kontent-ai-assets-api
- baseURL: https://deliver.kontent.ai
  baseurl_source: spec
  description: The Items API from Kontent AI — 3 operation(s) for items.
  name: Kontent AI Items API
  slug: kontent-ai-items-api
- baseURL: https://deliver.kontent.ai
  baseurl_source: spec
  description: The Items Feed API from Kontent AI — 1 operation(s) for items feed.
  name: Kontent AI Items Feed API
  slug: kontent-ai-items-feed-api
artifact_total: 22
collections:
- collection_type: open
  name: Kontent.ai Delivery Assets API
  slug: open-kontent-ai-assets-api
- collection_type: open
  name: Kontent.ai Delivery Assets Items API
  slug: open-kontent-ai-items-api
- collection_type: open
  name: Kontent.ai Delivery Assets Items Feed API
  slug: open-kontent-ai-items-feed-api
- collection_type: open
  name: Kontent.ai Delivery API
  slug: open-kontent-ai
common:
- group: commercial
  href: https://artifacts.apis.io/kontent-ai/plans/kontent-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kontent-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kontent-ai/rate-limits/kontent-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kontent-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kontent-ai/finops/kontent-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/kontent-ai-finops.yml
- group: agent
  href: https://artifacts.apis.io/kontent-ai/agentic-access/kontent-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kontent-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kontent-ai/security/kontent-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kontent-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kontent-ai/security/kontent-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kontent-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kontent-ai/authentication/kontent-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kontent-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kontent-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kontentai
- group: company
  title: ''
  type: Website
  url: https://kontent.ai
- group: docs
  title: ''
  type: Documentation
  url: https://kontent.ai/learn/docs
- group: docs
  title: ''
  type: APIReference
  url: https://kontent.ai/learn/docs/apis
- group: agent
  title: ''
  type: LlmsText
  url: https://kontent.ai/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://kontentai.com/rss
created: '2025-01-08'
description: Kontent.ai is a headless content management system providing REST and GraphQL APIs for delivering, managing, and synchronizing content across digital channels, plus image transformation and subscription management.
finops:
- has_sources: false
  method: generated
  name: Kontent AI Finops
  primary_unit: request
  service_category: API
  slug: kontent-ai-finops
  template: true
graphqls:
- description: GraphQL API providing the same content delivery capabilities as the Delivery REST API with GraphQL query semantics.
  name: Kontent AI GraphQL API
  slug: kontent-ai-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kontent-ai.png
layout: provider
modified: '2026-04-28'
name: Kontent AI
nav: Providers
network: true
overview: 'Kontent AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Assets API, Items API, Items Feed API, and 6 more. Tagged areas include CMS, Content, GraphQL, Headless CMS, and Content Management.


  The Kontent AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Kontent AI''s developer surface includes authentication, documentation, API reference, engineering blog, and 10 more developer resources.'
plans:
- name: Kontent AI Plans Pricing
  plan_count: 3
  slug: kontent-ai-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Kontent AI Rate Limits
  slug: kontent-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Kontent AI API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: kontent-ai-rules
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 15.1
      score: 21.1
      weight: 0.15
    base: 30.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.74
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 50.7
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 21.4
  previous_composite: 31.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/kontent-ai/kontent-ai-2026-06-20T184133.png
security:
- kind: authentication
  name: Kontent AI Authentication
  slug: kontent-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kontent AI Domain Security
  slug: kontent-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Kontent AI Vulnerability Disclosure
  slug: kontent-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kontent-ai
tags:
- CMS
- Content
- GraphQL
- Headless CMS
- Content Management
website: https://kontent.ai
---
