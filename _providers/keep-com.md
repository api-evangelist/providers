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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/keep-com/llms/keep-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keep-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/keep-com/well-known/keep-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keep-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/keep-com/hosts/keep-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keep-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/keep-com/vendors/keep-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keep-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://keep.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keep.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://keep.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/keep-com/security/keep-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keep-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.keep.com/
created: '2026-10-22'
description: Keep is an e‑commerce platform powered by Shopify, offering a curated selection of products across various categories. The public website https://keep.com serves as the primary storefront and brand presence. While the site primarily focuses on retail, it represents the company’s digital identity and may expose API endpoints for developers, though none are publicly documented at this time.
layout: provider
modified: '2026-10-22'
name: Keep
nav: Providers
network: true
overview: Keep is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Retail, Platform, Shopify, and Marketplace.
random_paper: 25
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.26
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keep-com/keep-com-2026-11-03T134347.png
security:
- kind: domain-security
  name: Keep Domain Security
  slug: keep-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: keep-com
tags:
- E-Commerce
- Retail
- Platform
- Shopify
- Marketplace
website: https://www.keep.com/
---
