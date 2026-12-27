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
  href: https://artifacts.apis.io/vinci-energies/security/vinci-energies-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vinci-energies-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vinci-energies/well-known/vinci-energies-vinci-energies-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vinci-energies-vinci-energies-security.txt
- group: auth
  href: https://artifacts.apis.io/vinci-energies/well-known/vinci-energies-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vinci-energies-security.txt
- group: agent
  href: https://artifacts.apis.io/vinci-energies/well-known/vinci-energies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vinci-energies-well-known.yml
- group: other
  href: https://artifacts.apis.io/vinci-energies/hosts/vinci-energies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vinci-energies-hosts.yml
- group: auth
  href: https://artifacts.apis.io/vinci-energies/security/vinci-energies-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vinci-energies-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vinci-energies/security/vinci-energies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vinci-energies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vinci-energies.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vinci-energies.com/mentions-legales/
- group: company
  title: ''
  type: Blog
  url: https://www.vinci-energies.com/actualites/
- group: operate
  title: ''
  type: Support
  url: https://www.vinci-energies.com/formulaire-de-contact/
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://www.vinci-energies.com/accessibilite/
coverage:
  checked: '2026-11-24'
  detail: VINCI Energies runs only a WordPress corporate site with no developer docs or published contract; /openapi.json and /developers return 404, the WordPress REST root returns 401, and llms.txt is a 133-byte plugin stub.
  evidence:
  - status: 404
    url: https://www.vinci-energies.com/developers
  - status: 404
    url: https://www.vinci-energies.com/openapi.json
  - status: 401
    url: https://www.vinci-energies.com/wp-json/
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: VINCI Energies is the energy and digital-technology services business of the VINCI group, operating through brands such as Actemium (industry), Axians (ICT), Omexom (energy infrastructure) and VINCI Building Solutions. Its corporate site (a WordPress install) publishes no developer program, API documentation or machine-readable contract; the WordPress REST root answers 401.
layout: provider
modified: '2026-11-24'
name: VINCI Energies
nav: Providers
network: true
overview: 'VINCI Energies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Engineering Services, Infrastructure, and Industry.


  VINCI Energies'' developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 13.2
      score: 20.3
      weight: 0.15
    base: 10.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.65
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 62.5
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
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
  name: VINCI Energies Domain Security
  slug: vinci-energies-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: VINCI Energies Vulnerability Disclosure
  slug: vinci-energies-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vinci-energies
tags:
- Company
- Energy
- Engineering Services
- Infrastructure
- Industry
- ICT
- Construction
website: https://www.vinci-energies.com/
---
