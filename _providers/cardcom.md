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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/cardcom/hosts/cardcom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cardcom-hosts.yml
- group: other
  href: https://artifacts.apis.io/cardcom/vendors/cardcom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cardcom-vendors.yml
- group: build
  href: https://artifacts.apis.io/cardcom/packages/cardcom-packages.yml
  title: ''
  type: SDKs
  url: packages/cardcom-packages.yml
- group: build
  href: https://artifacts.apis.io/cardcom/packages/cardcom-packages.yml
  title: ''
  type: Packages
  url: packages/cardcom-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CardCom
- group: auth
  href: https://artifacts.apis.io/cardcom/security/cardcom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardcom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cardcom.solutions/
created: '2026-11-16'
description: Cardcom provides payment processing solutions and related services for merchants and financial institutions. The company offers a suite of APIs that enable integration of card payment acceptance, transaction management, reporting, and fraud detection. Cardcom’s platform supports multiple payment methods, currencies, and compliance standards, aiming to simplify payment workflows for businesses of all sizes. While the website currently experiences SSL handshake issues, the organization is listed as a payment technology provider.
layout: provider
modified: '2026-11-16'
name: Cardcom
nav: Providers
network: true
overview: Cardcom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fintech, and Merchant Services.
random_paper: 1
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 19.5
      score: 0.0
      weight: 0.15
    base: 5.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.69
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.1
    discoverability: 35.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cardcom Domain Security
  slug: cardcom-domain-security
  summary_line: TLSv1.3
slug: cardcom
tags:
- Company
- Payments
- Fintech
- Merchant Services
website: https://www.cardcom.solutions/
---
