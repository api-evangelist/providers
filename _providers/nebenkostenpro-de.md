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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/nebenkostenpro-de/llms/nebenkostenpro-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nebenkostenpro-de-llms.txt
- group: agent
  href: https://artifacts.apis.io/nebenkostenpro-de/well-known/nebenkostenpro-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nebenkostenpro-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/nebenkostenpro-de/hosts/nebenkostenpro-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nebenkostenpro-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/nebenkostenpro-de/vendors/nebenkostenpro-de-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nebenkostenpro-de-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://nebenkostenpro.de/login
- group: auth
  href: https://artifacts.apis.io/nebenkostenpro-de/security/nebenkostenpro-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nebenkostenpro-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nebenkostenpro.de/
- group: docs
  title: ''
  type: Documentation
  url: https://nebenkostenpro.de/dokumentation
- group: commercial
  title: ''
  type: Pricing
  url: https://nebenkostenpro.de/preise
- group: company
  title: ''
  type: Blog
  url: https://nebenkostenpro.de/blog
- group: operate
  title: ''
  type: FAQ
  url: https://nebenkostenpro.de/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nebenkostenpro.de/datenschutz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nebenkostenpro.de/agb
- group: operate
  title: ''
  type: Support
  url: https://nebenkostenpro.de/kontakt
created: '2026-11-19'
description: NebenkostenPro is a German-based SaaS platform that helps landlords and tenants create and verify utility and ancillary cost statements (Nebenkostenabrechnung) using AI. Users can upload PDFs or photos of bills, the AI extracts line items, flags potential errors, and generates a compliant report according to the German Betriebskostenverordnung. The service is marketed as fast, secure, and GDPR‑compliant, with over 3,500 users as of 2026. It offers both a free preview and paid plans for landlords, and integrates with Stripe for payments.
image: https://nebenkostenpro.de/static/img/og-image.png
layout: provider
modified: '2026-11-19'
name: NebenkostenPro
nav: Providers
network: true
overview: 'NebenkostenPro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Real Estate, Artificial Intelligence, Germany, and Utilities.


  NebenkostenPro''s developer surface includes documentation, pricing, engineering blog, FAQ, support, and 9 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 13.2
      score: 7.6
      weight: 0.15
    base: 16.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.2
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NebenkostenPro Domain Security
  slug: nebenkostenpro-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nebenkostenpro-de
tags:
- Software-as-a-Service
- Real Estate
- Artificial Intelligence
- Germany
- Utilities
- Cost Management
website: https://nebenkostenpro.de/
---
