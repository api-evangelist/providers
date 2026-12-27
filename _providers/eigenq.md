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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/eigenq/hosts/eigenq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eigenq-hosts.yml
- group: other
  href: https://artifacts.apis.io/eigenq/vendors/eigenq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eigenq-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.eigenq.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.eigenq.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.eigenq.com/client/signin
- group: docs
  title: ''
  type: Documentation
  url: https://dev.eigenq.com/
- group: auth
  href: https://artifacts.apis.io/eigenq/security/eigenq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eigenq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eigenq.com
- group: company
  title: ''
  type: About
  url: https://eigenq.com/about
- group: other
  title: ''
  type: Product
  url: https://eigenq.com/product
- group: other
  title: ''
  type: UseCases
  url: https://eigenq.com/use-cases
- group: operate
  title: ''
  type: Contact
  url: https://eigenq.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eigenq.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eigenq.com/privacy-policy
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://api.eigenq.com/mcp
  - status: 403
    url: https://dev.eigenq.com/mcp
  - status: 200
    url: https://eigenq.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: EigenQ is a quantum technology company delivering quantum‑ready security solutions for the quantum era. It develops hardware‑rooted, quantum‑safe platforms and services to protect data, communications, and infrastructure against future quantum threats. The company focuses on long‑lived data protection, quantum‑safe migration, and trusted execution for government, financial, and critical infrastructure sectors.
layout: provider
modified: '2026-11-30'
name: EigenQ
nav: Providers
network: true
overview: 'EigenQ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quantum, Security, Infrastructure, and Data Protection.


  EigenQ''s developer surface includes support, documentation, and 12 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.55
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 44.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EigenQ Domain Security
  slug: eigenq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eigenq
tags:
- Company
- Quantum
- Security
- Infrastructure
- Data Protection
website: https://eigenq.com
---
