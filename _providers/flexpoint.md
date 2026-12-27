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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/flexpoint/plans/flexpoint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flexpoint-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/flexpoint/hosts/flexpoint-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/flexpoint-hosts.yml
- group: other
  href: https://artifacts.apis.io/flexpoint/vendors/flexpoint-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/flexpoint-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://www.getflexpoint.com/product/sandbox
- group: company
  title: ''
  type: Newsroom
  url: https://www.getflexpoint.com/company/news
- group: other
  title: ''
  type: Leadership
  url: https://www.getflexpoint.com/team/wes
- group: auth
  href: https://artifacts.apis.io/flexpoint/security/flexpoint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flexpoint-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getflexpoint.com
- group: other
  title: ''
  type: Product
  url: https://www.getflexpoint.com/product
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getflexpoint.com/product/plans
- group: operate
  title: ''
  type: Support
  url: https://www.getflexpoint.com/company/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.getflexpoint.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getflexpoint.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getflexpoint.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.getflexpoint.com/company/security
- group: auth
  href: https://artifacts.apis.io/flexpoint/security/flexpoint-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flexpoint-trust-center.yml
- group: design
  href: https://artifacts.apis.io/flexpoint/conformance/flexpoint-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flexpoint-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flexpoint/llms/flexpoint-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flexpoint-llms.txt
- group: commercial
  href: https://artifacts.apis.io/flexpoint/terms/flexpoint-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flexpoint-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flexpoint/privacy/flexpoint-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flexpoint-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flexpoint/compliance/flexpoint-compliance.yml
  title: ''
  type: Attestations
  url: compliance/flexpoint-compliance.yml
- group: other
  href: https://artifacts.apis.io/flexpoint/eligibility/flexpoint-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flexpoint-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flexpoint/ai-preferences/flexpoint-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flexpoint-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flexpoint/data-license/flexpoint-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flexpoint-data-license.yml
coverage:
  checked: '2026-12-19'
  detail: The FlexPoint website contains product information but no machine‑readable API specification or developer portal.
  evidence:
  - status: 200
    url: https://flexpoint.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: 'FlexPoint is an AI-native billing and accounts receivable (AR) platform built specifically for managed service providers (MSPs). It automates the invoice-to-cash lifecycle across five jobs: Sync (pull billing data from PSA and accounting systems), Send (issue invoices), Collect (chase and recover overdue invoices), Process (card and ACH payments including Same-Day ACH and AutoPay), and Reconcile (match deposits to the general ledger via GL Connect). FlexPoint''s AR Agents autonomously send payment reminders, follow up on overdue invoices, and surface collection priorities. The platform integrates with the accounting, ERP, PSA, quoting, and automation tools MSPs already run (QuickBooks, Xero, Sage Intacct, NetSuite, Business Central, ConnectWise, HaloPSA, Autotask, SuperOps, Quoter, QuoteWerks, Rewst, DataGate) and offers API access for custom integrations. FlexPoint is backed by Foundry Group and Techstars.'
image: https://cdn.prod.website-files.com/69ef8b6cd862368a6d41227b/6a1f38cf17e2844bed866a79_Open%20Graph%20FlexPoint.png
layout: provider
modified: '2026-07-19'
name: FlexPoint
nav: Providers
network: true
overview: 'FlexPoint is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Billing, and Accounts Receivable.


  FlexPoint''s developer surface includes sandbox, pricing, support, engineering blog, and 20 more developer resources.'
plans:
- name: FlexPoint Plans Pricing
  plan_count: 3
  slug: flexpoint-plans-pricing
random_paper: 25
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 19.5
      score: 25.1
      weight: 0.15
    base: 27.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.31
  coverage:
    artifact_dirs: 19
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 28.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flexpoint/flexpoint-2026-07-25T214752.png
security:
- kind: domain-security
  name: FlexPoint Domain Security
  slug: flexpoint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: FlexPoint Trust Center
  slug: flexpoint-trust-center
  summary_line: PCI DSS Level 1
slug: flexpoint
tags:
- Company
- Fintech
- Payments
- Billing
- Accounts Receivable
- MSP
- Invoicing
- ACH
- Reconciliation
- AI Agents
website: https://www.getflexpoint.com
---
