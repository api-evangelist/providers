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
  href: https://artifacts.apis.io/embl-ebi/well-known/embl-ebi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/embl-ebi-security.txt
- group: agent
  href: https://artifacts.apis.io/embl-ebi/well-known/embl-ebi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/embl-ebi-well-known.yml
- group: other
  href: https://artifacts.apis.io/embl-ebi/hosts/embl-ebi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/embl-ebi-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ebi.ac.uk/about/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.ebi.ac.uk/support
- group: auth
  title: ''
  type: Security
  url: https://www.ebi.ac.uk/security/
- group: company
  title: ''
  type: Newsroom
  url: https://www.ebi.ac.uk/about/news
- group: other
  title: ''
  type: Leadership
  url: https://www.ebi.ac.uk/about/leadership
- group: auth
  href: https://artifacts.apis.io/embl-ebi/security/embl-ebi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/embl-ebi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/embl-ebi/security/embl-ebi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/embl-ebi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ebi.ac.uk
- group: commercial
  href: https://artifacts.apis.io/embl-ebi/terms/embl-ebi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/embl-ebi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/embl-ebi/eligibility/embl-ebi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/embl-ebi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/embl-ebi/data-license/embl-ebi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/embl-ebi-data-license.yml
coverage:
  checked: '2026-10-14'
  detail: The EMBL-EBI website provides documentation but no discoverable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.ebi.ac.uk
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-14'
description: The European Bioinformatics Institute (EMBL-EBI) is a world‑leading centre for bioinformatics research and services, providing freely accessible data resources, tools and databases to the global scientific community. It supports a wide range of life‑science research, from genomics and proteomics to structural biology and systems biology, and collaborates internationally to advance open science and data sharing.
image: https://acxngcvroo.cloudimg.io/v7/www.embl.org/files/wp-content/uploads/EMBL-EBI-home-hero-cells_2021-1-scaled.jpeg?width=1600
layout: provider
modified: '2026-10-14'
name: EMBL-EBI
nav: Providers
network: true
overview: 'EMBL-EBI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bioinformatics, Data, Research, and Open Science.


  EMBL-EBI''s developer surface includes support and 13 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 11.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.11
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 62.5
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 12.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/embl-ebi/embl-ebi-2026-11-03T131447.png
security:
- kind: domain-security
  name: EMBL-EBI Domain Security
  slug: embl-ebi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: EMBL-EBI Vulnerability Disclosure
  slug: embl-ebi-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: embl-ebi
tags:
- Company
- Bioinformatics
- Data
- Research
- Open Science
- Europe
website: https://www.ebi.ac.uk
---
