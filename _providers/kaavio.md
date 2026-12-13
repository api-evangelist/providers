---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://info.kaavio.ai/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://info.kaavio.ai/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.kaavio.ai/
- group: other
  title: ''
  type: Product
  url: https://www.kaavio.ai/product
- group: company
  title: ''
  type: Blog
  url: https://www.kaavio.ai/resources
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kaavio.ai/privacy
- group: start
  title: ''
  type: SignUp
  url: https://meetings.hubspot.com/derek507?uuid=27f4373f-83f4-4c3c-9100-7eb4bd647157
- group: auth
  href: https://artifacts.apis.io/kaavio/security/kaavio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaavio-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KaavioAI
- group: agent
  href: https://artifacts.apis.io/kaavio/llms/kaavio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaavio-llms.txt
- group: commercial
  href: https://artifacts.apis.io/kaavio/plans/kaavio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kaavio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kaavio/rate-limits/kaavio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kaavio-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/kaavio/privacy/kaavio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kaavio-privacy-policy.yml
coverage:
  checked: '2026-08-14'
  detail: Kaavio ships only a hosted end-user application — its entire public site is five pages (home, /product, /vision, /resources, /privacy) with no developer nav, and the sole first-party GitHub org (KaavioAI) holds one non-code repository, so the only HTTP API that exists is the customer app's private backend at app.kaavio.ai/api/v1, which answers unauthenticated callers 403 {"error":"Forbidden"}.
  evidence:
  - status: 200
    url: https://www.kaavio.ai/sitemap.xml
  - status: 403
    url: https://app.kaavio.ai/api/v1
  - status: 404
    url: https://www.kaavio.ai/openapi.json
  - status: 404
    url: https://www.kaavio.ai/llms.txt
  - status: 404
    url: https://www.kaavio.ai/.well-known/agent-card.json
  - status: 0
    url: https://developer.kaavio.ai/
  - status: 200
    url: https://api.github.com/orgs/KaavioAI/repos
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Kaavio is an AI-powered product content platform for B2B distributors and manufacturers. It sources product data from supplier submissions, PDFs, spec sheets, internal systems (PIM, DAM, ERP) and the web, validates it with conflict detection and confidence scoring, generates market-ready content (structured attributes, SEO descriptions, FAQs, comparisons, substitutes), and deploys it to destination systems such as PIMs, e-commerce platforms, and channels. The platform handles catalogs ranging from 20,000 to more than a million SKUs and claims a 90% reduction in the time and effort to get market-ready SKU content online. Founded by Derek Gregg and Sam Bobb, based in San Francisco, and backed by Baukunst, Techstars, and Looking Glass Capital ($2.9M pre-seed).
image: https://framerusercontent.com/assets/fokZBfWqKr0JvI796Gdtzdh7Cw.png
layout: provider
modified: '2026-10-06'
name: Kaavio
nav: Providers
network: true
overview: 'Kaavio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Product Content, Product Data, Product Information Management, and Catalog Management.


  Kaavio''s developer surface includes engineering blog, signup flow, and 11 more developer resources.'
plans:
- name: Kaavio Plans Pricing
  plan_count: 0
  slug: kaavio-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Kaavio Rate Limits
  slug: kaavio-rate-limits
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.73
      facet: regulatory
      mean: 15.1
      score: 3.6
      weight: 0.15
    base: 11.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.58
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kaavio/kaavio-2026-07-25T223356.png
security:
- kind: domain-security
  name: Kaavio Domain Security
  slug: kaavio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kaavio
tags:
- Company
- Product Content
- Product Data
- Product Information Management
- Catalog Management
- B2B Distribution
- Manufacturing
- E-Commerce
- Artificial Intelligence
- Content Generation
- Data Enrichment
website: https://www.kaavio.ai/
---
