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
api_count: 0
artifact_total: 2
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://polarfi.com/help/topics/getting-started
- group: commercial
  href: https://artifacts.apis.io/polarfi-com/plans/polarfi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/polarfi-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/polarfi-com/hosts/polarfi-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/polarfi-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/polarfi-com/integrations/polarfi-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/polarfi-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/polarfi-com/vendors/polarfi-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/polarfi-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://polarfi.com/help/topics/security
- group: auth
  href: https://artifacts.apis.io/polarfi-com/security/polarfi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polarfi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.polarfi.com
- group: commercial
  title: ''
  type: Pricing
  url: https://polarfi.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://polarfi.com/help
- group: company
  title: ''
  type: Blog
  url: https://polarfi.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://info.polarfi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://info.polarfi.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/polarfihq/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/polarfihq
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://info.polarfi.com/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://info.polarfi.com/privacy
coverage:
  checked: '2026-12-23'
  detail: Polar (GoldenBasis, Inc.) ships only a consumer iOS/Android app for USD earners; its site, help center, terms and privacy policy name no API, SDK or developer program, polarfi.com/developers renders a "Page not found" shell, and api.polarfi.com serves no published contract.
  evidence:
  - status: 200
    url: https://polarfi.com/
  - status: 200
    url: https://polarfi.com/developers
  - status: 200
    url: https://info.polarfi.com/terms
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Polar (a product of GoldenBasis, Inc.) is a consumer mobile app that gives freelancers, remote workers and other people earning U.S. dollars outside the United States a USD account with U.S. ACH and wire details. Users receive earnings from payroll providers, freelancing platforms, marketplaces and payment apps, then convert and withdraw to local bank accounts, mobile money or stablecoins, and can hold balances in a variable-rate USD savings product. Regulated services are provided through licensed partners. Polar publishes no public API or developer program.
layout: provider
modified: '2026-12-23'
name: Polar
nav: Providers
network: true
overview: 'Polar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Freelancer Banking, Foreign Exchange, Savings Account, and Crypto Transfers.


  Polar''s developer surface includes getting-started guide, pricing, support, engineering blog, and 13 more developer resources.'
plans:
- name: Polar Plans Pricing
  plan_count: 4
  slug: polarfi-com-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 20.4
      score: 18.3
      weight: 0.15
    base: 19.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.32
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 44.6
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Polar Domain Security
  slug: polarfi-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: polarfi-com
tags:
- Company
- Freelancer Banking
- Foreign Exchange
- Savings Account
- Crypto Transfers
- International Earners
- Fintech
- Mobile App
website: https://www.polarfi.com
---
