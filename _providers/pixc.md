---
access_model:
  confidence: high
  label: Public
  onboarding: unknown
  pricing: unknown
  public: true
  source:
  - https://pixc.com/api/
  - https://pixc.com/photo-editing/
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Pixc Agentic Access
  operation_count: 16
  slug: pixc-agentic-access
  summary_line: 16 operations · 8 acting
api_count: 1
apis:
- description: 'REST API for automated product-photo optimization. Three resources — templates (the reusable photo standard: background, border, shadow, output file types and aspect sizes), orders (a batch of submitt'
  name: Pixc Public API
  slug: pixc-public-api
artifact_total: 16
asyncapis:
- description: ''
  name: Pixc Webhooks
  slug: pixc-webhooks
collections:
- collection_type: open
  name: Pixc Public API Orders
  slug: open-pixc-orders-api
- collection_type: open
  name: Pixc Public API Templates
  slug: open-pixc-templates-api
- collection_type: open
  name: Pixc Public API Webhooks
  slug: open-pixc-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/pixc/capabilities/pixc-capability-edges.yml
  title: Pixc Business Capability Map
  type: CapabilityMap
  url: capabilities/pixc-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pixc.com/api/
- group: docs
  title: ''
  type: Documentation
  url: https://pixc.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://dashboard.pixc.com/docs?url=https://dashboard.pixc.com/v1/schema
- group: start
  title: ''
  type: GettingStarted
  url: https://pixc.com/api/#getting-started
- group: company
  title: ''
  type: Website
  url: https://pixc.com
- group: company
  title: ''
  type: Blog
  url: https://pixc.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.pixc.com/en/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pixc2
- group: start
  title: ''
  type: SignUp
  url: https://pixc.com/dashboard/signup
- group: start
  title: ''
  type: Login
  url: https://pixc.com/dashboard/login
- group: commercial
  title: ''
  type: Pricing
  url: https://pixc.com/photo-editing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pixc.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pixc.com/legal/
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/pixc
- group: build
  href: https://artifacts.apis.io/pixc/packages/pixc-packages.yml
  title: ''
  type: Packages
  url: packages/pixc-packages.yml
- group: build
  href: https://artifacts.apis.io/pixc/packages/pixc-packages.yml
  title: ''
  type: SDKs
  url: packages/pixc-packages.yml
- group: auth
  href: https://artifacts.apis.io/pixc/authentication/pixc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pixc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pixc/scopes/pixc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pixc-scopes.yml
- group: design
  href: https://artifacts.apis.io/pixc/conventions/pixc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pixc-conventions.yml
- group: design
  href: https://artifacts.apis.io/pixc/errors/pixc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pixc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pixc/data-model/pixc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pixc-data-model.yml
- group: design
  href: https://artifacts.apis.io/pixc/asyncapi/pixc-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pixc-webhooks.yml
- group: start
  href: https://artifacts.apis.io/pixc/sandbox/pixc-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pixc-sandbox.yml
- group: design
  href: https://artifacts.apis.io/pixc/lifecycle/pixc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pixc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pixc/conformance/pixc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pixc-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/pixc/plans/pixc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pixc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pixc/rate-limits/pixc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pixc-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/pixc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/pixc/agentic-access/pixc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pixc-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/pixc/llms/pixc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pixc-llms.txt
- group: auth
  href: https://artifacts.apis.io/pixc/security/pixc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pixc-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/pixc/terms/pixc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pixc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pixc/privacy/pixc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pixc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pixc/eligibility/pixc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pixc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pixc/ai-preferences/pixc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pixc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pixc/data-license/pixc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pixc-data-license.yml
created: '2026-07-17'
description: Pixc is an ecommerce enablement company that builds Shopify apps automating the visual busywork of running an online store — product photo resizing and AI framing, background removal and retouching, AI-generated alt text for SEO, AI lifestyle imagery, and automated visual merchandising of collections. Founded in 2014 and backed by 500 Global, Pixc also runs a professional bulk product photo-editing service billed in prepaid image credits, and serves 32,000+ Shopify merchants. Pixc publishes a public REST API — the Pixc Public API at https://dashboard.pixc.com/v1 — that lets a store or marketplace automate the same photo optimization programmatically — define a reusable template encoding the photo standard, submit batches of image URLs as orders, register webhooks for completion, and collect the optimized results as image URLs or packaged downloads.
finops:
- has_sources: true
  method: derived
  name: Pixc Finops
  primary_unit: credit package
  service_category: ''
  slug: pixc-finops
  template: false
image: https://pixc.com/images/hero-illustration.png
layout: provider
modified: '2026-08-13'
name: Pixc
nav: Providers
network: true
overview: 'Pixc publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Company, Shopify, E-Commerce, Photo Editing, and Image Optimization.


  The Pixc catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Pixc''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, pricing, and 30 more developer resources.'
plans:
- name: Pixc Plans Pricing
  plan_count: 4
  slug: pixc-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Pixc Rate Limits
  slug: pixc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Pixc API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: pixc-rules
scopes:
- name: Pixc Scopes
  scope_count: 11
  slug: pixc-scopes
  summary_line: 11 scopes · implicit
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.67
  coverage:
    artifact_dirs: 40
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 54.5
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pixc/pixc-2026-08-17T081244.png
security:
- kind: authentication
  name: Pixc Authentication
  slug: pixc-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Pixc Domain Security
  slug: pixc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Manage Pixc photo-standard templates
  slug: pixc-manage-photo-templates
  url: https://artifacts.apis.io/pixc/skills/pixc-manage-photo-templates.md
- name: Optimize a batch of product photos with Pixc
  slug: pixc-optimize-product-photos
  url: https://artifacts.apis.io/pixc/skills/pixc-optimize-product-photos.md
- name: Receive Pixc order webhooks instead of polling
  slug: pixc-receive-order-webhooks
  url: https://artifacts.apis.io/pixc/skills/pixc-receive-order-webhooks.md
slug: pixc
tags:
- Company
- Shopify
- E-Commerce
- Photo Editing
- Image Optimization
- Image Processing
- Product Photography
- Background Removal
- SEO
- Automation
- Artificial Intelligence
- Webhook
- Digital Asset Management
website: https://pixc.com
---
