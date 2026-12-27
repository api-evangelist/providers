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
  href: https://artifacts.apis.io/pharmathen/hosts/pharmathen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pharmathen-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.pharmathen.com//news
- group: auth
  href: https://artifacts.apis.io/pharmathen/security/pharmathen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pharmathen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pharmathen.com
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://www.pharmathen.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pharmathen.com/legal/data-protection
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.pharmathen.com/legal/cookies-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.pharmathen.com/contact-us
coverage:
  checked: '2026-12-14'
  detail: Pharmathen provides pharmaceutical products and does not expose a public API.
  evidence:
  - status: 200
    url: https://www.pharmathen.com
  reason: not-a-software-company
  state: none
created: '2026-12-14'
description: Pharmathen is a Greek pharmaceutical company with nearly six decades of experience in developing and manufacturing complex dosage forms. It offers a broad portfolio of over 100 commercial products worldwide, supported by robust R&D and three manufacturing facilities. With more than 1,600 employees across 27 nationalities, Pharmathen emphasizes innovation, quality, and patient‑centric solutions, aiming to improve lives through advanced therapies and strategic partnerships.
layout: provider
modified: '2026-12-14'
name: Pharmathen
nav: Providers
network: true
overview: Pharmathen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pharmaceuticals, Healthcare, Manufacturing, Research, and Greece.
random_paper: 24
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 8.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.62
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
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - greece
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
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
  name: Pharmathen Domain Security
  slug: pharmathen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pharmathen
tags:
- Pharmaceuticals
- Healthcare
- Manufacturing
- Research
- Greece
website: https://pharmathen.com
---
