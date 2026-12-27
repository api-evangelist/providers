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
- group: auth
  href: https://artifacts.apis.io/universal-electronics/security/universal-electronics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/universal-electronics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/universal-electronics/llms/universal-electronics-llms.txt
  title: LLMs.txt
  type: LLMsTxt
  url: llms/universal-electronics-llms.txt
- group: company
  title: Website
  type: Website
  url: https://www.uei.com
- group: company
  title: QuickSet Cloud
  type: Website
  url: https://quicksetcloud.com/
- group: start
  title: QuickSet Developer Portal (partner login)
  type: DeveloperPortal
  url: https://developer.quicksetcloud.com/
- group: start
  title: Developer Portal Sign In
  type: Login
  url: https://developer.quicksetcloud.com/signin
- group: company
  title: Blog
  type: Blog
  url: https://www.uei.com/blog
- group: operate
  title: Support
  type: Support
  url: https://www.uei.com/support
- group: operate
  title: Contact
  type: Contact
  url: https://www.uei.com/get-in-contact
- group: company
  title: News
  type: News
  url: https://www.uei.com/news
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.uei.com/privacy-policy
- group: company
  title: Investor Relations
  type: InvestorRelations
  url: https://investors.uei.com/
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/universal-electronics
- group: company
  title: Twitter
  type: Twitter
  url: https://twitter.com/UEIcorporate
- group: other
  href: https://artifacts.apis.io/universal-electronics/privacy/universal-electronics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/universal-electronics-privacy-policy.yml
created: '2026-07-17'
description: Universal Electronics Inc. (UEI) is a global leader in universal control and sensing technologies for the smart home, known for its QuickSet software platform, UEI TIDE smart thermostats and sensors, the Nevo white-label control platform, and the One For All retail remote-control brand. QuickSet Cloud provides device discovery, interoperability, and entertainment control via a device knowledge graph spanning roughly one million devices across 12,000 brands, with web APIs and native SDKs (Linux, Android, RDK, Android TV) offered to OEM and service-provider partners through a gated developer portal at developer.quicksetcloud.com. Surfaced as a Battery Ventures portfolio company; UEI publishes no public self-serve API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/universal-electronics.png
layout: provider
modified: '2026-07-21'
name: Universal Electronics
nav: Providers
network: true
overview: 'Universal Electronics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Home, IoT, Device Control, and Consumer Electronics.


  Universal Electronics'' developer surface includes engineering blog, support, product news, and 12 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 13.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.6
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/universal-electronics/universal-electronics-2026-09-02T164935.png
security:
- kind: domain-security
  name: Universal Electronics Domain Security
  slug: universal-electronics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: universal-electronics
tags:
- Company
- Smart Home
- IoT
- Device Control
- Consumer Electronics
- Entertainment
- Climate Control
- Remote Controls
website: https://www.uei.com
---
