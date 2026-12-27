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
  href: https://artifacts.apis.io/nedgia/security/nedgia-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/nedgia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nedgia/security/nedgia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nedgia-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://www.nedgia.es
- group: other
  href: https://artifacts.apis.io/nedgia/hosts/nedgia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nedgia-hosts.yml
- group: auth
  href: https://artifacts.apis.io/nedgia/security/nedgia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nedgia-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.nedgia.es/quienes-somos/
- group: company
  title: ''
  type: Blog
  url: https://www.nedgia.es/blog-gas-natural/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nedgia.es/politica-de-privacidad/
- group: operate
  title: ''
  type: Support
  url: https://www.nedgia.es/ayuda/
- group: operate
  title: ''
  type: Contact
  url: https://www.nedgia.es/contacto/
coverage:
  checked: '2026-12-14'
  detail: The provider's site https://validate.perfdrive.com returns a JavaScript shell with no machine-readable documentation.
  evidence:
  - status: 200
    url: https://validate.perfdrive.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Nedgia is a Spanish natural gas distribution company, part of the Grupo Naturgy. It operates a network of over 59,000 km of gas pipelines, serving more than 5.5 million supply points across 1,222 municipalities. Nedgia focuses on delivering renewable, local energy and supports initiatives like green gas, climate change mitigation, and circular economy. The company provides services for residential, commercial, and industrial customers, including connection requests, supply management, and energy efficiency guidance.
image: https://www.nedgia.es/wp-content/uploads/2026/11/cropped-favico-1.png
layout: provider
modified: '2026-12-14'
name: Nedgia
nav: Providers
network: true
overview: 'Nedgia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Gas, Distribution, and Spain.


  Nedgia''s developer surface includes documentation, engineering blog, support, and 7 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 13.2
      score: 14.8
      weight: 0.15
    base: 11.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.26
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
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 11.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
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
  name: Nedgia Domain Security
  slug: nedgia-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Nedgia Vulnerability Disclosure
  slug: nedgia-vulnerability-disclosure
  summary_line: no policy recorded
slug: nedgia
tags:
- Company
- Energy
- Gas
- Distribution
- Spain
website: https://www.nedgia.es
---
