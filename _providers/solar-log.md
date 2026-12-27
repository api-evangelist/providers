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
  title: ''
  type: Security
  url: https://security.solar-log.com/
- group: auth
  href: https://artifacts.apis.io/solar-log/well-known/solar-log-solar-log-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/solar-log-solar-log-security.txt
- group: auth
  href: https://artifacts.apis.io/solar-log/well-known/solar-log-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/solar-log-security.txt
- group: agent
  href: https://artifacts.apis.io/solar-log/well-known/solar-log-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/solar-log-well-known.yml
- group: other
  href: https://artifacts.apis.io/solar-log/hosts/solar-log-hosts.yml
  title: ''
  type: Hosts
  url: hosts/solar-log-hosts.yml
- group: auth
  href: https://artifacts.apis.io/solar-log/security/solar-log-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/solar-log-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/solar-log/security/solar-log-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solar-log-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://solar-log.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.solar-log.com/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.solar-log.com/en/demoportal/
- group: operate
  title: ''
  type: Support
  url: https://www.solar-log.com/en/support/
- group: company
  title: ''
  type: Blog
  url: https://www.solar-log.com/en/news-center/energy-management-blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.solar-log.com/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.solar-log.com/en/terms-and-conditions
coverage:
  checked: '2026-11-17'
  detail: The provider's website and developer portal contain no machine‑readable API specifications such as OpenAPI, GraphQL or AsyncAPI.
  evidence:
  - status: 200
    url: https://www.solar-log.com/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Solar-Log GmbH designs and provides photovoltaic monitoring solutions and infrastructure for residential, commercial and industrial customers. Founded in 2004, the German company offers hardware and cloud platforms such as Solar-Log WEB Enerest and Solar-Log WEB‑4U, enabling real‑time data collection, analysis and management of solar energy systems worldwide. It serves over 20 countries, is part of the BKW Group, and emphasizes sustainable, Made‑in‑Germany products.
layout: provider
modified: '2026-11-16'
name: Solar-Log GmbH
nav: Providers
network: true
overview: 'Solar-Log GmbH is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Solar Energy, Monitoring, Photovoltaics, Germany, and BKW Group.


  Solar-Log GmbH''s developer surface includes documentation, support, engineering blog, and 11 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 13.2
      score: 18.4
      weight: 0.15
    base: 15.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.08
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 16.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Solar-Log GmbH Domain Security
  slug: solar-log-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Solar-Log GmbH Vulnerability Disclosure
  slug: solar-log-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: solar-log
tags:
- Solar Energy
- Monitoring
- Photovoltaics
- Germany
- BKW Group
website: https://solar-log.com/
---
