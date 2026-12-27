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
- description: API reference for Sanovia cloud management platform
  name: Sanovia API
  slug: sanovia-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://sanovia.app/legal/informativa-privacy
- group: agent
  href: https://artifacts.apis.io/sanovia-app/llms/sanovia-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sanovia-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/sanovia-app/well-known/sanovia-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sanovia-app-security.txt
- group: agent
  href: https://artifacts.apis.io/sanovia-app/well-known/sanovia-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sanovia-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/sanovia-app/hosts/sanovia-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sanovia-app-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://sanovia.app/help/2fa
- group: start
  title: ''
  type: Login
  url: https://sanovia.app/login
- group: company
  title: ''
  type: Blog
  url: https://sanovia.app/blog
- group: auth
  href: https://artifacts.apis.io/sanovia-app/security/sanovia-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sanovia-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sanovia-app/security/sanovia-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sanovia-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sanovia.app/
coverage:
  checked: '2026-11-23'
  detail: Provider documentation page https://sanovia.app/api returns HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: error
    url: https://sanovia.app/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Sanovia provides a cloud-based management system for health professionals, clinics, and wellness centers in Italy. It offers agenda scheduling, electronic medical records, invoicing with tax stamps, integration with the Italian Sistema TS and SdI, and optional AI clinical assistance. The platform supports doctors, psychologists, physiotherapists, nutritionists, osteopaths, and multi‑disciplinary practices, emphasizing GDPR‑compliant data handling and patient portal features.
image: https://sanovia.app/og-image.png?v=6
layout: provider
modified: '2026-11-23'
name: Sanovia
nav: Providers
network: true
overview: 'Sanovia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health Tech, Cloud, Software-as-a-Service, Italy, and Healthcare.


  Sanovia''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 12.1
      score: 11.6
      weight: 0.15
    base: 12.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.89
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 82.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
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
  previous_composite: 12.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sanovia Domain Security
  slug: sanovia-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sanovia Vulnerability Disclosure
  slug: sanovia-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sanovia-app
tags:
- Health Tech
- Cloud
- Software-as-a-Service
- Italy
- Healthcare
website: https://sanovia.app/
---
