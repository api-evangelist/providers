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
- description: Just Insure provides a platform for quoting, purchasing and servicing insurance policies via digital workflows.
  name: Just Insure API
  slug: just-insure-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/just-insure/vendors/just-insure-vendors.yml
  title: ''
  type: Vendors
  url: vendors/just-insure-vendors.yml
- group: other
  href: https://artifacts.apis.io/just-insure/hosts/just-insure-hosts.yml
  title: ''
  type: Hosts
  url: hosts/just-insure-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
- group: auth
  href: https://artifacts.apis.io/just-insure/security/just-insure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/just-insure-domain-security.yml
coverage:
  checked: '2026-12-05'
  detail: Provider website offers no public OpenAPI or other machine‑readable contract despite accessible documentation pages.
  evidence:
  - status: 404
    url: https://justinsure.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Just Insure is an emerging insurance technology platform that aims to simplify the process of obtaining and managing insurance policies for individuals and businesses. By leveraging modern APIs and digital workflows, Just Insure provides a streamlined experience for quoting, purchasing, and servicing insurance products, integrating with carriers and offering a user-friendly interface for policy management and claims handling.
layout: provider
modified: '2026-12-04'
name: Just Insure
nav: Providers
network: true
overview: Just Insure is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Fintech, and Platform.
random_paper: 1
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.42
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
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 2.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/just-insure/just-insure-2026-12-08T222213.png
security:
- kind: domain-security
  name: Just Insure Domain Security
  slug: just-insure-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: just-insure
tags:
- Company
- Insurance
- Fintech
- Platform
website: https://www.nasdaqprivatemarket.com/
---
