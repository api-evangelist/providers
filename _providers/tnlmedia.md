---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
api_count: 1
apis:
- description: The header-bidding demand endpoint operated by Ad2iction, TNL Mediagene's ad-technology subsidiary (acquired by TNL Media Group in 2020). Publishers reach it through the `ad2iction` bidder adapter shi
  name: Ad2iction Prebid Bid Endpoint
  slug: ad2iction-prebid-bid-endpoint
artifact_total: 4
common:
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/prebid/Prebid.js/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/tnlmedia/security/tnlmedia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tnlmedia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tnlmediagene.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tnlmediagene.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tnlmediagene.com/terms
- group: docs
  title: ''
  type: APIReference
  url: https://docs.prebid.org/dev-docs/bidders/ad2iction.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tnlmediagene
- group: company
  title: ''
  type: Blog
  url: https://www.tnlmediagene.com/news
- group: design
  href: https://artifacts.apis.io/tnlmedia/components/tnlmedia-components.yml
  title: ''
  type: Components
  url: components/tnlmedia-components.yml
- group: build
  href: https://artifacts.apis.io/tnlmedia/packages/tnlmedia-packages.yml
  title: ''
  type: Packages
  url: packages/tnlmedia-packages.yml
- group: design
  href: https://artifacts.apis.io/tnlmedia/conformance/tnlmedia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tnlmedia-conformance.yml
- group: design
  href: https://artifacts.apis.io/tnlmedia/lifecycle/tnlmedia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tnlmedia-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/tnlmedia/plans/tnlmedia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tnlmedia-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tnlmedia/rate-limits/tnlmedia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tnlmedia-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/tnlmedia/llms/tnlmedia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tnlmedia-llms.txt
- group: other
  href: https://artifacts.apis.io/tnlmedia/well-known/tnlmedia-content-signals.yml
  title: ''
  type: ContentSignal
  url: well-known/tnlmedia-content-signals.yml
- group: commercial
  href: https://artifacts.apis.io/tnlmedia/terms/tnlmedia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tnlmedia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tnlmedia/privacy/tnlmedia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tnlmedia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tnlmedia/eligibility/tnlmedia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tnlmedia-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tnlmedia/ai-preferences/tnlmedia-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tnlmedia-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tnlmedia/data-license/tnlmedia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tnlmedia-data-license.yml
created: '2026-07-17'
description: TNL Mediagene is a next-generation digital and technology media group serving millennial and Gen Z audiences across Asia. Formed from the 2023 merger of Taiwan's The News Lens and Japan's Mediagene, the group operates more than twenty media brands spanning news, business, technology, lifestyle, and sports — including The News Lens, INSIDE, Cool3c, Gizmodo Japan, Business Insider Japan, Lifehacker Japan, Roomie, and licensed titles such as Digiday Japan and Glossy Japan. Beyond publishing, the company runs advertising and marketing technology (the Ad2iction DSP), an AI-driven customer data and audience analytics platform, e-commerce properties, and market-research services. It is a portfolio company of 500 Global and is listed on Nasdaq as TNMG. The group publishes no developer portal, no OpenAPI, and no SDK. Its one public, machine-readable integration surface is the Ad2iction header-bidding adapter shipped inside Prebid.js — a first-party-maintained open-source module that
  posts bid requests to https://ads.ad2iction.com/html/prebid/, documented on the Prebid.org bidder registry rather than on a TNL Mediagene developer site.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tnlmedia.png
layout: provider
modified: '2026-08-12'
name: TNL Mediagene
nav: Providers
network: true
overview: 'TNL Mediagene is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Publishing, Advertising, and AdTech.


  TNL Mediagene''s developer surface includes API reference, engineering blog, and 19 more developer resources.'
plans:
- name: TNL Mediagene Plans Pricing
  plan_count: 0
  slug: tnlmedia-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: TNL Mediagene Rate Limits
  slug: tnlmedia-rate-limits
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 16.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.06
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 16.1
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tnlmedia/tnlmedia-2026-09-02T163832.png
security:
- kind: domain-security
  name: TNL Mediagene Domain Security
  slug: tnlmedia-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: tnlmedia
tags:
- Company
- Media
- Publishing
- Advertising
- AdTech
- Marketing
- Digital Media
- Content
- Analytics
- E-Commerce
- Header Bidding
- Programmatic
- Prebid
website: https://www.tnlmediagene.com
---
