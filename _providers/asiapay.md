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
  href: https://artifacts.apis.io/asiapay/hosts/asiapay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asiapay-hosts.yml
- group: other
  href: https://artifacts.apis.io/asiapay/vendors/asiapay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asiapay-vendors.yml
- group: build
  href: https://artifacts.apis.io/asiapay/packages/asiapay-packages.yml
  title: ''
  type: SDKs
  url: packages/asiapay-packages.yml
- group: build
  href: https://artifacts.apis.io/asiapay/packages/asiapay-packages.yml
  title: ''
  type: Packages
  url: packages/asiapay-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.asiapay.com/
- group: auth
  href: https://artifacts.apis.io/asiapay/security/asiapay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asiapay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://asiapay.com/
coverage:
  checked: '2026-10-27'
  detail: No machine‑readable API specification was found on the provider’s website or known subdomains.
  evidence:
  - status: 200
    url: https://www.asiapay.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: AsiaPay, founded in 2000, is a premier digital payment solution and technology vendor operating across Asia. It provides an integrated payment gateway enabling merchants to accept credit/debit cards, bank accounts, net banking, digital wallets, buy‑now‑pay‑later, and over‑the‑counter payments. Serving thousands of businesses, AsiaPay offers value‑added services, plugins for e‑commerce platforms, and comprehensive support, positioning itself as a trusted growth partner in the digital payments ecosystem.
layout: provider
modified: '2026-10-27'
name: AsiaPay
nav: Providers
network: true
overview: 'AsiaPay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fintech, Digital Payments, and Asia.


  AsiaPay''s developer surface includes documentation and 6 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.46
      facet: regulatory
      mean: 19.5
      score: 3.1
      weight: 0.15
    base: 7.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.26
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asiapay/asiapay-2026-11-03T121158.png
security:
- kind: domain-security
  name: AsiaPay Domain Security
  slug: asiapay-domain-security
  summary_line: TLSv1.3 · DMARC
slug: asiapay
tags:
- Company
- Payments
- Fintech
- Digital Payments
- Asia
website: https://asiapay.com/
---
