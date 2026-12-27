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
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.tagged.com/en/press/
- group: other
  title: MeetMe
  type: ParentCompany
  url: https://apis.io/providers/meetme/
- group: auth
  href: https://artifacts.apis.io/tagged/security/tagged-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tagged-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tagged.com/
- group: company
  title: ''
  type: About
  url: https://www.tagged.com/en/aboutus/
- group: start
  title: ''
  type: Login
  url: https://www.tagged.com/login
- group: operate
  title: ''
  type: Support
  url: https://support.tagged.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tagged.com/en/termsandconditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tagged.com/en/privacypolicy/
- group: other
  title: ''
  type: OnlineSafety
  url: https://www.tagged.com/en/online-safety-code/
- group: commercial
  href: https://artifacts.apis.io/tagged/terms/tagged-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tagged-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tagged/privacy/tagged-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tagged-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tagged/eligibility/tagged-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tagged-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tagged/data-license/tagged-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tagged-data-license.yml
created: '2026-07-17'
description: Tagged is a social discovery and dating platform founded in 2004 and based in San Francisco, where members browse profiles of people nearby or worldwide, chat, play social games, exchange tags and virtual gifts, and make new connections. Originally a standalone social network backed by early investors including Uncork Capital (formerly SoftTech VC), Tagged was acquired by MeetMe in 2017 for roughly 60 million dollars and today operates as a consumer brand within The Meet Group (part of the ParshipMeet Group) alongside apps such as MeetMe, Skout, and LOVOO. The current tagged.com is a consumer-facing web and mobile social-dating experience with no public developer program or API; a legacy REST-style API (tagged.com/api.php) that once powered third-party integrations has been retired. This profile is maintained in the API Evangelist network as a company record rather than an API producer.
image: https://www.tagged.com/wp-content/plugins/parship-seo/assets/img/rich_snippet_logo_tagged.webp
layout: provider
modified: '2026-10-06'
name: Tagged
nav: Providers
network: true
overview: 'Tagged is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Network, Social Discovery, Online Dating, and Consumer.


  Tagged''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.48
  coverage:
    artifact_dirs: 8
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.5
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
screenshot: https://apis.io/screenshots/tagged/tagged-2026-10-11T130602.png
security:
- kind: domain-security
  name: Tagged Domain Security
  slug: tagged-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tagged
tags:
- Company
- Social Network
- Social Discovery
- Online Dating
- Consumer
- Messaging
- Mobile App
website: https://www.tagged.com/
---
