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
  href: https://artifacts.apis.io/powertranz/hosts/powertranz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/powertranz-hosts.yml
- group: other
  href: https://artifacts.apis.io/powertranz/vendors/powertranz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/powertranz-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://powertranzepx.statuspage.io/
- group: auth
  href: https://artifacts.apis.io/powertranz/security/powertranz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/powertranz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://powertranz.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://powertranz.com/developers?hsLang=en
- group: docs
  title: ''
  type: Documentation
  url: https://powertranz.com/developers?hsLang=en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://powertranz.com/terms-of-use?hsLang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://powertranz.com/privacy-policy?hsLang=en
coverage:
  checked: '2026-11-16'
  detail: Developer portal requires login page and renders docs via JavaScript, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://developer.powertranz.com/login?redirect=%2F
  reason: partner-login
  state: gated
created: '2026-11-16'
description: PowerTranz provides a PCI‑DSS‑compliant payment gateway platform enabling merchants to accept credit and debit cards online, manage recurring billing, tokenise payment data, and integrate shopping cart plug‑ins. Their services include hosted payment pages, virtual terminals, and real‑time transaction processing, aimed at secure e‑commerce solutions for businesses of all sizes.
layout: provider
modified: '2026-11-16'
name: PowerTranz
nav: Providers
network: true
overview: 'PowerTranz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Payment Gateway, Point-of-Sale, Merchant Services, and Fraud Prevention.


  PowerTranz''s developer surface includes documentation and 8 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 13.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.68
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 18.6
    discoverability: 44.6
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PowerTranz Domain Security
  slug: powertranz-domain-security
  summary_line: TLSv1.3 · HSTS
slug: powertranz
tags:
- Payments
- Payment Gateway
- Point-of-Sale
- Merchant Services
- Fraud Prevention
- Central America
- Caribbean
website: https://powertranz.com/
---
