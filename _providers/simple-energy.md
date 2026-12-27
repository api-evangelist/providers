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
- group: auth
  href: https://artifacts.apis.io/simple-energy/security/simple-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simple-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simpleenergy.com/
created: '2026-07-17'
description: Simple Energy was a portfolio company of Techstars, surfaced and added to the API Evangelist network as a stub for enrichment. As of the 2026-07 enrichment pass, its domain simpleenergy.com no longer hosts a product site; it returns a static page stating the domain is owned by Uplight and immediately redirects to uplight.com. Probing found no public API surface for Simple Energy - no api/developer/docs subdomains resolve, no .well-known endpoints, no OpenAPI, no llms.txt - so this remains an identity-only company record.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/simple-energy.png
layout: provider
modified: '2026-09-15'
name: Simple Energy
nav: Providers
network: true
overview: Simple Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, and Defunct.
random_paper: 25
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 3
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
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
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/simple-energy/simple-energy-2026-09-02T155531.png
security:
- kind: domain-security
  name: Simple Energy Domain Security
  slug: simple-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: simple-energy
tags:
- Company
- Energy
- Defunct
website: https://simpleenergy.com/
---
