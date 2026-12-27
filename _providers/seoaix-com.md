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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for SeoAiX AI-driven SEO platform. Provides endpoints for AI content generation, analytics, and integration with Shopify and SaaS services.
  name: SeoAiX API
  slug: seoaix-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/seoaix-com/plans/seoaix-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seoaix-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/seoaix-com/llms/seoaix-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seoaix-com-llms.txt
- group: other
  href: https://artifacts.apis.io/seoaix-com/hosts/seoaix-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seoaix-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/seoaix-com/vendors/seoaix-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seoaix-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://seoaix.com/videos/saas-setup-tutorial/
- group: auth
  href: https://artifacts.apis.io/seoaix-com/security/seoaix-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seoaix-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seoaix.com/
- group: docs
  title: ''
  type: Documentation
  url: https://seoaix.com/guides/
- group: company
  title: ''
  type: Blog
  url: https://seoaix.com/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://seoaix.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://seoaix.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seoaix.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seoaix.com/privacy
coverage:
  checked: '2026-11-24'
  detail: Guides page returns HTML shell; no machine‑readable OpenAPI spec discovered.
  evidence:
  - status: 200
    url: https://seoaix.com/guides/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: SeoAiX provides an AI-driven SEO tool and automation platform for Shopify and SaaS businesses. It measures AI-generated traffic sources, attributes revenue to AI citations, and offers automated content generation, schema installation, and optimization recommendations. The service includes a free audit, pricing plans, and a knowledge base of practical guides, helping merchants and agencies improve visibility and growth through AI search channels.
image: https://seoaix.com/og/default.png
layout: provider
modified: '2026-11-24'
name: SeoAiX
nav: Providers
network: true
overview: 'SeoAiX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, SEO, Shopify, Software-as-a-Service, and Marketing.


  SeoAiX''s developer surface includes getting-started guide, documentation, engineering blog, pricing, support, and 8 more developer resources.'
plans:
- name: SeoAiX Plans Pricing
  plan_count: 8
  slug: seoaix-com-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 22.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.15
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SeoAiX Domain Security
  slug: seoaix-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: seoaix-com
tags:
- Artificial Intelligence
- SEO
- Shopify
- Software-as-a-Service
- Marketing
website: https://seoaix.com/
---
