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
  href: https://artifacts.apis.io/intevacon/hosts/intevacon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intevacon-hosts.yml
- group: auth
  href: https://artifacts.apis.io/intevacon/security/intevacon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intevacon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://intevacon.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://intevacon.com/PrivacyPolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://intevacon.com/terms.aspx
- group: operate
  title: ''
  type: Contact
  url: https://intevacon.com/Contact
coverage:
  checked: '2026-11-15'
  detail: The site provides no developer documentation or API specifications.
  evidence:
  - status: 200
    url: https://intevacon.com/
  reason: no-developer-program
  state: none
created: '2026-11-15'
description: Intevacon Fleet Card Solutions LLC provides proprietary fleet card solutions for petroleum marketers, offering real‑time transaction authorization, billing, settlement, and a nationwide fuel network. The company emphasizes integrity, value, and confidence, serving over 198 K cardholders across 5 600+ active sites, and handling more than 290 M gallons of fuel annually. It aims to help customers grow their fleet card business with integrated control and reporting tools.
layout: provider
modified: '2026-11-15'
name: Intevacon Fleet Card Solutions LLC
nav: Providers
network: true
overview: Intevacon Fleet Card Solutions LLC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fleet Card, Petroleum, Payments, and Fuel Network.
random_paper: 7
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.01
      facet: regulatory
      mean: 19.5
      score: 6.1
      weight: 0.15
    base: 7.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.01
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intevacon/intevacon-2026-12-08T221013.png
security:
- kind: domain-security
  name: Intevacon Fleet Card Solutions LLC Domain Security
  slug: intevacon-domain-security
  summary_line: TLSv1.3 · DMARC
slug: intevacon
tags:
- Company
- Fleet Card
- Petroleum
- Payments
- Fuel Network
website: https://intevacon.com/
---
