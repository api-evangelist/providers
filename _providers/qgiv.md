---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Qgiv Agentic Access
  operation_count: 34
  slug: qgiv-agentic-access
  summary_line: 34 operations · 9 acting
api_count: 1
apis:
- baseURL: https://secure.qgiv.com/admin/api
  baseurl_source: declared
  description: Confirmed. Read and update organization and form settings.
  name: Qgiv Account Settings API
  slug: qgiv-account-settings-api
- baseURL: https://secure.qgiv.com/admin/api
  baseurl_source: declared
  description: Confirmed. Manage preset suggested-giving amounts.
  name: Qgiv Custom Amounts API
  slug: qgiv-custom-amounts-api
- baseURL: https://secure.qgiv.com/admin/api
  baseurl_source: declared
  description: Confirmed. Manage custom fields on a donation form.
  name: Qgiv Custom Fields API
  slug: qgiv-custom-fields-api
- baseURL: https://secure.qgiv.com/admin/api
  baseurl_source: declared
  description: Confirmed. Manage fundraising/ticketed events.
  name: Qgiv Events API
  slug: qgiv-events-api
- baseURL: https://secure.qgiv.com/admin/api
  baseurl_source: declared
  description: Confirmed. Manage export/report mappings to external systems.
  name: Qgiv Mappings API
  slug: qgiv-mappings-api
- baseURL: https://secure.qgiv.com/admin/api
  baseurl_source: declared
  description: Confirmed. Read-only reporting on recurring donation schedules.
  name: Qgiv Recurring API
  slug: qgiv-recurring-api
- baseURL: https://secure.qgiv.com/admin/api
  baseurl_source: declared
  description: Confirmed. Read-only reporting on refunds.
  name: Qgiv Refunds API
  slug: qgiv-refunds-api
- baseURL: https://secure.qgiv.com/admin/api
  baseurl_source: declared
  description: Confirmed. Read-only reporting on peer-to-peer registrations.
  name: Qgiv Registrations API
  slug: qgiv-registrations-api
- baseURL: https://secure.qgiv.com/admin/api
  baseurl_source: declared
  description: Confirmed. Read-only reporting on monthly processing statements.
  name: Qgiv Statements API
  slug: qgiv-statements-api
- baseURL: https://secure.qgiv.com/admin/api
  baseurl_source: declared
  description: Confirmed. Read-only reporting on donation transactions.
  name: Qgiv Transactions API
  slug: qgiv-transactions-api
artifact_total: 29
collections:
- collection_type: open
  name: Qgiv Account Settings API
  slug: open-qgiv-account-settings-api
- collection_type: open
  name: Qgiv Account Settings Custom Amounts API
  slug: open-qgiv-custom-amounts-api
- collection_type: open
  name: Qgiv Account Settings Custom Fields API
  slug: open-qgiv-custom-fields-api
- collection_type: open
  name: Qgiv Account Settings Events API
  slug: open-qgiv-events-api
- collection_type: open
  name: Qgiv Account Settings Mappings API
  slug: open-qgiv-mappings-api
- collection_type: open
  name: Qgiv Account Settings Recurring API
  slug: open-qgiv-recurring-api
- collection_type: open
  name: Qgiv Account Settings Refunds API
  slug: open-qgiv-refunds-api
- collection_type: open
  name: Qgiv Account Settings Registrations API
  slug: open-qgiv-registrations-api
- collection_type: open
  name: Qgiv Account Settings Statements API
  slug: open-qgiv-statements-api
- collection_type: open
  name: Qgiv Account Settings Transactions API
  slug: open-qgiv-transactions-api
- collection_type: open
  name: Qgiv API
  slug: open-qgiv
common:
- group: agent
  href: https://artifacts.apis.io/qgiv/agentic-access/qgiv-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qgiv-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/qgiv/security/qgiv-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/qgiv-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/qgiv/security/qgiv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qgiv-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/qgiv/authentication/qgiv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qgiv-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/qgiv
- group: company
  title: ''
  type: Website
  url: https://www.qgiv.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.qgiv.com/api/
- group: commercial
  href: https://artifacts.apis.io/qgiv/plans/qgiv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qgiv-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/qgiv/rate-limits/qgiv-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qgiv-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/qgiv/finops/qgiv-finops.yml
  title: ''
  type: FinOps
  url: finops/qgiv-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.qgiv.com/blog/feed/
created: '2026-07-03'
description: Qgiv (now Bloomerang Fundraising) is an online donation, event registration, peer-to-peer fundraising, and payment processing platform for nonprofits, faith-based organizations, and schools. Qgiv was acquired by Bloomerang in January 2024 and now operates as Bloomerang's giving platform; the legacy Qgiv API documentation lives at qgiv.com/api and remains the documented programmatic surface for existing Qgiv forms and accounts. The API is a token-authenticated, form-scoped REST-style service at secure.qgiv.com/admin/api that accepts XML or JSON input and returns XML or JSON based on the URL extension, covering transactions, recurring donations, refunds, peer-to-peer registrations, events, account settings, custom fields, custom amounts, statements, and report mappings.
finops:
- has_sources: true
  method: generated
  name: Qgiv Finops
  primary_unit: ''
  service_category: Nonprofit Fundraising and Payments
  slug: qgiv-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qgiv.png
layout: provider
modified: '2026-07-03'
name: Qgiv
nav: Providers
network: true
overview: 'Qgiv publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account Settings API, Custom Amounts API, Custom Fields API, and 7 more. Tagged areas include Non-Profit, Fundraising, Donations, Payments, and Peer-to-Peer.


  The Qgiv catalog on APIs.io includes 1 Spectral governance ruleset.


  Qgiv''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Qgiv Plans Pricing
  plan_count: 4
  slug: qgiv-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: Qgiv Rate Limits
  slug: qgiv-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Qgiv API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: qgiv-rules
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.36
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 43.9
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 26.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/qgiv/qgiv-2026-09-02T152432.png
security:
- kind: authentication
  name: Qgiv Authentication
  slug: qgiv-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Qgiv Domain Security
  slug: qgiv-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Qgiv Trust Center
  slug: qgiv-trust-center
  summary_line: SOC 2, ISO 27001
slug: qgiv
tags:
- Non-Profit
- Fundraising
- Donations
- Payments
- Peer-to-Peer
- Event
- Bloomerang
website: https://www.qgiv.com/
---
