---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/rocksalt/rate-limits/rocksalt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rocksalt-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/rocksalt/security/rocksalt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rocksalt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rocksalt.ai/
- group: company
  title: ''
  type: About
  url: https://www.rocksalt.ai/about
- group: docs
  title: ''
  type: Documentation
  url: https://www.rocksalt.ai/rocksalt-help-documentation-and-product-guides
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.rocksalt.ai/rocksalt-help-documentation-and-product-guides
- group: operate
  title: ''
  type: Support
  url: mailto:support@rocksalt.ai
- group: company
  title: ''
  type: Blog
  url: https://blog.rocksalt.ai/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.rocksalt.ai/rss.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rocksalt.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/rocksalt/plans/rocksalt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rocksalt-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/rocksalt/llms/rocksalt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rocksalt-llms.txt
- group: start
  title: ''
  type: SignUp
  url: https://on.rocksalt.ai/
- group: start
  title: ''
  type: Login
  url: https://app.rocksalt.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rocksalt.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rocksalt.ai/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/rocksalt/terms/rocksalt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rocksalt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rocksalt/privacy/rocksalt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rocksalt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rocksalt/eligibility/rocksalt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rocksalt-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rocksalt/ai-preferences/rocksalt-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rocksalt-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rocksalt/data-license/rocksalt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rocksalt-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Rocksalt ships only an end-user web app and browser extension — its full 37-URL sitemap has no developer path, api.rocksalt.ai and docs.rocksalt.ai do not resolve in DNS, and app.rocksalt.ai answers 200 with the same SPA HTML shell for /openapi.json and /.well-known/agent-card.json alike, so those 200s are soft-404s rather than a hidden contract.
  evidence:
  - status: 200
    url: https://www.rocksalt.ai/sitemap.xml
  - status: 404
    url: https://www.rocksalt.ai/openapi.json
  - status: 404
    url: https://www.rocksalt.ai/llms.txt
  - status: 404
    url: https://www.rocksalt.ai/.well-known/agent-card.json
  - status: 200
    url: https://www.rocksalt.ai/rocksalt-help-documentation-and-product-guides
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'Rocksalt is a B2B inbound and social-engagement platform, headquartered in Redwood City, California and founded in 2023 by Arjun Moorthy (CEO), Anita Moorthy (CMO), and Ajoy Sojan (CTO). The product helps founders, executives, and subject-matter experts build visibility and win business on LinkedIn and Reddit in roughly ten minutes a day: an AI-powered digest surfaces the industry conversations worth joining, suggests personalized comments grounded in the user''s expertise, assists with post creation, and adds team collaboration workflows plus analytics and HubSpot CRM sync. Rocksalt raised seed funding from Lightspeed Venture Partners in 2025. It is a marketing SaaS application delivered through a web app rather than a public developer API; this profile was surfaced from the Lightspeed portfolio and enriched with the company''s public identity and web properties.'
image: https://www.rocksalt.ai/hubfs/Rocksalt_Logo_Header.svg
layout: provider
modified: '2026-08-13'
name: Rocksalt
nav: Providers
network: true
overview: 'Rocksalt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Social Media, Sales Enablement, and Content.


  Rocksalt''s developer surface includes documentation, support, engineering blog, pricing, signup flow, and 16 more developer resources.'
plans:
- name: Rocksalt Plans Pricing
  plan_count: 5
  slug: rocksalt-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Rocksalt Rate Limits
  slug: rocksalt-rate-limits
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 21.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.52
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rocksalt/rocksalt-2026-09-02T154040.png
security:
- kind: domain-security
  name: Rocksalt Domain Security
  slug: rocksalt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rocksalt
tags:
- Company
- Marketing
- Social Media
- Sales Enablement
- Content
- Customer Relationship Management (CRM)
- Artificial Intelligence
- Software-as-a-Service
website: https://www.rocksalt.ai/
---
