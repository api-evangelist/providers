---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API-key access to TOKIUM契約管理 (TOKIUM Contract Management) data from external systems. The help center says a user-issued key (prefix ktk_, up to 10 per user, no expiry, scoped to the issuing user's pe
  name: TOKIUM Contract Management API
  slug: tokium-contract-management-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/tokium/plans/tokium-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tokium-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tokium/conventions/tokium-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tokium-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tokium/authentication/tokium-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tokium-authentication.yml
- group: other
  href: https://artifacts.apis.io/tokium/hosts/tokium-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tokium-hosts.yml
- group: build
  href: https://artifacts.apis.io/tokium/integrations/tokium-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tokium-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tokium/vendors/tokium-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tokium-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://corp.tokium.jp/
- group: auth
  href: https://artifacts.apis.io/tokium/security/tokium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tokium-domain-security.yml
- group: other
  title: ''
  type: ProductPage
  url: https://www.keihi.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.keihi.com/cooperation/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.keihi.com/price/
- group: operate
  title: ''
  type: Support
  url: https://support.keihi.com/ja
- group: operate
  title: ''
  type: Contact
  url: https://corp.tokium.jp/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.keihi.com/column/
- group: company
  title: ''
  type: Newsroom
  url: https://corp.tokium.jp/news/
- group: company
  title: ''
  type: About
  url: https://corp.tokium.jp/company/about/
- group: other
  title: ''
  type: Leadership
  url: https://corp.tokium.jp/ir/management/message/
- group: company
  title: ''
  type: PressKit
  url: https://corp.tokium.jp/press-kit/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://terms.tokium.jp/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corp.tokium.jp/privacy/
- group: auth
  title: ''
  type: Security
  url: https://corp.tokium.jp/security/
- group: other
  title: ''
  type: X
  url: https://twitter.com/TOKIUM1
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/tokium1/
coverage:
  checked: '2026-12-25'
  detail: TOKIUM's help center article on issuing API keys for TOKIUM契約管理 (keys prefixed ktk_) describes contract, folder and counterparty operations but states the API specification and MCP integration method are not currently published; no OpenAPI, GraphQL or MCP contract was found on keihi.com or tokium.jp hosts.
  evidence:
  - status: 200
    url: https://support.keihi.com/tokium-contract/api-key
  - status: 403
    url: https://support.keihi.com/mcp
  - status: 200
    url: https://corp.tokium.jp/
  reason: customer-only-docs
  state: gated
created: '2026-12-23'
description: TOKIUM Inc. (株式会社TOKIUM), founded in 2012 and headquartered in Ginza, Tokyo, is a Japanese back-office SaaS company that provides an accounting AI agent (経理AIエージェント TOKIUM) along with cloud services for expense reimbursement (TOKIUM経費精算), invoice receipt and payment, invoice issuing, electronic bookkeeping-law document storage and lease accounting. Its product site keihi.com lists integrations with external services, and the company holds Privacy Mark, ISO/IEC 27001 and ISO/IEC 27017 certifications.
image: https://www.keihi.com/app/uploads/2025/05/23095721/ogp_keiriAIagent.jpg
layout: provider
modified: '2026-12-25'
name: TOKIUM
nav: Providers
network: true
overview: 'TOKIUM is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, Expense Management, Invoicing, and Fintech.


  TOKIUM''s developer surface includes authentication, pricing, support, engineering blog, and 19 more developer resources.'
plans:
- name: TOKIUM Plans Pricing
  plan_count: 1
  slug: tokium-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: TOKIUM Rate Limits
  slug: tokium-rate-limits
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 21.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.04
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 60.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TOKIUM Authentication
  slug: tokium-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TOKIUM Domain Security
  slug: tokium-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tokium
tags:
- Company
- Accounting
- Expense Management
- Invoicing
- Fintech
- Software-as-a-Service
- Artificial Intelligence
- Japan
website: https://corp.tokium.jp/
---
