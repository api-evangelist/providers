---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
- group: commercial
  href: https://artifacts.apis.io/tank-payments/plans/tank-payments-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tank-payments-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tank-payments/conformance/tank-payments-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tank-payments-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tank-payments/llms/tank-payments-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tank-payments-llms.txt
- group: auth
  href: https://artifacts.apis.io/tank-payments/well-known/tank-payments-sandbox-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tank-payments-sandbox-security.txt
- group: auth
  href: https://artifacts.apis.io/tank-payments/well-known/tank-payments-dashboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tank-payments-dashboard-security.txt
- group: agent
  href: https://artifacts.apis.io/tank-payments/well-known/tank-payments-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tank-payments-well-known.yml
- group: other
  href: https://artifacts.apis.io/tank-payments/hosts/tank-payments-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tank-payments-hosts.yml
- group: build
  href: https://artifacts.apis.io/tank-payments/integrations/tank-payments-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tank-payments-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tank-payments/vendors/tank-payments-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tank-payments-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tank-payments/security/tank-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tank-payments-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tankpayments.com/
- group: operate
  title: ''
  type: Support
  url: https://help.tankpayments.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.tankpayments.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tankpayments.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tankpayments.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tank-payments/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/TankPayments
created: '2026-12-24'
description: Tank Payments (Y Combinator-backed) builds financial infrastructure for freight. Its platform offers instant carrier payments, payables and receivables automation, financial accounts and banking, a digital wallet, driver pay, a fuel card manager and integrated fuel, and a commercial Visa card for carriers. It also serves factors, brokers and freight platforms that embed payments. Tank says its goal is to help freight businesses get paid faster, cut manual work and manage cash flow. No public developer documentation or API reference was found on its site.
image: https://cdn.prod.website-files.com/690e6b9dafecb3fcfc773907/6ad7b4d595791e75a11d8c0d_og-image.png
layout: provider
modified: '2026-12-24'
name: Tank Payments
nav: Providers
network: true
overview: 'Tank Payments is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Freight, Logistics, and Fintech.


  Tank Payments'' developer surface includes support and 16 more developer resources.'
plans:
- name: Tank Payments Plans Pricing
  plan_count: 1
  slug: tank-payments-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Tank Payments Rate Limits
  slug: tank-payments-rate-limits
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.58
      facet: regulatory
      mean: 19.5
      score: 23.4
      weight: 0.15
    base: 16.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.45
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tank Payments Domain Security
  slug: tank-payments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tank-payments
tags:
- Company
- Payments
- Freight
- Logistics
- Fintech
- Payables Automation
- Receivables Automation
- Fuel Cards
website: https://www.tankpayments.com/
---
