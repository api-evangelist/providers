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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 19.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/giftstoprint-com/llms/giftstoprint-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/giftstoprint-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/giftstoprint-com/well-known/giftstoprint-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/giftstoprint-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/giftstoprint-com/hosts/giftstoprint-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/giftstoprint-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/giftstoprint-com/vendors/giftstoprint-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/giftstoprint-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://giftstoprint.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://giftstoprint.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://giftstoprint.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/giftstoprint-com/security/giftstoprint-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/giftstoprint-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://giftstoprint.com/
created: '2026-11-10'
description: GiftsToPrint (giftstoprint.com) offers personalized newspaper‑style poster gifts that celebrate birthdays, anniversaries, retirements and other milestones. Customers can create custom “year you were born” posters featuring historical events, with digital delivery in one day. The Shopify‑powered store showcases over 4,050 verified reviews and provides a range of customizable print products for personal and corporate gifting.
image: https://giftstoprint.com/cdn/shop/files/logo_21e9ab10-5b67-43cb-9737-e529eaa7c28a.png?height=628&pad_color=fff&v=1691351614&width=1200
layout: provider
modified: '2026-11-10'
name: GiftsToPrint
nav: Providers
network: true
overview: GiftsToPrint is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Posters, Gifts, Personalized, Celebrations, and Anniversaries.
random_paper: 9
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.29
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/giftstoprint-com/giftstoprint-com-2026-12-08T212329.png
security:
- kind: domain-security
  name: GiftsToPrint Domain Security
  slug: giftstoprint-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: giftstoprint-com
tags:
- Posters
- Gifts
- Personalized
- Celebrations
- Anniversaries
website: https://giftstoprint.com/
---
