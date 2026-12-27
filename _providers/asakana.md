---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/asakana/hosts/asakana-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asakana-hosts.yml
- group: build
  href: https://artifacts.apis.io/asakana/integrations/asakana-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/asakana-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/asakana/vendors/asakana-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asakana-vendors.yml
- group: auth
  href: https://artifacts.apis.io/asakana/security/asakana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asakana-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.asakana.co/
- group: company
  title: ''
  type: About
  url: https://www.asakana.co/about
- group: company
  title: ''
  type: Newsroom
  url: https://www.asakana.co/media
- group: start
  title: ''
  type: Login
  url: https://www.asakana.co/login
- group: operate
  title: ''
  type: Support
  url: https://www.asakana.co/get-demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.asakana.co/privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.asakana.co/terms-of-service.html
coverage:
  checked: '2026-12-09'
  detail: Asakana's site (www.asakana.co) is a Next.js marketing site whose sitemap lists only home, about, media, get-demo and get-quote; there is no developer docs host, /pricing, /integrations and /llms.txt return 404, api.asakana.co and docs.asakana.co do not resolve, and integrations with QuickBooks Online, Sage Intacct and Zoho Inventory are run on the customer's behalf rather than offered as an API.
  evidence:
  - status: 200
    url: https://www.asakana.co/
  - status: 200
    url: https://www.asakana.co/sitemap.xml
  - status: 404
    url: https://www.asakana.co/integrations
  - status: 404
    url: https://www.asakana.co/llms.txt
  - status: 0
    url: https://api.asakana.co/
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: 'Asakana (YC F26) is a San Francisco company that automates manual sales and back-office work for food distributors: order entry, credits and returns, upsell offers, cutoff reminders, collections and PO creation. Its AI reads orders arriving as texts, spreadsheets, PDFs and handwritten notes, learns each customer''s habits and product shorthand, and writes draft orders into the distributor''s existing ERP or accounting system such as QuickBooks Online, Sage Intacct or Zoho Inventory. Asakana publishes no public API, developer documentation or SDK.'
image: https://asakana.co/opengraph-image-pwu6ef
layout: provider
modified: '2026-12-09'
name: Asakana
nav: Providers
network: true
overview: 'Asakana is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Distribution, Order Automation, Artificial Intelligence, and Wholesale.


  Asakana''s developer surface includes support and 10 more developer resources.'
plans:
- name: Asakana Plans Pricing
  plan_count: 0
  slug: asakana-plans-pricing
random_paper: 0
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 11.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.57
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Asakana Domain Security
  slug: asakana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: asakana
tags:
- Company
- Food Distribution
- Order Automation
- Artificial Intelligence
- Wholesale
- ERP Integration
- Y Combinator
website: https://www.asakana.co/
---
