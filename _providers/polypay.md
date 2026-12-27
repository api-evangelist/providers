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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/polypay/hosts/polypay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/polypay-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.polypay.com/news/
- group: auth
  href: https://artifacts.apis.io/polypay/security/polypay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polypay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.polypay.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.polypay.com/solutions/
- group: operate
  title: ''
  type: Support
  url: https://www.polypay.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.polypay.com/privacy-policy/
coverage:
  checked: '2026-11-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 200
    url: https://www.polypay.com/connect/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: PolyPay provides merchant processing services across the United States, offering card terminals, virtual terminals, mobile payments, and point‑of‑sale integrations. Founded over a decade ago with offices in San Luis Obispo, CA and Columbus, OH, PolyPay emphasizes transparent fees, a Rate Lock Guarantee, and dedicated support to help businesses accept payments efficiently and securely.
layout: provider
modified: '2026-11-16'
name: PolyPay
nav: Providers
network: true
overview: 'PolyPay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Merchant Processing, Payment Terminals, Virtual Terminals, and Mobile Payments.


  PolyPay''s developer surface includes documentation, support, and 5 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 19.5
      score: 5.4
      weight: 0.15
    base: 9.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.03
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.0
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
security:
- kind: domain-security
  name: PolyPay Domain Security
  slug: polypay-domain-security
  summary_line: TLSv1.3 · HSTS
slug: polypay
tags:
- Payments
- Merchant Processing
- Payment Terminals
- Virtual Terminals
- Mobile Payments
- Point‑of‑Sale Systems
- Integration
website: https://www.polypay.com/
---
