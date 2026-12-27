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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/line-man/hosts/line-man-hosts.yml
  title: ''
  type: Hosts
  url: hosts/line-man-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lmwn.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://lmwn.com/news/?_lang_facet=thai
- group: auth
  href: https://artifacts.apis.io/line-man/security/line-man-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/line-man-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/line-man/security/line-man-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/line-man-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lmwn.com/lineman/
coverage:
  checked: '2026-12-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://lmwn.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Line Man is a Thai on-demand service platform offering food delivery, grocery shopping, ride‑hailing, telepharmacy, and messenger services through its mobile app. Operating across all 77 provinces, it connects users with over 700,000 merchants, providing 24‑hour support and competitive pricing. The company’s website https://lmwn.com/lineman/ presents its brand, services, and corporate information, confirming its identity as a leading multi‑service provider in Thailand.
image: https://lmwn.com/wp-content/uploads/2026/08/lmwn-logo-e1787034699476.webp
layout: provider
modified: '2026-12-05'
name: Line Man
nav: Providers
network: true
overview: Line Man is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Delivery, E-Commerce, Ride Hailing, Thailand, and Mobile App.
random_paper: 25
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 7.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.57
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/line-man/line-man-2026-12-08T224746.png
security:
- kind: domain-security
  name: Line Man Domain Security
  slug: line-man-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Line Man Vulnerability Disclosure
  slug: line-man-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: line-man
tags:
- Delivery
- E-Commerce
- Ride Hailing
- Thailand
- Mobile App
website: https://lmwn.com/lineman/
---
