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
  href: https://artifacts.apis.io/helios-towers/hosts/helios-towers-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helios-towers-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.heliostowers.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.heliostowers.com/helios_towers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heliostowers.com/privacy-and-cookies
- group: company
  title: ''
  type: Newsroom
  url: https://www.heliostowers.com/media
- group: other
  title: ''
  type: Leadership
  url: https://www.heliostowers.com/who-we-are/leadership
- group: auth
  href: https://artifacts.apis.io/helios-towers/security/helios-towers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helios-towers-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.heliostowers.com
coverage:
  checked: '2026-12-13'
  detail: Helios Towers provides tower infrastructure and does not expose a public API surface.
  evidence:
  - status: 200
    url: https://www.heliostowers.com
  reason: not-a-software-company
  state: none
created: '2026-12-13'
description: Helios Towers is a leading independent mobile tower company operating across nine high‑growth markets in Africa and the Middle East. It connects people and powers growth by providing mission‑critical tower infrastructure, partnering with major mobile network operators on long‑term, inflation‑linked contracts. The company emphasizes sustainable business strategy, local employment, and ethical governance, offering investors transparent reporting and a robust growth model.
image: https://www.heliostowers.com/media/ptpfzs0x/17.png?width=600&format=webp&quality=100&v=1dc41c3df709dc0
layout: provider
modified: '2026-12-13'
name: Helios Towers
nav: Providers
network: true
overview: 'Helios Towers is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, Infrastructure, Africa, Middle East, and Tower.


  Helios Towers'' developer surface includes support and 7 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.57
      facet: regulatory
      mean: 20.4
      score: 9.9
      weight: 0.15
    base: 9.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.95
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 4.7
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 9.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Helios Towers Domain Security
  slug: helios-towers-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: helios-towers
tags:
- Telecommunications
- Infrastructure
- Africa
- Middle East
- Tower
website: https://www.heliostowers.com
---
