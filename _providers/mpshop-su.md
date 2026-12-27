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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: self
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://mpshop.su/privacy/
- group: agent
  href: https://artifacts.apis.io/mpshop-su/llms/mpshop-su-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mpshop-su-llms.txt
- group: auth
  href: https://artifacts.apis.io/mpshop-su/well-known/mpshop-su-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mpshop-su-security.txt
- group: agent
  href: https://artifacts.apis.io/mpshop-su/well-known/mpshop-su-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mpshop-su-well-known.yml
- group: other
  href: https://artifacts.apis.io/mpshop-su/hosts/mpshop-su-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mpshop-su-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mpshop.su/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://mpshop.su/news/
- group: company
  title: ''
  type: Blog
  url: https://mpshop.su/blog/
- group: auth
  href: https://artifacts.apis.io/mpshop-su/security/mpshop-su-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mpshop-su-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mpshop-su/security/mpshop-su-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mpshop-su-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mpshop.su/
coverage:
  checked: '2026-11-18'
  detail: The site serves only a JavaScript shell and no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://mpshop.su/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MPSHOP is an online retailer based in Makhachkala, Russia, offering a wide range of cosmetics, household chemicals, and home goods. The store features over 12,000 products across 10 physical locations, providing delivery and self‑pickup options. It serves the local market with prices matching in‑store rates and emphasizes a broad selection for personal and household needs.
image: https://mpshop.su/bitrix/images/head-preview.png
layout: provider
modified: '2026-11-18'
name: MPSHOP
nav: Providers
network: true
overview: 'MPSHOP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  MPSHOP''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 9.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.41
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MPSHOP Domain Security
  slug: mpshop-su-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: MPSHOP Vulnerability Disclosure
  slug: mpshop-su-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mpshop-su
tags:
- Company
website: https://mpshop.su/
---
