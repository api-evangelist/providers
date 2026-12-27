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
  href: https://artifacts.apis.io/mswipe/hosts/mswipe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mswipe-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mswipe.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.mswipe.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mswipe.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.mswipe.com/sign-in
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.mswipe.com/developer-portal/login
- group: company
  title: ''
  type: Blog
  url: https://www.mswipe.com/blog/%20From-local-shop-to-online-store
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mswipe.com/
- group: auth
  href: https://artifacts.apis.io/mswipe/security/mswipe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mswipe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mswipe.com
coverage:
  checked: '2026-12-16'
  detail: The developer documentation is only available as JavaScript‑rendered pages with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.mswipe.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: Mswipe provides smart payment solutions for businesses, offering a range of POS machines, soundboxes, and a payment gateway that supports UPI, card, and online transactions. Their platform enables merchants to accept digital payments seamlessly, with features such as real-time settlement, multi‑currency support, and integration options for e‑commerce and brick‑and‑mortar stores. Mswipe aims to simplify payment processing for enterprises of all sizes, delivering secure, reliable, and scalable services across India and beyond.
layout: provider
modified: '2026-12-16'
name: Mswipe
nav: Providers
network: true
overview: 'Mswipe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Fintech, Point-of-Sale, Merchant Services, and India.


  Mswipe''s developer surface includes support, engineering blog, documentation, and 7 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 19.5
      score: 9.3
      weight: 0.15
    base: 15.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.59
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mswipe Domain Security
  slug: mswipe-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mswipe
tags:
- Payments
- Fintech
- Point-of-Sale
- Merchant Services
- India
website: https://www.mswipe.com
---
