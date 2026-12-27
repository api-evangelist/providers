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
  href: https://artifacts.apis.io/webspot/hosts/webspot-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/webspot-hosts.yml
- group: other
  href: https://artifacts.apis.io/webspot/vendors/webspot-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/webspot-vendors.yml
- group: auth
  href: https://artifacts.apis.io/webspot/security/webspot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webspot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onwebspot.com/
- group: company
  title: ''
  type: About
  url: https://onwebspot.com/about
- group: operate
  title: ''
  type: Support
  url: https://onwebspot.notion.site/Support-e315400a4f0c47169298f6b2cf903c1f
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onwebspot.com/terms_of_service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onwebspot.com/privacy_policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/onwebspot
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/onwebspot
- group: other
  title: ''
  type: X-SecondaryMarketListing
  url: https://www.nasdaqprivatemarket.com/company/webspot/
created: '2026-12-24'
description: WebSpot (Tiny Co Holdings, Inc. DBA onwebspot.com) is a San Francisco-based platform, founded in 2020, that lets consumer brands create and manage social rewards and loyalty programs. Customers earn rewards for engaging with brands across the internet, from liking and commenting on social posts to sharing user-generated content, and the company also offers a social commerce and community storefront product. It targets omni-channel and direct-to-consumer brands with a strong social media presence. WebSpot does not publish a public developer API or developer documentation.
image: https://onwebspot.com/marketing_assets/logo-black.webp
layout: provider
modified: '2026-12-24'
name: WebSpot
nav: Providers
network: true
overview: 'WebSpot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Loyalty Programs, Rewards, Social Commerce, and Customer Engagement.


  WebSpot''s developer surface includes support and 10 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.17
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WebSpot Domain Security
  slug: webspot-domain-security
  summary_line: TLSv1.3 · DMARC
slug: webspot
tags:
- Company
- Loyalty Programs
- Rewards
- Social Commerce
- Customer Engagement
- Marketing
- Creator Economy
website: https://onwebspot.com/
---
