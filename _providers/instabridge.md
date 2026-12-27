---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/instabridge/security/instabridge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instabridge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://instabridge.com/en/
- group: company
  title: ''
  type: Blog
  url: https://instabridge.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://instabridge.com/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://instabridge.com/mobile-data/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://instabridge.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://instabridge.com/privacy-policy/
- group: company
  title: ''
  type: Partners
  url: https://instabridge.com/distribution/
- group: agent
  href: https://artifacts.apis.io/instabridge/llms/instabridge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instabridge-llms.txt
- group: commercial
  href: https://artifacts.apis.io/instabridge/terms/instabridge-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/instabridge-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/instabridge/privacy/instabridge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/instabridge-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/instabridge/eligibility/instabridge-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/instabridge-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/instabridge/data-license/instabridge-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/instabridge-data-license.yml
created: '2026-07-17'
description: Instabridge is a global internet connectivity company operated by Degoo Backup AB in Stockholm, Sweden, and backed by Balderton Capital and Creandum. Its mobile apps give users access to a crowdsourced map of roughly 20 million free WiFi hotspots and to prepaid eSIM mobile-data plans covering 190+ countries with no roaming fees. With more than 200 million app downloads, Instabridge combines community-shared WiFi, pay-as-you-go global data, a data-saving browser, VPN, and cloud storage, and runs a distribution-partner program for prepaid top-up resellers. It is a consumer app company with no public developer API surface at this time.
image: https://instabridge.com/wp-content/uploads/2017/01/Instabridge-Feature-EN.png
layout: provider
modified: '2026-07-19'
name: instabridge
nav: Providers
network: true
overview: 'instabridge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wi-Fi, eSIM, Connectivity, and Mobile Data.


  instabridge''s developer surface includes engineering blog, support, pricing, and 10 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.96
      facet: regulatory
      mean: 20.4
      score: 7.3
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/instabridge/instabridge-2026-07-25T222600.png
security:
- kind: domain-security
  name: instabridge Domain Security
  slug: instabridge-domain-security
  summary_line: TLSv1.3 · DMARC
slug: instabridge
tags:
- Company
- Wi-Fi
- eSIM
- Connectivity
- Mobile Data
- Telecommunications
- Travel
- VPN
website: https://instabridge.com/en/
---
