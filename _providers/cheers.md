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
- description: API documentation not publicly machine‑readable; only HTML pages are available.
  name: Cheers API
  slug: cheers-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/cheers/hosts/cheers-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cheers-hosts.yml
- group: auth
  href: https://artifacts.apis.io/cheers/security/cheers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cheers-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cheers.io/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cheers.io/en/site-notice
- group: operate
  title: ''
  type: Contact
  url: https://www.cheers.io/en/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cheers-io/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/cheers_io
- group: build
  title: ''
  type: GitHub
  url: https://github.com/cheers-io
coverage:
  checked: '2026-11-29'
  detail: Provider's website offers only HTML documentation without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.cheers.io/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: Cheers is a German software development company offering customized digital solutions, including web and mobile applications, cloud services, and consulting. Founded as part of the founder-collective, the company focuses on delivering high‑quality, scalable software tailored to client needs across various industries. Their expertise spans full‑stack development, UI/UX design, and integration with modern cloud platforms, aiming to accelerate digital transformation for businesses.
layout: provider
modified: '2026-11-29'
name: Cheers
nav: Providers
network: true
overview: 'Cheers is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software, Development, Germany, and Custom Software.


  Cheers'' developer surface includes GitHub presence and 7 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 6.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.4
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 4.8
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
  previous_composite: 5.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cheers/cheers-2026-12-08T195906.png
security:
- kind: domain-security
  name: Cheers Domain Security
  slug: cheers-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cheers
tags:
- Software
- Development
- Germany
- Custom Software
---
