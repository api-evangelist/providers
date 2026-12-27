---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
- group: commercial
  href: https://artifacts.apis.io/omoi-formerly-azuki/plans/omoi-formerly-azuki-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/omoi-formerly-azuki-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/omoi-formerly-azuki/hosts/omoi-formerly-azuki-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/omoi-formerly-azuki-hosts.yml
- group: other
  href: https://artifacts.apis.io/omoi-formerly-azuki/vendors/omoi-formerly-azuki-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/omoi-formerly-azuki-vendors.yml
- group: auth
  href: https://artifacts.apis.io/omoi-formerly-azuki/security/omoi-formerly-azuki-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omoi-formerly-azuki-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.omoi.com
- group: company
  title: ''
  type: About
  url: https://www.omoi.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.omoi.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.omoi.com/news/feed.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.omoi.com/premium
- group: operate
  title: ''
  type: FAQ
  url: https://www.omoi.com/faq
- group: operate
  title: ''
  type: Contact
  url: https://www.omoi.com/contact
- group: start
  title: ''
  type: Login
  url: https://www.omoi.com/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://www.omoi.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.omoi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.omoi.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.omoi.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://www.omoi.com/careers
coverage:
  checked: '2026-12-23'
  detail: Omoi is a consumer manga reading app (web, iOS, Android); its site links no developer docs or API, /developers and /docs return 404 on www.omoi.com, and api.omoi.com does not resolve.
  evidence:
  - status: 404
    url: https://www.omoi.com/developers
  - status: 404
    url: https://www.omoi.com/docs
  - status: 200
    url: https://www.omoi.com/about
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Omoi (formerly Azuki) is a digital manga subscription service from KiraKira Media Inc. of San Francisco, founded by former Crunchyroll developers, offering officially licensed manga from publishers such as Kodansha and J-Novel Club plus series licensed directly from Japan, read on web, iOS and Android, with royalties paid to publishers based on readership. The service launched as Azuki (azuki.co) in June 2021 and was renamed Omoi on November 13, 2025. It publishes no developer API.
image: https://www.omoi.com/assets/images/opengraph/about.png
layout: provider
modified: '2026-12-23'
name: Omoi
nav: Providers
network: true
overview: 'Omoi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manga, Digital Publishing, Media, and Subscription.


  Omoi''s developer surface includes engineering blog, pricing, FAQ, signup flow, and 13 more developer resources.'
plans:
- name: Omoi Plans Pricing
  plan_count: 1
  slug: omoi-formerly-azuki-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Omoi Rate Limits
  slug: omoi-formerly-azuki-rate-limits
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 15.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.49
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Omoi Domain Security
  slug: omoi-formerly-azuki-domain-security
  summary_line: TLSv1.3 · DMARC
slug: omoi-formerly-azuki
tags:
- Company
- Manga
- Digital Publishing
- Media
- Subscription
- Comics
- Entertainment
website: https://www.omoi.com
---
