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
    consent_identity: signal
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/serchen/security/serchen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serchen-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/serchen/rate-limits/serchen-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/serchen-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.serchen.com/blog/serchen-basic-vs-premium-membership
- group: company
  title: Serchen Website
  type: Website
  url: https://www.serchen.com/
- group: start
  title: Get Listed
  type: GettingStarted
  url: https://www.serchen.com/get-listed
- group: start
  title: Sign in
  type: Login
  url: https://www.serchen.com/login
- group: company
  title: Serchen Blog
  type: Blog
  url: https://www.serchen.com/blog
- group: commercial
  title: Terms of Use
  type: TermsOfService
  url: https://www.serchen.com/terms
- group: commercial
  title: Privacy Policy (the site footer Privacy link resolves to Terms of Use; Serchen serves no separate privacy page)
  type: PrivacyPolicy
  url: https://www.serchen.com/terms
- group: operate
  title: Contact Serchen
  type: Contact
  url: https://www.serchen.com/contact
- group: operate
  title: Contact Serchen
  type: Support
  url: https://www.serchen.com/contact
- group: company
  title: Serchen Daily newsletter
  type: Newsletter
  url: https://newsletter.serchen.com/
- group: other
  title: Serchen on X
  type: X
  url: https://x.com/serchen
- group: company
  title: Serchen on LinkedIn
  type: LinkedIn
  url: https://uk.linkedin.com/company/serchen
- group: commercial
  href: https://artifacts.apis.io/serchen/plans/serchen-plans-pricing.yml
  title: Serchen vendor membership tiers
  type: Plans
  url: plans/serchen-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/serchen/llms/serchen-llms.txt
  title: Serchen llms.txt (generated)
  type: LLMsTxt
  url: llms/serchen-llms.txt
- group: other
  href: https://artifacts.apis.io/serchen/well-known/serchen-robots.txt
  title: Content-Signal directives in robots.txt
  type: ContentSignal
  url: well-known/serchen-robots.txt
- group: auth
  href: https://artifacts.apis.io/serchen/security/serchen-domain-security.yml
  title: Domain security posture
  type: DomainSecurity
  url: security/serchen-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/serchen/terms/serchen-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/serchen-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/serchen/eligibility/serchen-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/serchen-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/serchen/ai-preferences/serchen-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/serchen-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/serchen/data-license/serchen-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/serchen-data-license.yml
coverage:
  checked: '2026-08-29'
  detail: 'Serchen is a software-listing marketplace with no developer surface at all: the site navigation and sitemap index carry no /developers or /api page, every OpenAPI, GraphQL, llms.txt and /.well-known/ path 404s on www.serchen.com, and robots.txt disallows /api/ because it is a Next.js internal route prefix rather than a published API.'
  evidence:
  - status: 404
    url: https://www.serchen.com/openapi.json
  - status: 404
    url: https://www.serchen.com/graphql
  - status: 404
    url: https://www.serchen.com/.well-known/api-catalog
  - status: 404
    url: https://www.serchen.com/.well-known/agent-card.json
  - status: 404
    url: https://www.serchen.com/llms.txt
  - status: 200
    url: https://www.serchen.com/sitemap.xml
  - status: 200
    url: https://www.serchen.com/robots.txt
  reason: no-developer-program
  state: none
created: '2026-03-24'
description: 'Serchen is a business-software marketplace and buyer review platform operated by Ketchell Ltd of Bournemouth, United Kingdom, trading as Serchen since 1997. It lists software products and IT service providers across hundreds of categories and industry hubs, collects and moderates first-hand buyer reviews, generates AI review summaries, and lets buyers compare products side by side. Vendors claim a free listing and can pay for Basic or Premium Membership, newsletter placement in Serchen Daily, category spotlights and guest posts. Serchen is a discovery and demand surface rather than a software vendor: it publishes no public API, SDK, webhook surface or developer portal, and its only machine-readable artifacts are a sitemap index and a robots.txt carrying Cloudflare Content-Signal directives.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/serchen.png
layout: provider
modified: '2026-08-29'
name: Serchen
nav: Providers
network: true
overview: 'Serchen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud Services, Directory, Software-as-a-Service, Software Marketplace, and Reviews.


  Serchen''s developer surface includes pricing, getting-started guide, engineering blog, support, and 18 more developer resources.'
plans:
- name: Serchen Plans Pricing
  plan_count: 3
  slug: serchen-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Serchen Rate Limits
  slug: serchen-rate-limits
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 23.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.24
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 23.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/serchen/serchen-2026-06-20T193716.png
security:
- kind: domain-security
  name: Serchen Domain Security
  slug: serchen-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: serchen
tags:
- Cloud Services
- Directory
- Software-as-a-Service
- Software Marketplace
- Reviews
- Business Software
- Vendor Discovery
- Comparison
- Lead Generation
website: https://www.serchen.com/
---
