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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/alida-biosciences/hosts/alida-biosciences-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alida-biosciences-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.alidabio.com/news/alidabio-launches-epiplex-platform-to-advance-epitranscriptomic-research-business-wire-feb-5-2025/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alidabio
- group: auth
  href: https://artifacts.apis.io/alida-biosciences/security/alida-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alida-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.alidabio.com/
- group: company
  title: ''
  type: Blog
  url: https://www.alidabio.com/blog-post/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alidabio.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alidabio.com/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://www.alidabio.com/contact-us/
- group: commercial
  href: https://artifacts.apis.io/alida-biosciences/terms/alida-biosciences-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alida-biosciences-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alida-biosciences/privacy/alida-biosciences-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alida-biosciences-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alida-biosciences/eligibility/alida-biosciences-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alida-biosciences-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/alida-biosciences/data-license/alida-biosciences-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alida-biosciences-data-license.yml
coverage:
  checked: '2026-10-05'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found at the API host (api.alidabio.com) despite probing common spec endpoints.
  evidence:
  - status: 0
    url: https://api.alidabio.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-24'
description: Alida Biosciences (operating as AlidaBio) is a San Diego‑based biotechnology company founded in 2020 that develops innovative platforms for analyzing RNA modifications. Their EpiPlex™ platform enables high‑throughput profiling of m6A, inosine, pseudouridine and RNA expression in a single workflow, supporting research, diagnostics and therapeutic discovery. The company aims to unlock the epitranscriptomic layer of gene regulation to advance precision medicine.
layout: provider
modified: '2026-09-24'
name: Alida Biosciences
nav: Providers
network: true
overview: 'Alida Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, RNA, Epitranscriptomics, and San Diego.


  Alida Biosciences'' developer surface includes engineering blog and 12 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.86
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
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alida-biosciences/alida-biosciences-2026-11-03T120625.png
security:
- kind: domain-security
  name: Alida Biosciences Domain Security
  slug: alida-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alida-biosciences
tags:
- Company
- Biotechnology
- RNA
- Epitranscriptomics
- San Diego
website: https://www.alidabio.com/
---
