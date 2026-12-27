---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: other
  href: https://artifacts.apis.io/securenet/hosts/securenet-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/securenet-hosts.yml
- group: other
  title: Worldpay
  type: Successor
  url: https://www.worldpay.com/
coverage:
  checked: '2026-12-24'
  detail: SecureNet Payment Systems was absorbed into Worldpay after the December 2014 acquisition; securenet.com is still registered (MarkMonitor, Akamai DNS) but publishes no A record and www.securenet.com is NXDOMAIN, so no site, docs or API host exists to probe.
  evidence:
  - status: NOERROR, no A record
    url: dns:securenet.com
  - status: NXDOMAIN
    url: dns:www.securenet.com
  - status: 0
    url: https://www.securenet.com/
  - status: 0
    url: https://securenet.com/
  reason: defunct
  state: none
created: '2026-12-21'
description: SecureNet (SecureNet Payment Systems) was an Austin, Texas payment gateway that sold partners and developers a single payments API stack for point-of-sale, ecommerce and mobile card acceptance, resold to merchants through integrated software partners. Worldpay agreed to acquire it from Sterling Partners in November 2014 and closed the deal in December 2014; the gateway was absorbed into Worldpay (itself later acquired by FIS). The securenet.com domain is still registered but no longer resolves to a website, so there is no live SecureNet API surface today.
layout: provider
modified: '2026-12-24'
name: SecureNet
nav: Providers
network: true
overview: SecureNet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Payment Gateway, Fintech, and Acquired.
random_paper: 14
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 3
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
    - owner: catalog
      reason: never_enriched
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: securenet
tags:
- Company
- Payments
- Payment Gateway
- Fintech
- Acquired
- Defunct
---
