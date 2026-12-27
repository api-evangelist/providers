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
- group: auth
  href: https://artifacts.apis.io/craftable/security/craftable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/craftable-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://craftable.com/
- group: start
  title: ''
  type: Login
  url: https://app.craftable.com/signin
- group: start
  title: ''
  type: Signup
  url: https://craftable.com/request-demo
- group: operate
  title: ''
  type: Support
  url: https://craftable.com/customer-care
- group: docs
  title: Help Center
  type: Documentation
  url: https://support.craftable.com/hc/en-us
- group: build
  title: ''
  type: Integrations
  url: https://craftable.com/integrations
- group: company
  title: ''
  type: Partners
  url: https://craftable.com/partners
- group: company
  title: ''
  type: Blog
  url: https://craftable.com/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getcraftable
created: '2026-06-02'
description: Craftable is hospitality's back-office software platform for restaurants, bars, hotels, and resorts, originally known for its Bevager and Foodager products, that connects purchasing, inventory, recipes, and accounts payable with accounting and sales data. Its suite spans Intelligent Ordering (eProcurement), AP Automation with Invoice AI, Inventory and Recipe Management, and Daily Actionable Insights, plus AI features such as Operator AI and the Crafty in-app assistant. Craftable is SOC 2 compliant and SSO-capable, with more than 1,000 POS, EDI, and vendor/API integrations spanning systems such as Toast, Square, Lightspeed, Clover, SpotOn, TouchBistro, Aloha by NCR Voyix, Restaurant365, Sage Intacct, Oracle NetSuite, Acumatica, QuickBooks, and Xero. Craftable does not publish a public self-service developer portal, API documentation, or SDKs; integrations are delivered through its implementation team during onboarding, and API access to a connected platform is provisioned by
  requesting a scoped API key from that platform's support team.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/craftable.png
layout: provider
modified: '2026-07-25'
name: Craftable
nav: Providers
network: true
overview: 'Craftable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Back Office, Inventory, Procurement, and Invoices.


  Craftable''s developer surface includes signup flow, support, documentation, engineering blog, and 6 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 10.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.43
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/craftable/craftable-2026-06-20T175211.png
security:
- kind: domain-security
  name: Craftable Domain Security
  slug: craftable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: craftable
tags:
- Restaurant
- Back Office
- Inventory
- Procurement
- Invoices
- Accounting
- Hospitality
- Recipe Management
- Accounts Payable
- Point-of-Sale
website: https://craftable.com/
---
