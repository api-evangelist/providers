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
    agentic_commerce: false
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://bailey44.com
- group: company
  title: ''
  type: Blog
  url: https://bailey44.com/blogs/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bailey44.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bailey44.com/policies/terms-of-service
- group: agent
  href: https://artifacts.apis.io/bailey44/well-known/bailey44-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bailey44-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bailey44/security/bailey44-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bailey44-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/bailey44/terms/bailey44-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bailey44-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bailey44/privacy/bailey44-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bailey44-privacy-policy.yml
created: '2026-07-17'
description: Bailey 44 (stylized Bailey/44) is a contemporary womenswear brand selling direct-to-consumer through a Shopify storefront at bailey44.com. The label offers women's apparel — dresses, tops, knits, and separates — around a brand voice of optimism and self-expression ("The Future is Female"). Bailey44 was surfaced in the API Evangelist network as a portfolio company of Norwest Venture Partners. It does not publish a public developer API; its only machine-readable surfaces are the Shopify Customer Account API discovery documents (OpenID Connect / OAuth 2.0 authorization-server metadata, issuer shopify.com/authentication/8596750398) served at bailey44.com/.well-known/, a standard Shopify sitemap, and an RSS-backed news blog. This profile is a lead enriched by the pipeline; no first-party API artifacts were found.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bailey44.png
layout: provider
modified: '2026-07-18'
name: Bailey44
nav: Providers
network: true
overview: 'Bailey44 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fashion, Apparel, Womenswear, and E-Commerce.


  Bailey44''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 11.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.3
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
screenshot: https://apis.io/screenshots/bailey44/bailey44-2026-08-07T162106.png
security:
- kind: domain-security
  name: Bailey44 Domain Security
  slug: bailey44-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bailey44
tags:
- Company
- Fashion
- Apparel
- Womenswear
- E-Commerce
- Retail
- Shopify
- Direct to Consumer
website: https://bailey44.com
---
