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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/lynks/llms/lynks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lynks-llms.txt
- group: other
  href: https://artifacts.apis.io/lynks/hosts/lynks-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lynks-hosts.yml
- group: other
  href: https://artifacts.apis.io/lynks/vendors/lynks-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lynks-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Lynks
- group: auth
  href: https://artifacts.apis.io/lynks/security/lynks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lynks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lynks.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lynks.com/?lang=en#prices
- group: start
  title: ''
  type: SignUp
  url: https://www.lynks.com/apply
- group: operate
  title: ''
  type: Support
  url: https://wa.me/201010616061
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lynks.com/returns
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lynks.com/privacy
created: '2026-12-23'
description: Lynks (لينكس) is a Cairo-based cross-border shopping service, backed by Y Combinator (Winter 2016), that lets customers in Egypt buy original products from global online stores. Shoppers paste a product link from any international store or browse curated deals, and Lynks buys the item, photographs it, and delivers it to their door in Egypt at one price in Egyptian pounds that includes international shipping, customs and VAT. The public site is a consumer storefront; no public developer API, documentation or developer portal is published.
image: https://www.lynks.com/og-lynks.png?v=global
layout: provider
modified: '2026-12-23'
name: Lynks
nav: Providers
network: true
overview: 'Lynks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Cross-Border Shopping, Shipping, and Logistics.


  Lynks'' developer surface includes pricing, signup flow, support, and 8 more developer resources.'
plans:
- name: Lynks Plans Pricing
  plan_count: 0
  slug: lynks-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Lynks Rate Limits
  slug: lynks-rate-limits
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
    base: 14.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.52
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lynks Domain Security
  slug: lynks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lynks
tags:
- Company
- E-Commerce
- Cross-Border Shopping
- Shipping
- Logistics
- Egypt
- Retail
website: https://www.lynks.com/
---
