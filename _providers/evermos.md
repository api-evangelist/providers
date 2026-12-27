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
  href: https://artifacts.apis.io/evermos/hosts/evermos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evermos-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evermos.com/home/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/evermos
- group: auth
  href: https://artifacts.apis.io/evermos/security/evermos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evermos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evermos.com
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API hosts.
  evidence:
  - status: 404
    url: https://api.evermos.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Evermos is a platform that enables individuals, especially women in Indonesia, to become resellers of a wide range of halal and everyday products without any upfront capital. The service provides an integrated commerce solution, online and offline business training, a supportive community, and a commission‑based earning model. Resellers can access branded products, earn commissions, and grow their own micro‑business through the Evermos app and website.
image: https://evermos.com/home/wp-content/uploads/2025/11/Screenshot-83.webp
layout: provider
modified: '2026-12-01'
name: Evermos
nav: Providers
network: true
overview: Evermos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Reseller, Indonesia, and women empowerment.
random_paper: 9
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.76
  coverage:
    artifact_dirs: 7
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
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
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
security:
- kind: domain-security
  name: Evermos Domain Security
  slug: evermos-domain-security
  summary_line: TLSv1.3 · DMARC
slug: evermos
tags:
- Company
- E-Commerce
- Reseller
- Indonesia
- women empowerment
website: https://evermos.com
---
