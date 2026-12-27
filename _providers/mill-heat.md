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
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://millnorway.com/cvd-policy
- group: design
  href: https://artifacts.apis.io/mill-heat/conformance/mill-heat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mill-heat-conformance.yml
- group: auth
  href: https://artifacts.apis.io/mill-heat/well-known/mill-heat-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mill-heat-security.txt
- group: auth
  href: https://artifacts.apis.io/mill-heat/well-known/mill-heat-intercom-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mill-heat-intercom-help-security.txt
- group: agent
  href: https://artifacts.apis.io/mill-heat/well-known/mill-heat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mill-heat-well-known.yml
- group: other
  href: https://artifacts.apis.io/mill-heat/hosts/mill-heat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mill-heat-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://millnorway.com/news/
- group: auth
  href: https://artifacts.apis.io/mill-heat/security/mill-heat-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mill-heat-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mill-heat/security/mill-heat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mill-heat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://millnorway.com/
- group: operate
  title: ''
  type: Support
  url: https://intercom-help.eu/mill-norway/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://millnorway.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://millnorway.com/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/mill-heat/terms/mill-heat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mill-heat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mill-heat/privacy/mill-heat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mill-heat-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mill-heat/eligibility/mill-heat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mill-heat-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mill-heat/data-license/mill-heat-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mill-heat-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: The Mill website provides documentation but no machine‑readable API specification was found.
  evidence:
  - status: 200
    url: https://millnorway.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Mill is a Norwegian company designing smart and beautiful heating and indoor climate products. It creates modern, minimalist heating solutions that blend Scandinavian design elegance with functional comfort. The company emphasizes sustainable indoor climate control, offering aesthetically pleasing heaters that integrate seamlessly into homes. Mill focuses on innovative, energy-efficient technology to provide reliable warmth while maintaining a sleek, contemporary look.
layout: provider
modified: '2026-10-28'
name: Mill (heaters)
nav: Providers
network: true
overview: 'Mill (heaters) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Heating, IoT, Scandinavian Design, and Energy Efficiency.


  Mill (heaters)''s developer surface includes support and 16 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 13.2
      score: 26.1
      weight: 0.15
    base: 16.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.96
  coverage:
    artifact_dirs: 15
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 18.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mill-heat/mill-heat-2026-11-03T135603.png
security:
- kind: domain-security
  name: Mill (heaters) Domain Security
  slug: mill-heat-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Mill (heaters) Vulnerability Disclosure
  slug: mill-heat-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mill-heat
tags:
- Company
- Heating
- IoT
- Scandinavian Design
- Energy Efficiency
website: https://millnorway.com/
---
