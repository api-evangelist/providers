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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/handelsbanken/security/handelsbanken-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/handelsbanken-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/handelsbanken/well-known/handelsbanken-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/handelsbanken-security.txt
- group: agent
  href: https://artifacts.apis.io/handelsbanken/well-known/handelsbanken-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/handelsbanken-well-known.yml
- group: other
  href: https://artifacts.apis.io/handelsbanken/hosts/handelsbanken-hosts.yml
  title: ''
  type: Hosts
  url: hosts/handelsbanken-hosts.yml
- group: auth
  href: https://artifacts.apis.io/handelsbanken/security/handelsbanken-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/handelsbanken-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/handelsbanken/security/handelsbanken-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/handelsbanken-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://handelsbanken.se/
coverage:
  checked: '2026-10-15'
  detail: The Handelsbanken website returns only a JavaScript shell with no machine‑readable documentation.
  evidence:
  - status: 200
    url: https://handelsbanken.se/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-14'
description: Handelsbanken is a leading Swedish bank offering a wide range of financial services, including personal banking, corporate banking, loans, mortgages, and investment solutions. The bank emphasizes digital transformation and provides APIs for developers to integrate banking functionalities such as account information, transaction history, and payment initiation. As part of its commitment to open banking, Handelsbanken supports secure, standards‑based interfaces that enable fintechs and partners to build innovative financial applications while adhering to strong security and compliance standards.
layout: provider
modified: '2026-10-14'
name: Handelsbanken
nav: Providers
network: true
overview: Handelsbanken is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Finance, Sweden, and Open Banking.
random_paper: 38
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 20.4
      score: 12.6
      weight: 0.15
    base: 4.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.64
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 3.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/handelsbanken/handelsbanken-2026-12-08T213846.png
security:
- kind: domain-security
  name: Handelsbanken Domain Security
  slug: handelsbanken-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Handelsbanken Vulnerability Disclosure
  slug: handelsbanken-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: handelsbanken
tags:
- Banking
- Finance
- Sweden
- Open Banking
website: https://handelsbanken.se/
---
