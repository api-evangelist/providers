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
  href: https://artifacts.apis.io/fena/hosts/fena-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fena-hosts.yml
- group: other
  href: https://artifacts.apis.io/fena/vendors/fena-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fena-vendors.yml
- group: build
  href: https://artifacts.apis.io/fena/packages/fena-packages.yml
  title: ''
  type: SDKs
  url: packages/fena-packages.yml
- group: build
  href: https://artifacts.apis.io/fena/packages/fena-packages.yml
  title: ''
  type: Packages
  url: packages/fena-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.fena.co/useful/security
- group: auth
  href: https://artifacts.apis.io/fena/security/fena-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fena-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fena.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://toolkit-docs.fena.co/
- group: docs
  title: ''
  type: Documentation
  url: https://toolkit-docs.fena.co/
- group: operate
  title: ''
  type: Support
  url: https://help.fena.co/support/home
- group: company
  title: ''
  type: Blog
  url: https://www.fena.co/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fena-co
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fena.co/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fena.co/useful/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fena.co/useful/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/fena/terms/fena-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fena-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fena/privacy/fena-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fena-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/fena/data-license/fena-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fena-data-license.yml
created: '2026-10-20'
description: Fena Labs Ltd provides Open Banking payment solutions, enabling merchants to accept bank‑to‑bank transfers, instant payments, and recurring payments via APIs, plugins, and a mobile app. Their platform offers transparent pricing, real‑time transaction monitoring, and tools for finance teams, serving over 2,500 UK merchants with high‑speed, low‑cost payments.
image: https://framerusercontent.com/images/MOvni85FmOjGqmlH2HcEhN80eeY.png
layout: provider
modified: '2026-10-20'
name: Fena Labs Ltd
nav: Providers
network: true
overview: 'Fena Labs Ltd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Open Banking, and Fintech.


  Fena Labs Ltd''s developer surface includes documentation, support, engineering blog, pricing, and 14 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 20.4
      score: 13.2
      weight: 0.15
    base: 19.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.47
  coverage:
    artifact_dirs: 14
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 39.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fena/fena-2026-11-03T131927.png
security:
- kind: domain-security
  name: Fena Labs Ltd Domain Security
  slug: fena-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fena
tags:
- Company
- Payments
- Open Banking
- Fintech
website: https://fena.co/
---
