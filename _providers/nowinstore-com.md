---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: API for Now In Store services, documented on the help portal.
  name: Now In Store API
  slug: now-in-store-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/nowinstore-com/plans/nowinstore-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nowinstore-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/nowinstore-com/llms/nowinstore-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nowinstore-com-llms.txt
- group: other
  href: https://artifacts.apis.io/nowinstore-com/hosts/nowinstore-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nowinstore-com-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.nowinstore.com/portal/en/home
- group: start
  title: ''
  type: SignUp
  url: https://www.nowinstore.com/register
- group: docs
  title: ''
  type: Documentation
  url: https://help.nowinstore.com/
- group: auth
  href: https://artifacts.apis.io/nowinstore-com/security/nowinstore-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nowinstore-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nowinstore.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nowinstore.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.nowinstore.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nowinstore.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nowinstore.com/terms-of-service
coverage:
  detail: Docs are hosted on a JavaScript-rendered portal that cannot be read without a browser.
  evidence:
  - status: 200
    url: https://help.nowinstore.com/portal/en/home
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: Now In Store is a software company that provides productivity apps for online stores, including Foldsquare for creating printable PDF catalogs, line sheets, wholesale order sheets and barcode labels, and Flook for turning PDFs into interactive shoppable flipbooks. Both apps are available on the Shopify App Store and Flook is also on BigCommerce. The company serves over 30,000 online stores and offers free trials for its products.
image: https://www.nowinstore.com/og-cover.png
layout: provider
modified: '2026-11-19'
name: Now In Store
nav: Providers
network: true
overview: 'Now In Store is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Software-as-a-Service, Catalog, and Flipbooks.


  Now In Store''s developer surface includes support, signup flow, documentation, pricing, engineering blog, and 7 more developer resources.'
plans:
- name: Now In Store Plans Pricing
  plan_count: 8
  slug: nowinstore-com-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 22.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.04
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.0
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Now In Store Domain Security
  slug: nowinstore-com-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: nowinstore-com
tags:
- Company
- E-Commerce
- Software-as-a-Service
- Catalog
- Flipbooks
website: https://www.nowinstore.com/
---
