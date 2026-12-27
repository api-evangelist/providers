---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/listia/security/listia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/listia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.listia.com/
- group: operate
  title: ''
  type: Support
  url: https://help.listia.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://blog.listia.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.listia.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.listia.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.listia.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.listia.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/listia
- group: other
  title: ''
  type: Overview
  url: https://www.listia.com/howitworks
- group: design
  title: ''
  type: Rules
  url: https://www.listia.com/rules
- group: company
  title: ''
  type: Press
  url: https://www.listia.com/press
- group: other
  title: ''
  type: iOSApp
  url: https://itunes.apple.com/us/app/id429870253
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.listia.Listia
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/listia
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/ListiaOfficial
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/listia_official/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@listia
- group: agent
  href: https://artifacts.apis.io/listia/llms/listia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/listia-llms.txt
- group: commercial
  href: https://artifacts.apis.io/listia/terms/listia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/listia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/listia/privacy/listia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/listia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/listia/eligibility/listia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/listia-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/listia/data-license/listia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/listia-data-license.yml
created: '2026-07-17'
description: 'Listia is a peer-to-peer marketplace where members give away and acquire secondhand goods using an internal virtual currency ("Points") rather than cash. Launched in 2009 and backed by Andreessen Horowitz, the service lets members list unwanted items in auction-style listings, earn Points when an item sells, and spend those Points to claim items from other members — a closed-loop credit-and-reputation economy layered on a classic online-auction flow. The site reports over 10 million members, operates iOS and Android apps alongside the web marketplace, and runs adjacent programs including Listia Rewards (redeeming Points for gift cards and retail goods) and Listia Assurance (buyer and seller protection). Listia publishes no public developer program: there is no developer portal, no API documentation, no OpenAPI or other machine-readable specification, and no first-party SDKs on npm, PyPI, RubyGems or Packagist. The api.listia.com host serves the same Rails application as the
  website and acts as the private backend for the mobile apps, not a documented public API.'
image: https://assets.listia.com/assets/etc/fb_share_photo-99cb068c6d8bee67b2760fb4af0efb77ee1abc2a4cd7c095c1fe62c94f27a295.png
layout: provider
modified: '2026-07-19'
name: Listia
nav: Providers
network: true
overview: 'Listia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, E-Commerce, Peer-to-Peer, and Auctions.


  Listia''s developer surface includes support, engineering blog, signup flow, YouTube channel, and 19 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.99
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 15.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/listia/listia-2026-07-25T225326.png
security:
- kind: domain-security
  name: Listia Domain Security
  slug: listia-domain-security
  summary_line: TLSv1.3 · DMARC
slug: listia
tags:
- Company
- Marketplace
- E-Commerce
- Peer-to-Peer
- Auctions
- Reuse
- Secondhand
- Virtual Currency
- Consumer
- Mobile App
website: https://www.listia.com/
---
