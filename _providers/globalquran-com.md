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
- group: other
  href: https://artifacts.apis.io/globalquran-com/hosts/globalquran-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/globalquran-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/globalquran-com/vendors/globalquran-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/globalquran-com-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://blog.globalquran.com/developers/
- group: auth
  href: https://artifacts.apis.io/globalquran-com/security/globalquran-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/globalquran-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://globalquran.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.globalquran.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.globalquran.com/api/reference
- group: operate
  title: ''
  type: Support
  url: https://docs.globalquran.com/contact
- group: company
  title: ''
  type: Blog
  url: https://globalquran.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GlobalQuran
- group: commercial
  title: ''
  type: Pricing
  url: https://globalquran.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://globalquran.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://globalquran.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://docs.globalquran.com/keys
coverage:
  checked: '2026-12-12'
  detail: The site provides only a Quran reading interface with no public API documentation.
  evidence:
  - status: 200
    url: https://globalquran.com
  reason: no-developer-program
  state: none
created: '2026-12-12'
description: Global Quran provides free access to the full Quran text in Arabic, along with multiple translations, transliterations, tafsir, and audio recitations. Users can retrieve data by surah, ayah, juz, or page via a simple JSON/JSONP API with a free API key. The service also offers embed widgets, downloadable PDFs, and audio assets for developers building Quran-related applications.
image: https://globalquran.com/img/og.jpg
layout: provider
modified: '2026-12-12'
name: Global Quran
nav: Providers
network: true
overview: 'Global Quran is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Quran, Reading, Audio, and Translation.


  Global Quran''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, and 8 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 18.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.37
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 39.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Global Quran Domain Security
  slug: globalquran-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: globalquran-com
tags:
- Quran
- Reading
- Audio
- Translation
website: https://globalquran.com
---
