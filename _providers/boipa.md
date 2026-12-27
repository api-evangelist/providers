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
api_count: 1
apis:
- description: API documentation not publicly available; no machine‑readable contract found.
  name: BOI Payment Acceptance API
  slug: boi-payment-acceptance-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/boipa/hosts/boipa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/boipa-hosts.yml
- group: other
  href: https://artifacts.apis.io/boipa/vendors/boipa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/boipa-vendors.yml
- group: build
  href: https://artifacts.apis.io/boipa/packages/boipa-packages.yml
  title: ''
  type: SDKs
  url: packages/boipa-packages.yml
- group: build
  href: https://artifacts.apis.io/boipa/packages/boipa-packages.yml
  title: ''
  type: Packages
  url: packages/boipa-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BOIPA
- group: auth
  href: https://artifacts.apis.io/boipa/security/boipa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boipa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boipa.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.boipa.com/en-ie/developers
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.boipa.com/en-ie/developers
- group: operate
  title: ''
  type: Support
  url: https://www.boipa.com/en-ie/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.boipa.com/en-ie/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.boipa.com/en-ie/terms
coverage:
  checked: '2026-11-16'
  detail: Developer portal pages render only via JavaScript and return 404 for direct spec URLs.
  evidence:
  - status: 404
    url: https://www.boipa.com/en-ie/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: BOI Payment Acceptance (BOIPA) is a strategic marketing alliance between Global Payments and the Bank of Ireland, delivering tailored payment solutions across Ireland. They offer card acceptance for physical POS, e‑commerce, unattended and in‑app payments, serving businesses of all sizes with next‑day settlement, 24/7 support, and a range of portable and in‑store terminals.
layout: provider
modified: '2026-11-16'
name: BOI Payment Acceptance
nav: Providers
network: true
overview: 'BOI Payment Acceptance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Card Processing, Ireland, B2B, and Financial Services.


  BOI Payment Acceptance''s developer surface includes documentation, support, and 10 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 15.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.82
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 53.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ireland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BOI Payment Acceptance Domain Security
  slug: boipa-domain-security
  summary_line: TLSv1.3 · DMARC
slug: boipa
tags:
- Payments
- Card Processing
- Ireland
- B2B
- Financial Services
website: https://boipa.com/
---
