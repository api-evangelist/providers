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
  href: https://artifacts.apis.io/cubefabs/well-known/cubefabs-clarity-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cubefabs-clarity-security.txt
- group: agent
  href: https://artifacts.apis.io/cubefabs/well-known/cubefabs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cubefabs-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/cubefabs/hosts/cubefabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cubefabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/cubefabs/vendors/cubefabs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cubefabs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cubefabs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cubefabs.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://cubefabs.com/press
- group: other
  title: ''
  type: Leadership
  url: https://cubefabs.com/team
- group: auth
  href: https://artifacts.apis.io/cubefabs/security/cubefabs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cubefabs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cubefabs/security/cubefabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cubefabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cubefabs.com
- group: commercial
  href: https://artifacts.apis.io/cubefabs/terms/cubefabs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cubefabs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cubefabs/eligibility/cubefabs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cubefabs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cubefabs/ai-preferences/cubefabs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cubefabs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cubefabs/data-license/cubefabs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cubefabs-data-license.yml
coverage:
  checked: '2026-10-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the API host.
  evidence:
  - status: 0
    url: https://api.cubefabs.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-11'
description: CubeFabs is an industrial AI company building modular, AI‑driven micro‑fabrication factories for semiconductor and advanced material production. Based in Brooklyn, the firm leverages real‑time AI, computer vision, and robotics to create scalable, low‑cost chip fabs and next‑generation material manufacturing. The platform offers a cloud‑connected factory model, enabling rapid deployment of fab units worldwide, accelerating innovation in semiconductors, data‑center chips, automotive and aerospace components. CubeFabs aims to democratize advanced manufacturing through AI‑powered process optimization and modular hardware.
image: https://cdn.sanity.io/images/vpe6kkg1/production/db7570ba7224680ad8d289f7adefd605778d00de-1200x630.png?rect=40,0,1120,630&w=1600&h=900&fit=max&auto=format
layout: provider
modified: '2026-10-11'
name: Cubefabs
nav: Providers
network: true
overview: Cubefabs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Manufacturing, Semiconductors, and Modular.
random_paper: 27
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 13.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.81
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cubefabs Domain Security
  slug: cubefabs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cubefabs Vulnerability Disclosure
  slug: cubefabs-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cubefabs
tags:
- Company
- Artificial Intelligence
- Manufacturing
- Semiconductors
- Modular
website: https://cubefabs.com
---
