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
  href: https://artifacts.apis.io/hukumonlinecom/security/hukumonlinecom-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hukumonlinecom-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hukumonlinecom/well-known/hukumonlinecom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hukumonlinecom-security.txt
- group: auth
  href: https://artifacts.apis.io/hukumonlinecom/well-known/hukumonlinecom-search-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hukumonlinecom-search-security.txt
- group: auth
  href: https://artifacts.apis.io/hukumonlinecom/well-known/hukumonlinecom-rcs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hukumonlinecom-rcs-security.txt
- group: auth
  href: https://artifacts.apis.io/hukumonlinecom/well-known/hukumonlinecom-pro-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hukumonlinecom-pro-security.txt
- group: auth
  href: https://artifacts.apis.io/hukumonlinecom/well-known/hukumonlinecom-learning-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hukumonlinecom-learning-security.txt
- group: auth
  href: https://artifacts.apis.io/hukumonlinecom/well-known/hukumonlinecom-lead-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hukumonlinecom-lead-security.txt
- group: auth
  href: https://artifacts.apis.io/hukumonlinecom/well-known/hukumonlinecom-jurnal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hukumonlinecom-jurnal-security.txt
- group: auth
  href: https://artifacts.apis.io/hukumonlinecom/well-known/hukumonlinecom-hukumonline-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hukumonlinecom-hukumonline-security.txt
- group: auth
  href: https://artifacts.apis.io/hukumonlinecom/well-known/hukumonlinecom-exdoma-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hukumonlinecom-exdoma-security.txt
- group: auth
  href: https://artifacts.apis.io/hukumonlinecom/well-known/hukumonlinecom-awards-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hukumonlinecom-awards-security.txt
- group: auth
  href: https://artifacts.apis.io/hukumonlinecom/well-known/hukumonlinecom-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hukumonlinecom-api-security.txt
- group: auth
  href: https://artifacts.apis.io/hukumonlinecom/well-known/hukumonlinecom-ailex-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hukumonlinecom-ailex-security.txt
- group: agent
  href: https://artifacts.apis.io/hukumonlinecom/well-known/hukumonlinecom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hukumonlinecom-well-known.yml
- group: other
  href: https://artifacts.apis.io/hukumonlinecom/hosts/hukumonlinecom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hukumonlinecom-hosts.yml
- group: other
  href: https://artifacts.apis.io/hukumonlinecom/vendors/hukumonlinecom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hukumonlinecom-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hukumonlinecom/security/hukumonlinecom-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hukumonlinecom-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hukumonlinecom/security/hukumonlinecom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hukumonlinecom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hukumonline.com
coverage:
  checked: '2026-12-04'
  detail: GraphQL endpoint https://api.hukumonline.com/api/graphql returns 401 Unauthorized, blocking contract discovery.
  evidence:
  - status: 401
    url: https://api.hukumonline.com/api/graphql
  reason: auth-required
  state: gated
created: '2026-12-03'
description: Hukumonline is an Indonesian legal technology platform offering comprehensive legal information, compliance tools, and professional services. It provides a searchable database of statutes, regulations, case law, and expert analysis, alongside subscription‑based products for businesses, law firms, and academics. The platform includes AI‑driven compliance monitoring, document generation, and a marketplace for legal professionals, serving as a one‑stop solution for all legal needs in Indonesia.
image: https://static.hukumonline.com/frontend/default/images/kaze/default.jpg
layout: provider
modified: '2026-12-03'
name: Hukumonline
nav: Providers
network: true
overview: Hukumonline is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Indonesia, Platform, Compliance, and Services.
random_paper: 38
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 7.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.2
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
    discoverability: 58.9
    operational_transparency: 9.5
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
  previous_composite: 7.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hukumonline Domain Security
  slug: hukumonlinecom-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Hukumonline Vulnerability Disclosure
  slug: hukumonlinecom-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hukumonlinecom
tags:
- Legal Tech
- Indonesia
- Platform
- Compliance
- Services
website: https://www.hukumonline.com
---
