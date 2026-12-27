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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for managing Landbot resources including channels, customers, customer fields, message hooks, webhooks, and WhatsApp templates. Token-based authentication using an agent token from account se
  name: Landbot Platform API
  slug: landbot-platform-api
- description: API for embedding and interacting with Landbot chat sessions programmatically, enabling developers to drive conversational flows from custom applications.
  name: Landbot APIchat
  slug: landbot-apichat
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/landbot/security/landbot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/landbot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://landbot.io/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.landbot.io/api-reference/platform
- group: company
  title: ''
  type: Blog
  url: https://landbot.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://landbot.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.landbot.io/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/landbot-io
- group: other
  title: ''
  type: X
  url: https://twitter.com/landbot_io
- group: commercial
  href: https://artifacts.apis.io/landbot/plans/landbot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/landbot-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/landbot/rate-limits/landbot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/landbot-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/landbot/finops/landbot-finops.yml
  title: ''
  type: FinOps
  url: finops/landbot-finops.yml
- group: company
  href: https://artifacts.apis.io/landbot/blogs/blogs.json
  title: ''
  type: BlogPosts
  url: blogs/blogs.json
- group: design
  href: https://artifacts.apis.io/landbot/json-ld/landbot-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/landbot-context.jsonld
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://landbot.io/.well-known/agent-skills/index.json
created: 2026-06-12
description: Landbot is a no-code conversational AI platform that enables businesses to build, deploy, and manage chatbots across web, WhatsApp, and messenger channels without requiring programming skills. The platform provides a REST API at api.landbot.io/v1 for programmatic control of channels, customers, customer fields, message hooks, and webhooks. Developers can use token-based authentication to integrate Landbot bots into external systems and retrieve conversation data in real time. Landbot also offers an APIchat interface for embedding chat interactions directly into custom applications. The platform supports webhooks for event-driven automation and provides SDKs and code samples for Shell, Ruby, Node.js, PHP, and Python.
finops:
- has_sources: false
  method: generated
  name: Landbot Finops
  primary_unit: ''
  service_category: ''
  slug: landbot-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/landbot.png
jsonld:
- class_count: 11
  name: Landbot Context
  property_count: 7
  slug: landbot-context
layout: provider
modified: '2026-06-12'
name: Landbot
nav: Providers
network: true
overview: 'Landbot is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Platform API, and 1 more. Tagged areas include Chatbots, Conversational AI, No-Code, WhatsApp, and Webhook.


  The Landbot catalog on APIs.io includes 1 JSON-LD context.


  Landbot''s developer surface includes documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Landbot Plans Pricing
  plan_count: 6
  slug: landbot-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Landbot Rate Limits
  slug: landbot-rate-limits
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 17.9
      score: 9.1
      weight: 0.15
    base: 26.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.74
  coverage:
    artifact_dirs: 10
    catalog_earned: 48.0
    catalog_earned_first_party: 0.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 41.3
    developer_ergonomics: 17.9
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 24.7
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/landbot/landbot-2026-06-20T184258.png
security:
- kind: domain-security
  name: Landbot Domain Security
  slug: landbot-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: landbot
tags:
- Chatbots
- Conversational AI
- No-Code
- WhatsApp
- Webhook
- Messaging
- Automation
website: https://landbot.io/
---
