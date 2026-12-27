---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Payment orchestration API documented on the developer portal.
  name: FreedomPay API
  slug: freedompay-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/freedompay/hosts/freedompay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freedompay-hosts.yml
- group: other
  href: https://artifacts.apis.io/freedompay/vendors/freedompay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freedompay-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.freedompay.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corporate.freedompay.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://corporate.freedompay.com/news/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.freedompay.com/
- group: auth
  href: https://artifacts.apis.io/freedompay/security/freedompay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freedompay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corporate.freedompay.com
coverage:
  checked: '2026-12-02'
  detail: Developer portal requires login before API documentation is accessible
  evidence:
  - status: 200
    url: https://portal.freedompay.com/Login.aspx
  reason: auth-required
  state: gated
created: '2026-12-02'
description: FreedomPay provides a flexible payment orchestration platform that connects merchants to thousands of payment solutions, POS systems, and digital services. Their cloud‑based technology enables real‑time transaction processing, omnichannel experiences, and advanced security features for enterprises worldwide. The company serves over 80 countries, handling billions of transactions annually while offering extensive integration capabilities and partner programs.
image: https://media-freedompay.s3.eu-west-1.amazonaws.com/wp-content/uploads/2024/11/freedompay_2024.png
layout: provider
modified: '2026-12-02'
name: Freedompay
nav: Providers
network: true
overview: Freedompay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Fintech, Payment Orchestration, and Enterprise.
random_paper: 28
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 19.5
      score: 5.4
      weight: 0.15
    base: 10.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.3
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freedompay/freedompay-2026-12-08T210747.png
security:
- kind: domain-security
  name: Freedompay Domain Security
  slug: freedompay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freedompay
tags:
- Payments
- Fintech
- Payment Orchestration
- Enterprise
website: https://corporate.freedompay.com
---
