---
access_model:
  confidence: medium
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/inblog-ai/plans/inblog-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inblog-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/inblog-ai/authentication/inblog-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inblog-ai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/inblog-ai/lifecycle/inblog-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/inblog-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/inblog-ai/lifecycle/inblog-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/inblog-ai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/inblog-ai/llms/inblog-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inblog-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/inblog-ai/well-known/inblog-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inblog-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/inblog-ai/hosts/inblog-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inblog-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/inblog-ai/vendors/inblog-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inblog-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inblog.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inblog.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://inblog.ai/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://inblog.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.inblog.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://inblog.ai/docs/seo-tutorial-domain-setup
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.inblog.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.inblog.io
- group: docs
  title: ''
  type: APIReference
  url: https://inblog.ai/api-docs
- group: auth
  href: https://artifacts.apis.io/inblog-ai/security/inblog-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inblog-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inblog.ai/
coverage:
  checked: '2026-11-12'
  detail: OpenAPI spec is served as a JSON document but the provider's docs are JavaScript‑rendered, preventing reliable parsing.
  evidence:
  - status: 200
    url: https://inblog.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: Inblog is a SaaS platform that empowers businesses to create and manage company blogs with AI‑driven SEO, content discovery, and lead generation. The service offers customizable templates, multilingual support, and analytics to boost visibility and engagement. Companies can publish articles, integrate with marketing tools, and leverage AI search to surface relevant content for visitors, helping to capture leads and grow their online presence.
image: https://inblog.ai/marketing/og-image.jpg
layout: provider
modified: '2026-11-12'
name: Inblog
nav: Providers
network: true
overview: 'Inblog is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Blog Platform, SEO, AI Search, No-Code, and Lead Capture.


  Inblog''s developer surface includes authentication, pricing, changelog, engineering blog, getting-started guide, documentation, API reference, and 12 more developer resources.'
plans:
- name: Inblog Plans Pricing
  plan_count: 6
  slug: inblog-ai-plans-pricing
random_paper: 2
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 28.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.96
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 55.4
    operational_transparency: 21.4
  previous_composite: 29.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inblog-ai/inblog-ai-2026-12-08T220252.png
security:
- kind: authentication
  name: Inblog Authentication
  slug: inblog-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Inblog Domain Security
  slug: inblog-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inblog-ai
tags:
- Blog Platform
- SEO
- AI Search
- No-Code
- Lead Capture
- Analytics
website: https://inblog.ai/
---
