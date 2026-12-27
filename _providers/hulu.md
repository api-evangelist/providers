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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API information not accessible; developer portal requires authentication.
  name: Hulu API
  slug: hulu-api
artifact_total: 3
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://help.hulu.com/category/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.hulu.com/
- group: commercial
  href: https://artifacts.apis.io/hulu/plans/hulu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hulu-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hulu/llms/hulu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hulu-llms.txt
- group: agent
  href: https://artifacts.apis.io/hulu/well-known/hulu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hulu-well-known.yml
- group: other
  href: https://artifacts.apis.io/hulu/hosts/hulu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hulu-hosts.yml
- group: other
  href: https://artifacts.apis.io/hulu/vendors/hulu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hulu-vendors.yml
- group: build
  href: https://artifacts.apis.io/hulu/packages/hulu-packages.yml
  title: ''
  type: SDKs
  url: packages/hulu-packages.yml
- group: build
  href: https://artifacts.apis.io/hulu/packages/hulu-packages.yml
  title: ''
  type: Packages
  url: packages/hulu-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.hulu.com/press
- group: auth
  href: https://artifacts.apis.io/hulu/security/hulu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hulu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hulu.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hulu
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/hulu
- group: operate
  title: ''
  type: Support
  url: https://help.hulu.com
- group: company
  title: ''
  type: Blog
  url: https://www.hulu.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.hulu.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hulu.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hulu.com/privacy
- group: commercial
  href: https://artifacts.apis.io/hulu/terms/hulu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hulu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hulu/privacy/hulu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hulu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hulu/eligibility/hulu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hulu-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hulu/ai-preferences/hulu-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hulu-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hulu/data-license/hulu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hulu-data-license.yml
coverage:
  checked: '2026-10-13'
  detail: Developer API page returns 403 and no machine‑readable spec is available.
  evidence:
  - status: 403
    url: https://www.hulu.com/developers/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-13'
description: Hulu is an American subscription streaming service offering live and on-demand TV shows, movies, and original content. Operated by Hulu LLC, a joint venture between Disney and Comcast, it provides various plans including ad-supported and ad-free options, as well as a bundle with Disney+ and ESPN+. The platform streams across web, mobile, and connected TV devices, delivering a broad library of entertainment for subscribers.
image: https://assetshuluimcom-a.akamaihd.net/h3o/facebook_share_thumb_default_hulu.jpg
layout: provider
modified: '2026-10-13'
name: Hulu
nav: Providers
network: true
overview: 'Hulu is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Streaming, Video, Entertainment, and Subscription.


  Hulu''s developer surface includes getting-started guide, documentation, support, engineering blog, signup flow, and 19 more developer resources.'
plans:
- name: Hulu Plans Pricing
  plan_count: 6
  slug: hulu-plans-pricing
random_paper: 6
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 28.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.23
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 36.0
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 28.2
  provenance: null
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
screenshot: https://apis.io/screenshots/hulu/hulu-2026-11-03T133532.png
security:
- kind: domain-security
  name: Hulu Domain Security
  slug: hulu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hulu
tags:
- Company
- Streaming
- Video
- Entertainment
- Subscription
website: https://www.hulu.com
---
