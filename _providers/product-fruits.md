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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Product Fruits Agentic Access
  operation_count: 16
  slug: product-fruits-agentic-access
  summary_line: 16 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.productfruits.com
  baseurl_source: declared
  description: Custom event tracking
  name: Product Fruits Events API
  slug: product-fruits-events-api
- baseURL: https://api.productfruits.com
  baseurl_source: declared
  description: User feedback submission
  name: Product Fruits Feedback API
  slug: product-fruits-feedback-api
- baseURL: https://api.productfruits.com
  baseurl_source: declared
  description: Knowledge base article and category management
  name: Product Fruits Knowledge Base API
  slug: product-fruits-knowledge-base-api
- baseURL: https://api.productfruits.com
  baseurl_source: declared
  description: User identification and management
  name: Product Fruits Users API
  slug: product-fruits-users-api
artifact_total: 27
collections:
- collection_type: open
  name: Product Fruits REST Events API
  slug: open-product-fruits-events-api
- collection_type: open
  name: Product Fruits REST Events Feedback API
  slug: open-product-fruits-feedback-api
- collection_type: open
  name: Product Fruits REST Events Knowledge Base API
  slug: open-product-fruits-knowledge-base-api
- collection_type: open
  name: Product Fruits REST Events Users API
  slug: open-product-fruits-users-api
common:
- group: other
  href: https://artifacts.apis.io/product-fruits/capabilities/product-fruits-capability-edges.yml
  title: Product Fruits Business Capability Map
  type: CapabilityMap
  url: capabilities/product-fruits-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/product-fruits/agentic-access/product-fruits-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/product-fruits-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/product-fruits/security/product-fruits-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/product-fruits-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/product-fruits/authentication/product-fruits-authentication.yml
  title: ''
  type: Authentication
  url: authentication/product-fruits-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://productfruits.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.productfruits.com
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/product-fruits
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/product-fruits
- group: company
  title: ''
  type: Blog
  url: https://productfruits.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://productfruits.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.productfruits.com
- group: other
  title: ''
  type: X
  url: https://x.com/productfruits
- group: commercial
  href: https://artifacts.apis.io/product-fruits/plans/product-fruits-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/product-fruits-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/product-fruits/rate-limits/product-fruits-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/product-fruits-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/product-fruits/finops/product-fruits-finops.yml
  title: ''
  type: FinOps
  url: finops/product-fruits-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/product-fruits/skills-product-fruits
created: '2026-06-13'
description: Product Fruits is an AI-powered product adoption platform that enables SaaS teams to build in-app onboarding tours, checklists, tooltips, announcements, NPS surveys, and user segmentation without requiring developer resources. The platform offers a REST API and JavaScript API for programmatic control of onboarding flows, user identification, event tracking, knowledge base management, and feedback collection.
examples:
- key_count: 3
  name: Create Feedback
  slug: create-feedback
- key_count: 2
  name: Feedback Webhook Payload
  slug: feedback-webhook-payload
- key_count: 1
  name: Identify User
  slug: identify-user
- key_count: 1
  name: Import Articles
  slug: import-articles
- key_count: 2
  name: Survey Webhook Payload
  slug: survey-webhook-payload
- key_count: 2
  name: Track Event
  slug: track-event
finops:
- has_sources: false
  method: generated
  name: Product Fruits Finops
  primary_unit: ''
  service_category: ''
  slug: product-fruits-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/product-fruits.png
json_schemas:
- name: Feedback Webhook Payload
  property_count: 2
  slug: feedback-webhook-payload
- name: Identify User Request
  property_count: 1
  slug: identify-user-request
- name: Import Articles Request
  property_count: 1
  slug: import-articles-request
- name: Survey Webhook Payload
  property_count: 2
  slug: survey-webhook-payload
- name: Track Event Request
  property_count: 2
  slug: track-event-request
jsonld:
- class_count: 0
  name: Product Fruits Context
  property_count: 0
  slug: product-fruits
layout: provider
modified: '2026-06-13'
name: Product Fruits
nav: Providers
network: true
overview: 'Product Fruits publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Events API, Feedback API, Knowledge Base API, and 1 more. Tagged areas include Product Adoption, User Onboarding, In-App Guidance, Checklists, and NPS Surveys.


  The Product Fruits catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Product Fruits'' developer surface includes authentication, documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Product Fruits Plans Pricing
  plan_count: 4
  slug: product-fruits-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Product Fruits Rate Limits
  slug: product-fruits-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Product Fruits — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: product-fruits-jsonschema-spectral-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 34.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.84
  coverage:
    artifact_dirs: 21
    catalog_earned: 48.3
    catalog_earned_first_party: 0.0
    catalog_gap: 66.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 63.8
    developer_ergonomics: 29.5
    discoverability: 66.1
    operational_transparency: 16.7
  previous_composite: 36.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/product-fruits/product-fruits-2026-06-20T192135.png
security:
- kind: authentication
  name: Product Fruits Authentication
  slug: product-fruits-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Product Fruits Domain Security
  slug: product-fruits-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: product-fruits
tags:
- Product Adoption
- User Onboarding
- In-App Guidance
- Checklists
- NPS Surveys
- Announcements
- User Segmentation
- Software-as-a-Service
website: https://productfruits.com
---
