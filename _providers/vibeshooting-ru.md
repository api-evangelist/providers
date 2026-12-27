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
api_count: 1
apis:
- description: API reference and catalog for Vibeshooting AI‑assisted photography services.
  name: vibeshooting API
  slug: vibeshooting-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/vibeshooting-ru/security/vibeshooting-ru-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vibeshooting-ru-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/vibeshooting-ru/llms/vibeshooting-ru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vibeshooting-ru-llms.txt
- group: auth
  href: https://artifacts.apis.io/vibeshooting-ru/well-known/vibeshooting-ru-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vibeshooting-ru-security.txt
- group: agent
  href: https://artifacts.apis.io/vibeshooting-ru/well-known/vibeshooting-ru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vibeshooting-ru-well-known.yml
- group: other
  href: https://artifacts.apis.io/vibeshooting-ru/hosts/vibeshooting-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vibeshooting-ru-hosts.yml
- group: other
  href: https://artifacts.apis.io/vibeshooting-ru/vendors/vibeshooting-ru-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vibeshooting-ru-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vibeshooting-ru/security/vibeshooting-ru-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vibeshooting-ru-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vibeshooting-ru/security/vibeshooting-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vibeshooting-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vibeshooting.ru/
- group: docs
  title: ''
  type: Documentation
  url: https://vibeshooting.ru/agents/
- group: docs
  title: ''
  type: APIReference
  url: https://vibeshooting.ru/api/v1/index.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vibeshooting.ru/privacy/
created: '2026-11-28'
description: Vibeshooting is a Russian‑based commercial photography and AI‑assisted production studio founded by photographer Egor Sevastyanov in Moscow. The company offers AI‑enhanced photo‑shoots, video production, and remote generative content creation for brands, combining traditional photography expertise with neural network tools to deliver customized visual assets.
image: https://vibeshooting.ru/assets/og-cover.jpg
layout: provider
modified: '2026-11-28'
name: vibeshooting
nav: Providers
network: true
overview: 'vibeshooting is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Photography, Artificial Intelligence, Production, Russia, and Commercial.


  vibeshooting''s developer surface includes documentation, API reference, and 10 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    base: 13.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.7
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: vibeshooting Domain Security
  slug: vibeshooting-ru-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: vibeshooting Vulnerability Disclosure
  slug: vibeshooting-ru-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vibeshooting-ru
tags:
- Photography
- Artificial Intelligence
- Production
- Russia
- Commercial
website: https://vibeshooting.ru/
---
