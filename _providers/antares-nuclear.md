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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/antares-nuclear/hosts/antares-nuclear-hosts.yml
  title: ''
  type: Hosts
  url: hosts/antares-nuclear-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://antaresindustries.com/press
- group: auth
  href: https://artifacts.apis.io/antares-nuclear/security/antares-nuclear-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/antares-nuclear-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://antaresindustries.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://antaresindustries.com/terms-and-conditions
- group: commercial
  href: https://artifacts.apis.io/antares-nuclear/terms/antares-nuclear-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/antares-nuclear-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/antares-nuclear/eligibility/antares-nuclear-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/antares-nuclear-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/antares-nuclear/ai-preferences/antares-nuclear-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/antares-nuclear-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/antares-nuclear/data-license/antares-nuclear-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/antares-nuclear-data-license.yml
coverage:
  checked: 2026-09-25
  detail: No public developer program or API documentation discovered.
  evidence:
  - status: NXDOMAIN
    url: https://api.antaresindustries.com
  reason: no-developer-program
  state: none
created: '2026-09-25'
description: Antares Nuclear is a company developing factory‑produced, deployable fission microreactors for strategic energy applications. The firm aims to provide compact, safe, and scalable nuclear power solutions for remote locations, military bases, and emerging markets, leveraging advanced modular reactor technology to deliver reliable clean energy with minimal infrastructure.
image: https://framerusercontent.com/assets/FGog662ATrkuDu572NcG6USO5w.png
layout: provider
modified: '2026-09-25'
name: Antares Nuclear
nav: Providers
network: true
overview: Antares Nuclear is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Nuclear, Energy, Microreactor, and Defense.
random_paper: 21
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 8.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.73
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 7.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/antares-nuclear/antares-nuclear-2026-10-11T095744.png
security:
- kind: domain-security
  name: Antares Nuclear Domain Security
  slug: antares-nuclear-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: antares-nuclear
tags:
- Company
- Nuclear
- Energy
- Microreactor
- Defense
website: https://antaresindustries.com/
---
