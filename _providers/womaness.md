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
    mcp_server: platform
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
  score: 20.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://womaness.com
- group: docs
  title: ''
  type: Documentation
  url: https://womaness.com/pages/faqs
- group: operate
  title: ''
  type: Support
  url: https://womaness.com/pages/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://womaness.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://womaness.com/policies/terms-of-service
- group: agent
  href: https://artifacts.apis.io/womaness/well-known/womaness-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/womaness-well-known.yml
- group: agent
  href: https://artifacts.apis.io/womaness/llms/womaness-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/womaness-llms.txt
- group: auth
  href: https://artifacts.apis.io/womaness/security/womaness-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/womaness-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/womaness/terms/womaness-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/womaness-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/womaness/privacy/womaness-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/womaness-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/womaness/eligibility/womaness-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/womaness-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/womaness/data-license/womaness-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/womaness-data-license.yml
created: '2026-07-17'
description: Womaness is a women-founded midlife wellness brand created to modernize aging for women and to help them navigate the phases their bodies move through around menopause. The direct-to-consumer company sells clean, estrogen-free, doctor-approved and clinically tested skincare, supplements, sexual-health and menopause-support products (including Let's Neck serum, Melt for You inserts and Daily V Soothe) through a Shopify-hosted online store and select retail partners. Surfaced as a portfolio company of Obvious Ventures and added to the API Evangelist network; it is a consumer e-commerce brand with no first-party public developer API surface.
image: https://womaness.com/cdn/shop/files/womaness-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at womaness.com over HTTP; 13 tools listed.
  name: Womaness MCP Server
  slug: womaness
modified: '2026-07-21'
name: Womaness
nav: Providers
network: true
overview: 'Womaness is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wellness, Menopause, Women''s Health, and Skincare.


  Womaness'' developer surface includes documentation, support, and 10 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 12.1
      score: 12.2
      weight: 0.15
    base: 14.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.61
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 14.6
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/womaness/womaness-2026-09-02T170905.png
security:
- kind: domain-security
  name: Womaness Domain Security
  slug: womaness-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: womaness
tags:
- Company
- Wellness
- Menopause
- Women's Health
- Skincare
- Supplements
- Direct to Consumer
- E-Commerce
- Shopify
website: https://womaness.com
---
