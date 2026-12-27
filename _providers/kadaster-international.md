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
  href: https://artifacts.apis.io/kadaster-international/well-known/kadaster-international-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kadaster-international-www-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.ncsc.nl/dienstverlening/kwetsbaarheid-melden-cvd
- group: design
  href: https://artifacts.apis.io/kadaster-international/conformance/kadaster-international-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kadaster-international-conformance.yml
- group: auth
  href: https://artifacts.apis.io/kadaster-international/well-known/kadaster-international-formulieren-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kadaster-international-formulieren-security.txt
- group: agent
  href: https://artifacts.apis.io/kadaster-international/well-known/kadaster-international-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kadaster-international-well-known.yml
- group: other
  href: https://artifacts.apis.io/kadaster-international/hosts/kadaster-international-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kadaster-international-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kadaster.nl/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://developer.kadaster.nl/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kadaster
- group: auth
  href: https://artifacts.apis.io/kadaster-international/security/kadaster-international-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kadaster-international-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kadaster-international/security/kadaster-international-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kadaster-international-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kadaster.nl
- group: other
  href: https://artifacts.apis.io/kadaster-international/privacy/kadaster-international-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kadaster-international-privacy-policy.yml
created: '2026-10-23'
description: Kadaster International (Kadaster) is the Dutch national land registry and mapping agency. It provides authoritative information on property ownership, land use, cadastral data, and geographic information for the Netherlands. The organization offers public datasets, APIs, and services for developers, businesses, and citizens to access real‑estate, geospatial, and statistical data for planning, analysis, and compliance purposes.
layout: provider
modified: '2026-10-23'
name: Kadaster International
nav: Providers
network: true
overview: 'Kadaster International is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Land Registry, Geospatial, Real Estate, Government, and Netherlands.


  Kadaster International''s developer surface includes documentation and 12 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.76
      facet: regulatory
      mean: 13.3
      score: 25.0
      weight: 0.15
    base: 14.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.76
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 25.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kadaster-international/kadaster-international-2026-11-03T134256.png
security:
- kind: domain-security
  name: Kadaster International Domain Security
  slug: kadaster-international-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Kadaster International Vulnerability Disclosure
  slug: kadaster-international-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kadaster-international
tags:
- Land Registry
- Geospatial
- Real Estate
- Government
- Netherlands
website: https://www.kadaster.nl
---
