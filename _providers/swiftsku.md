---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/swiftsku/plans/swiftsku-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swiftsku-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/swiftsku/hosts/swiftsku-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/swiftsku-hosts.yml
- group: build
  href: https://artifacts.apis.io/swiftsku/integrations/swiftsku-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/swiftsku-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/swiftsku/vendors/swiftsku-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/swiftsku-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SwiftSku
- group: auth
  href: https://artifacts.apis.io/swiftsku/security/swiftsku-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swiftsku-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.swiftsku.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.swiftsku.com/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.swiftsku.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.swiftsku.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.swiftsku.com/sign-up
- group: operate
  title: ''
  type: Support
  url: https://www.swiftsku.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.swiftsku.com/product-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.swiftsku.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.swiftsku.com/privacy-choices
coverage:
  checked: '2026-12-24'
  detail: SwiftSku sells a c-store back-office app with POS connections, but its site (home, pricing, get-started, product terms) publishes no API docs, developer portal or spec, api.swiftsku.com answers only the text "SwiftSku!" at its root, and its GitHub org has no public repos.
  evidence:
  - status: 200
    url: https://www.swiftsku.com/
  - status: 200
    url: https://api.swiftsku.com/
  - status: 404
    url: https://swiftsku.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: SwiftSku provides back‑office software solutions for independent convenience stores in the United States. Its platform connects to point‑of‑sale systems and offers a mobile app for real‑time transaction monitoring, remote price updates, sales analytics, and loyalty program management. The service includes multilingual customer support in English, Hindi, and Gujarati and is offered through basic and standard subscription plans.
layout: provider
modified: '2026-12-24'
name: SwiftSku
nav: Providers
network: true
overview: 'SwiftSku is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Back Office Software, Convenience Stores, Mobile App, Business Intelligence, and Loyalty Program.


  SwiftSku''s developer surface includes getting-started guide, pricing, engineering blog, signup flow, support, and 10 more developer resources.'
plans:
- name: SwiftSku Plans Pricing
  plan_count: 2
  slug: swiftsku-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 19.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.17
  coverage:
    artifact_dirs: 7
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 44.6
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SwiftSku Domain Security
  slug: swiftsku-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swiftsku
tags:
- Back Office Software
- Convenience Stores
- Mobile App
- Business Intelligence
- Loyalty Program
- Multilingual Support
- Point-of-Sale
- Retail
website: https://www.swiftsku.com/
---
