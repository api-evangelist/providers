---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A REST API for ecommerce teams that sends product information to Hypotenuse AI and retrieves generated product descriptions for product detail pages. API keys are issued on request ("Request an API ke
  name: Hypotenuse AI API
  slug: hypotenuse-ai-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/hypotenuse-ai/plans/hypotenuse-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hypotenuse-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/hypotenuse-ai/authentication/hypotenuse-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hypotenuse-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/hypotenuse-ai/conformance/hypotenuse-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hypotenuse-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/hypotenuse-ai/hosts/hypotenuse-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hypotenuse-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/hypotenuse-ai/integrations/hypotenuse-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hypotenuse-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hypotenuse-ai/vendors/hypotenuse-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hypotenuse-ai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.hypotenuse.ai/
- group: auth
  href: https://artifacts.apis.io/hypotenuse-ai/security/hypotenuse-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hypotenuse-ai-domain-security.yml
- group: other
  title: ''
  type: APIOverview
  url: https://www.hypotenuse.ai/integration/api
- group: build
  title: ''
  type: Integrations
  url: https://www.hypotenuse.ai/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hypotenuse.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.hypotenuse.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://support.hypotenuse.ai/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.hypotenuse.ai/contact-us-api
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.hypotenuse.ai/
- group: company
  title: ''
  type: Careers
  url: https://careers.hypotenuse.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hypotenuse.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hypotenuse.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hypotenuse-ai/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/hypotenuseai
created: '2026-12-16'
description: Hypotenuse AI is a Y Combinator-backed company building an AI-first Product Experience Management (PXM) platform for ecommerce teams. Its platform enriches and governs product information, fills missing attributes, tags and categorizes catalogs, generates on-brand product descriptions and SEO content, translates listings, and edits catalog imagery. It also advertises a REST API for sending product information and retrieving generated product descriptions, with API keys available on request rather than through public documentation.
image: https://cdn.prod.website-files.com/5f23b456c81e6bebb921e9cb/68faf34db5cab4f4e99b0353_hypotenuseai-opengraph%20(1).webp
layout: provider
modified: '2026-12-16'
name: Hypotenuse AI
nav: Providers
network: true
overview: 'Hypotenuse AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, E-Commerce, Product Information Management, and Product Content.


  Hypotenuse AI''s developer surface includes authentication, pricing, engineering blog, support, and 16 more developer resources.'
plans:
- name: Hypotenuse AI Plans Pricing
  plan_count: 2
  slug: hypotenuse-ai-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Hypotenuse AI Rate Limits
  slug: hypotenuse-ai-rate-limits
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    base: 19.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.99
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.1
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Hypotenuse AI Authentication
  slug: hypotenuse-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hypotenuse AI Domain Security
  slug: hypotenuse-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hypotenuse-ai
tags:
- Company
- Artificial Intelligence
- E-Commerce
- Product Information Management
- Product Content
- Content Generation
- Digital Asset Management
website: https://www.hypotenuse.ai/
---
