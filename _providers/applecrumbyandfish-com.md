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
  href: https://artifacts.apis.io/applecrumbyandfish-com/llms/applecrumbyandfish-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/applecrumbyandfish-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/applecrumbyandfish-com/well-known/applecrumbyandfish-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/applecrumbyandfish-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/applecrumbyandfish-com/hosts/applecrumbyandfish-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/applecrumbyandfish-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/applecrumbyandfish-com/vendors/applecrumbyandfish-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/applecrumbyandfish-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/applecrumbyandfish-com/security/applecrumbyandfish-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/applecrumbyandfish-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://applecrumbyandfish.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://applecrumby.com/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://applecrumby.com/pages/terms-of-service
- group: company
  title: ''
  type: Blog
  url: https://applecrumby.com/blogs/news
- group: operate
  title: ''
  type: Contact
  url: https://applecrumby.com/pages/contact-us
- group: commercial
  href: https://artifacts.apis.io/applecrumbyandfish-com/terms/applecrumbyandfish-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/applecrumbyandfish-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/applecrumbyandfish-com/privacy/applecrumbyandfish-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/applecrumbyandfish-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/applecrumbyandfish-com/eligibility/applecrumbyandfish-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/applecrumbyandfish-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/applecrumbyandfish-com/ai-preferences/applecrumbyandfish-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/applecrumbyandfish-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/applecrumbyandfish-com/data-license/applecrumbyandfish-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/applecrumbyandfish-com-data-license.yml
created: '2026-10-21'
description: Apple operates an online storefront offering Apple‑branded merchandise and accessories through a Shopify‑powered e‑commerce site. The company showcases a range of products including apparel, gadgets, and lifestyle items, targeting Apple enthusiasts worldwide. Its web presence features integrated marketing tools, multilingual support, and a secure checkout experience, reflecting modern retail best practices.
image: http://applecrumby.com/cdn/shop/files/Applecrumby_Logo-2000px_2.png?v=1719336117
layout: provider
modified: '2026-10-21'
name: Apple
nav: Providers
network: true
overview: 'Apple is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Shopify, and Merchandise.


  Apple''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.56
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.6
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/applecrumbyandfish-com/applecrumbyandfish-com-2026-11-03T121034.png
security:
- kind: domain-security
  name: Apple Domain Security
  slug: applecrumbyandfish-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: applecrumbyandfish-com
tags:
- Company
- E-Commerce
- Retail
- Shopify
- Merchandise
website: https://applecrumbyandfish.com
---
