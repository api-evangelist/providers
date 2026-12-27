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
- description: API documentation not publicly machine‑readable; website provides company information.
  name: Bond Biosciences API
  slug: bond-biosciences-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bond-biosciences/hosts/bond-biosciences-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bond-biosciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/bond-biosciences/vendors/bond-biosciences-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bond-biosciences-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bond.bio/terms-of-use
- group: company
  title: ''
  type: Newsroom
  url: https://bond.bio/news
- group: other
  title: ''
  type: Leadership
  url: https://bond.bio/leadership
- group: auth
  href: https://artifacts.apis.io/bond-biosciences/security/bond-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bond-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bond.bio/
- group: commercial
  href: https://artifacts.apis.io/bond-biosciences/terms/bond-biosciences-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bond-biosciences-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bond-biosciences/eligibility/bond-biosciences-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bond-biosciences-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bond-biosciences/data-license/bond-biosciences-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bond-biosciences-data-license.yml
coverage:
  checked: '2026-10-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on bond.bio or api.bond.bio.
  evidence:
  - status: 404
    url: https://bond.bio/openapi.json
  - status: 404
    url: https://bond.bio/openapi.json
  - status: 404
    url: https://bond.bio/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-02'
description: Bond Biosciences, Inc. is a privately held, clinical‑stage biopharmaceutical company focused on discovering and developing first‑in‑class non‑absorbed oral therapeutics that bind excess ions locally in the gastrointestinal tract to treat or prevent ion‑related human diseases. Their lead candidate, BBI‑001, aims to provide a safe, convenient solution for conditions such as hyperphosphatemia and hyperkalemia, leveraging a novel mechanism of action to improve patient outcomes.
image: http://static1.squarespace.com/static/60045b52399ee75bb3ff31e2/t/60270719db0e8560d0e7d00d/1618406397224/bond-biosciences-social-sharing-logo-600x600.png?format=1500w
layout: provider
modified: '2026-10-02'
name: Bond Biosciences
nav: Providers
network: true
overview: Bond Biosciences is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharma, Therapeutics, Ion‑related diseases, and Clinical Stage.
random_paper: 23
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 9.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.38
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 8.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bond-biosciences/bond-biosciences-2026-11-03T122158.png
security:
- kind: domain-security
  name: Bond Biosciences Domain Security
  slug: bond-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bond-biosciences
tags:
- Company
- Biopharma
- Therapeutics
- Ion‑related diseases
- Clinical Stage
website: https://bond.bio/
---
