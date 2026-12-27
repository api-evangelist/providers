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
  url: https://stan.store/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://stan.store/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://www.stan.store
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.stan.store
- group: auth
  href: https://artifacts.apis.io/stan/security/stan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stan-domain-security.yml
created: '2026-07-17'
description: Stan (stan.store) is an all-in-one creator storefront and link-in-bio commerce platform that lets creators sell digital products, online courses, coaching calls, memberships, and webinars directly from a single mobile-first store link. The platform bundles checkout and payments, email marketing, an AutoDM tool, analytics, and integrations with third-party tools such as Zoom and Google Meet. Backed by Forerunner Ventures, General Catalyst, and Norwest Venture Partners, Stan targets the creator economy. As of this enrichment pass Stan publishes no public developer API, webhook specification, or SDKs — the surface is a consumer product plus a help center; this profile captures the identity and a probed domain-security profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stan.png
layout: provider
modified: '2026-10-06'
name: Stan
nav: Providers
network: true
overview: 'Stan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, Creator Economy, Link-in-bio, and Digital Products.


  Stan''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.31
      facet: regulatory
      mean: 19.5
      score: 4.1
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.91
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stan/stan-2026-09-02T160738.png
security:
- kind: domain-security
  name: Stan Domain Security
  slug: stan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stan
tags:
- Company
- Commerce
- Creator Economy
- Link-in-bio
- Digital Products
- E-Commerce
- Content Monetization
- Payments
website: https://www.stan.store
---
