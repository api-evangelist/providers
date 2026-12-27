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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/nice-healthcare/well-known/nice-healthcare-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nice-healthcare-well-known.yml
- group: other
  href: https://artifacts.apis.io/nice-healthcare/hosts/nice-healthcare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nice-healthcare-hosts.yml
- group: other
  href: https://artifacts.apis.io/nice-healthcare/vendors/nice-healthcare-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nice-healthcare-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nice.healthcare/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nice.healthcare/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.nice.healthcare/press
- group: other
  title: ''
  type: Leadership
  url: https://www.nice.healthcare/leadership
- group: auth
  href: https://artifacts.apis.io/nice-healthcare/security/nice-healthcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nice-healthcare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nice.healthcare
coverage:
  checked: '2026-12-17'
  detail: API spec endpoints return 401 Unauthorized, indicating authentication is required.
  evidence:
  - status: 401
    url: https://api.nice.healthcare/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-17'
description: Nice Healthcare provides a platform for affordable everyday healthcare services, aiming to simplify access to medical care. Their mission is to make getting amazing everyday care easy and affordable, offering patient resources, pharmacy services, and health plan information. The company is based in Roseville, MN, United States, and focuses on patient-friendly solutions across various health services.
image: http://static1.squarespace.com/static/6359467401bf03391105cc58/t/64abc18b4d2a13562e3d0ce2/1780337515018/nice_logo_lilac.png?format=1500w
layout: provider
modified: '2026-12-17'
name: Nice Healthcare
nav: Providers
network: true
overview: Nice Healthcare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Platform, Patient Services, Pharmacy, and Health Plans.
random_paper: 21
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 12.1
      score: 10.4
      weight: 0.15
    base: 8.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.33
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nice Healthcare Domain Security
  slug: nice-healthcare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nice-healthcare
tags:
- Healthcare
- Platform
- Patient Services
- Pharmacy
- Health Plans
website: https://www.nice.healthcare
---
