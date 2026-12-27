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
api_count: 1
apis:
- description: API documentation is provided at the developer portal but no machine‑readable contract was found.
  name: Sendpayments API
  slug: sendpayments-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/sendpayments/vendors/sendpayments-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sendpayments-vendors.yml
- group: agent
  href: https://artifacts.apis.io/sendpayments/llms/sendpayments-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendpayments-llms.txt
- group: other
  href: https://artifacts.apis.io/sendpayments/hosts/sendpayments-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sendpayments-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sendpayments.com/
- group: operate
  title: ''
  type: Support
  url: https://supportportal.sendpayments.com/help-center
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sendpayments.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.sendpayments.com/
- group: auth
  href: https://artifacts.apis.io/sendpayments/security/sendpayments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendpayments-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sendpayments.com
coverage:
  checked: '2026-12-21'
  detail: Developer portal provides HTML docs but no OpenAPI or other machine‑readable contract was discovered.
  evidence:
  - status: 404
    url: https://developer.sendpayments.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Sendpayments provides a global payments platform enabling individuals and businesses to send, receive, and manage cross‑border payments securely and efficiently. The company offers personal, business, enterprise and partnership solutions, with multi‑currency wallets, API integration, and compliance with Australian financial regulations. It serves over 200 brands and 1,700 law firms, having processed more than $5 billion in transactions since 2021, and emphasizes human‑powered support and robust security.
image: https://sendpayments.com/wp-content/uploads/2025/11/Send-Payments_2025_Logo_RGB_Lockup_Burgundy@2x-1.png
layout: provider
modified: '2026-12-21'
name: Sendpayments
nav: Providers
network: true
overview: 'Sendpayments is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fintech, and International.


  Sendpayments'' developer surface includes support, documentation, and 7 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 19.5
      score: 6.3
      weight: 0.15
    base: 11.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.5
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sendpayments Domain Security
  slug: sendpayments-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sendpayments
tags:
- Company
- Payments
- Fintech
- International
website: https://sendpayments.com
---
