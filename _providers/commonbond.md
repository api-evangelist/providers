---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: auth
  href: https://artifacts.apis.io/commonbond/security/commonbond-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commonbond-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://commonbond.co
coverage:
  checked: '2026-08-09'
  detail: CommonBond wound down after exiting student loan refinancing in 2022; commonbond.co is now a ParkingCrew "Buy this domain" holding page and every path on it — including the former Postman documented API host api-docs.commonbond.co — answers HTTP 410 Gone, and the CommonBond GitHub organization holds zero public repositories.
  evidence:
  - status: 410
    url: http://commonbond.co/
  - status: 410
    url: http://api-docs.commonbond.co/
  - status: 410
    url: http://commonbond.co/.well-known/security.txt
  - status: 410
    url: http://commonbond.co/openapi.json
  - status: 200
    url: https://api.github.com/orgs/commonbond
  reason: defunct
  state: none
created: '2026-08-09'
description: CommonBond was a New York City based financial technology lender founded in 2011 by David Klein, Michael Taormina and Jessup Shean that refinanced student loans for university graduates and originated in-school loans for MBA, law, medical and engineering students, later adding Parent PLUS refinancing and a solar/green home-improvement lending product. It raised institutional debt and equity financing, including a $35M Series B in 2015 and a $150M lending partnership with Nelnet, and operated a consumer lending platform at commonbond.co with an externally documented Postman based API at api-docs.commonbond.co. The company exited student loan refinancing in 2022 after the federal payment and interest pause removed much of the refinance market, pivoted to solar lending, and subsequently wound down. As of this profile the commonbond.co domain is parked and every path on it, including the former API documentation host, returns HTTP 410 Gone, so no public API surface remains to profile.
layout: provider
modified: '2026-09-15'
name: CommonBond
nav: Providers
network: true
overview: CommonBond is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Lending, and Student Loans.
random_paper: 28
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 3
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
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/commonbond/commonbond-2026-10-11T184305.png
security:
- kind: domain-security
  name: CommonBond Domain Security
  slug: commonbond-domain-security
  summary_line: TLSv1.3
slug: commonbond
tags:
- Company
- Financial Services
- Fintech
- Lending
- Student Loans
- Consumer Finance
- Defunct
website: https://commonbond.co
---
