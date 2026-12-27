---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for AccountingQB, documented at the developer portal.
  name: AccountingQB API
  slug: accountingqb-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/accountingqb-com/plans/accountingqb-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/accountingqb-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/accountingqb-com/llms/accountingqb-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/accountingqb-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/accountingqb-com/well-known/accountingqb-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/accountingqb-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/accountingqb-com/hosts/accountingqb-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/accountingqb-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/accountingqb-com/vendors/accountingqb-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/accountingqb-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://accountingqb.com/security
- group: start
  title: ''
  type: Login
  url: https://accountingqb.com/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://accountingqb.com/changelog
- group: auth
  href: https://artifacts.apis.io/accountingqb-com/security/accountingqb-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accountingqb-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://accountingqb.com/
- group: docs
  title: ''
  type: APIReference
  url: https://accountingqb.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://accountingqb.com/demo
- group: operate
  title: ''
  type: Support
  url: https://accountingqb.com/contact
- group: company
  title: ''
  type: Blog
  url: https://accountingqb.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://accountingqb.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://accountingqb.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://accountingqb.com/privacy
- group: commercial
  href: https://artifacts.apis.io/accountingqb-com/terms/accountingqb-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/accountingqb-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/accountingqb-com/privacy/accountingqb-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/accountingqb-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/accountingqb-com/eligibility/accountingqb-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/accountingqb-com-eligibility.yml
coverage:
  checked: '2026-10-31'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on discovered hosts.
  evidence:
  - status: 404
    url: https://api.accountingqb.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: AccountingQB provides an AI‑powered interface to QuickBooks Online, enabling users to ask natural‑language questions about their finances, generate tax workpapers, and receive actionable insights. Built by founder Ryan Colkitt, the platform offers real‑time reconciliation, expense categorization, and financial forecasting without storing user data. It supports both cloud and desktop QuickBooks, integrates with Claude and other AI assistants, and emphasizes zero‑knowledge security with AES‑256‑GCM encryption.
image: https://accountingqb.com/og-image.png
layout: provider
modified: '2026-10-31'
name: AccountingQB
nav: Providers
network: true
overview: 'AccountingQB is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Artificial Intelligence, Bookkeeping, Financial Analysis, and Invoice Reconciliation.


  AccountingQB''s developer surface includes changelog, API reference, getting-started guide, support, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: AccountingQB Plans Pricing
  plan_count: 3
  slug: accountingqb-com-plans-pricing
random_paper: 2
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 29.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.73
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/accountingqb-com/accountingqb-com-2026-12-08T090855.png
security:
- kind: domain-security
  name: AccountingQB Domain Security
  slug: accountingqb-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: accountingqb-com
tags:
- Accounting
- Artificial Intelligence
- Bookkeeping
- Financial Analysis
- Invoice Reconciliation
- CPA Handoff
website: https://accountingqb.com/
---
