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
  href: https://artifacts.apis.io/every-mother/security/every-mother-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/every-mother-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/every-mother/hosts/every-mother-hosts.yml
  title: ''
  type: Hosts
  url: hosts/every-mother-hosts.yml
- group: other
  href: https://artifacts.apis.io/every-mother/vendors/every-mother-vendors.yml
  title: ''
  type: Vendors
  url: vendors/every-mother-vendors.yml
- group: auth
  href: https://artifacts.apis.io/every-mother/security/every-mother-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/every-mother-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/every-mother/security/every-mother-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/every-mother-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.everymother.org/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.everymother.org/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: Every Mother, Inc. is a Mississippi‑based nonprofit 501(c)3 organization dedicated to equipping and empowering health‑care professionals and families with breastfeeding support, counseling, and lactation training resources. The organization provides curricula, workshops, and educational materials to improve maternal and infant health outcomes across the United States.
image: https://www.everymother.org/theme/assets/og-image.jpg
layout: provider
modified: '2026-12-01'
name: Every Mother
nav: Providers
network: true
overview: Every Mother is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Non-Profit, Health, Breastfeeding, Education, and Maternal Health.
random_paper: 15
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 12.1
      score: 10.7
      weight: 0.15
    base: 6.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.85
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Every Mother Domain Security
  slug: every-mother-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Every Mother Vulnerability Disclosure
  slug: every-mother-vulnerability-disclosure
  summary_line: no policy recorded
slug: every-mother
tags:
- Non-Profit
- Health
- Breastfeeding
- Education
- Maternal Health
website: https://www.everymother.org/
---
