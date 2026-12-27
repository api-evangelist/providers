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
  url: https://www.uni-muenster.de/CERT/en/incidents/
- group: auth
  href: https://artifacts.apis.io/university-of-muenster-institute-for-geoinformatics/well-known/university-of-muenster-institute-for-geoinformatics-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/university-of-muenster-institute-for-geoinformatics-security.txt
- group: agent
  href: https://artifacts.apis.io/university-of-muenster-institute-for-geoinformatics/well-known/university-of-muenster-institute-for-geoinformatics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/university-of-muenster-institute-for-geoinformatics-well-known.yml
- group: other
  href: https://artifacts.apis.io/university-of-muenster-institute-for-geoinformatics/hosts/university-of-muenster-institute-for-geoinformatics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/university-of-muenster-institute-for-geoinformatics-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.uni-muenster.de/
- group: company
  title: ''
  type: Newsroom
  url: https://www.uni-muenster.de/news/view.php?cmdid=15359
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ifgi
- group: auth
  href: https://artifacts.apis.io/university-of-muenster-institute-for-geoinformatics/security/university-of-muenster-institute-for-geoinformatics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/university-of-muenster-institute-for-geoinformatics-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/university-of-muenster-institute-for-geoinformatics/security/university-of-muenster-institute-for-geoinformatics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-muenster-institute-for-geoinformatics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.uni-muenster.de/Geoinformatics/
created: '2026-10-23'
description: The Institute for Geoinformatics (IFGI) at the University of Münster, Germany, conducts research, education, and technology transfer in geographic information science, spatial data analysis, and geospatial technologies. It offers academic programs, collaborates on EU-funded projects, and provides resources such as datasets, tools, and expertise to advance geoinformatics research and applications worldwide.
layout: provider
modified: '2026-10-23'
name: University of Muenster - Institute for Geoinformatics
nav: Providers
network: true
overview: University of Muenster - Institute for Geoinformatics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Geoinformatics, Research, GIS, and University.
random_paper: 29
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 18.4
      score: 14.4
      weight: 0.15
    base: 9.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.83
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/university-of-muenster-institute-for-geoinformatics/university-of-muenster-institute-for-geoinformatics-2026-11-03T145442.png
security:
- kind: domain-security
  name: University of Muenster - Institute for Geoinformatics Domain Security
  slug: university-of-muenster-institute-for-geoinformatics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: University of Muenster - Institute for Geoinformatics Vulnerability Disclosure
  slug: university-of-muenster-institute-for-geoinformatics-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: university-of-muenster-institute-for-geoinformatics
tags:
- Company
- Geoinformatics
- Research
- GIS
- University
- Germany
website: https://www.uni-muenster.de/Geoinformatics/
---
