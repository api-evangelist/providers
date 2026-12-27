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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/udhaar-app/plans/udhaar-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/udhaar-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/udhaar-app/well-known/udhaar-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/udhaar-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/udhaar-app/hosts/udhaar-app-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/udhaar-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/udhaar-app/vendors/udhaar-app-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/udhaar-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/udhaar-app/security/udhaar-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/udhaar-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://udhaar.pk/
- group: company
  title: ''
  type: Blog
  url: https://udhaar.pk/blog/
- group: operate
  title: ''
  type: Support
  url: https://udhaar.pk/contact-us/
- group: operate
  title: ''
  type: HelpCenter
  url: https://udhaar.pk/faqs/
- group: start
  title: ''
  type: Login
  url: https://web.udhaar.pk/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://udhaar.pk/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://udhaar.pk/terms-of-use/
coverage:
  checked: '2026-12-24'
  detail: udhaar.pk is a WordPress marketing site for the Udhaar Book khata app with no developer, API or docs pages; api.udhaar.pk answers 404 at its root, and the only machine endpoint advertised (a WordPress MCP plugin at /wp-json/mcp/mcp-oauth-server via /.well-known/oauth-protected-resource) returns 401 and documents no tools.
  evidence:
  - status: 200
    url: https://udhaar.pk/
  - status: 200
    url: https://udhaar.pk/faqs/
  - status: 404
    url: https://api.udhaar.pk/
  - status: 404
    url: https://udhaar.pk/llms.txt
  - status: 401
    url: https://udhaar.pk/wp-json/mcp/mcp-oauth-server
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Udhaar (Udhaar Book) is a Y Combinator-backed Pakistani fintech based in Karachi that makes a digital khata (credit ledger) and small-business management app for Android, iOS and the web. Merchants record customer credit and cash transactions, manage staff, stock, invoices and point-of-sale sales, send and request IBFT and wallet payments through payment links, and earn commission selling mobile easyload, bill payments and vouchers. Udhaar does not publish a public developer API or developer documentation.
image: https://udhaar.pk/wp-content/uploads/2022/08/salesandExpenses.png
layout: provider
modified: '2026-12-24'
name: Udhaar
nav: Providers
network: true
overview: 'Udhaar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Bookkeeping, Small Business, and Payments.


  Udhaar''s developer surface includes engineering blog, support, and 10 more developer resources.'
plans:
- name: Udhaar Plans Pricing
  plan_count: 1
  slug: udhaar-app-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Udhaar Rate Limits
  slug: udhaar-app-rate-limits
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 19.5
      score: 12.9
      weight: 0.15
    base: 15.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.17
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Udhaar Domain Security
  slug: udhaar-app-domain-security
  summary_line: TLSv1.3
slug: udhaar-app
tags:
- Company
- Fintech
- Bookkeeping
- Small Business
- Payments
- Pakistan
- Mobile App
website: https://udhaar.pk/
---
