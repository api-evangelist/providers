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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Wired provides standard RSS feeds for its main content stream and individual topic categories including Business, Science, Security, Politics, Gear, Ideas, Culture, and AI. These feeds allow developer
  name: Wired RSS Feed
  slug: rss-feed
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/wired/plans/wired-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wired-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wired/rate-limits/wired-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wired-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wired/finops/wired-finops.yml
  title: ''
  type: FinOps
  url: finops/wired-finops.yml
- group: auth
  href: https://artifacts.apis.io/wired/security/wired-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wired-domain-security.yml
- group: company
  title: Wired
  type: Website
  url: https://www.wired.com/
- group: company
  title: About Wired
  type: About
  url: https://www.wired.com/about/
- group: other
  title: Wired Main RSS Feed
  type: RSSFeed
  url: https://www.wired.com/feed/rss
- group: other
  title: Wired Business RSS Feed
  type: RSSFeed
  url: https://www.wired.com/feed/category/business/latest/rss
- group: other
  title: Wired Science RSS Feed
  type: RSSFeed
  url: https://www.wired.com/feed/category/science/latest/rss
- group: other
  title: Wired Security RSS Feed
  type: RSSFeed
  url: https://www.wired.com/feed/category/security/latest/rss
- group: other
  title: Wired Gear RSS Feed
  type: RSSFeed
  url: https://www.wired.com/feed/category/gear/latest/rss
- group: other
  title: Wired AI RSS Feed
  type: RSSFeed
  url: https://www.wired.com/feed/tag/ai/latest/rss
- group: other
  title: Wired Subscription
  type: Subscription
  url: https://subscribe.wired.com/
- group: company
  title: Wired Newsletter
  type: Newsletter
  url: https://www.wired.com/newsletter/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.condenast.com/privacy-policy
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.condenast.com/user-agreement
- group: other
  title: Advertise with Wired
  type: Advertising
  url: https://www.wired.com/about/advertising-info/
- group: company
  title: Careers at Condé Nast
  type: Careers
  url: https://www.condenast.com/careers/
- group: learn
  title: Wired on YouTube
  type: YouTube
  url: https://www.youtube.com/wired
- group: other
  title: Wired on X
  type: X
  url: https://x.com/wired
- group: company
  title: Wired on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/wired
- group: company
  title: Wired on Instagram
  type: Instagram
  url: https://www.instagram.com/wired/
- group: other
  title: Wired on TikTok
  type: TikTok
  url: https://www.tiktok.com/@wired
- group: design
  title: Wired JSON-LD Context
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/wired/refs/heads/main/json-ld/wired-context.jsonld
- group: design
  title: Wired Vocabulary
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/wired/refs/heads/main/vocabulary/wired-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/wired/terms/wired-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wired-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wired/privacy/wired-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wired-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wired/eligibility/wired-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wired-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wired/ai-preferences/wired-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wired-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wired/data-license/wired-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wired-data-license.yml
created: '2026-03-24'
description: Wired (wired.com) is an American technology and culture magazine published by Condé Nast, covering how emerging technologies affect culture, the economy, and politics. Founded in 1993, Wired provides RSS feeds for programmatic content consumption across categories including Business, Science, Security, Politics, Gear, Ideas, Culture, and AI. The magazine also maintains a YouTube channel, newsletters, and social media presence.
examples:
- key_count: 10
  name: Wired Article Example
  slug: wired-article-example
finops:
- has_sources: false
  method: generated
  name: Wired Finops
  primary_unit: request
  service_category: API
  slug: wired-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wired.png
json_schemas:
- name: Wired Article
  property_count: 10
  slug: wired-article
json_structures:
- name: Wired Article Structure
  property_count: 0
  slug: wired-article-structure
jsonld:
- class_count: 18
  name: Wired Context
  property_count: 1
  slug: wired-context
layout: provider
modified: '2026-05-03'
name: Wired
nav: Providers
network: true
overview: 'Wired is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Content, Innovation, Media, News, and RSS.


  The Wired catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wired''s developer surface includes YouTube channel and 29 more developer resources.'
plans:
- name: Wired Plans Pricing
  plan_count: 3
  slug: wired-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: Wired Rate Limits
  slug: wired-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Wired — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: wired-jsonschema-spectral-rules
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 22.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.03
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 23.5
    contract_quality: 12.7
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 22.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wired/wired-2026-06-20T201521.png
security:
- kind: domain-security
  name: Wired Domain Security
  slug: wired-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wired
tags:
- Content
- Innovation
- Media
- News
- RSS
- Science
- Technology News
website: https://www.wired.com/
---
