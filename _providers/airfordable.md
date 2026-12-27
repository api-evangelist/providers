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
- description: API documented on the Airfordable website, but no machine‑readable contract was found.
  name: Airfordable API
  slug: airfordable-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/airfordable/security/airfordable-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/airfordable-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/airfordable/well-known/airfordable-v2-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/airfordable-v2-security.txt
- group: auth
  href: https://artifacts.apis.io/airfordable/well-known/airfordable-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/airfordable-security.txt
- group: agent
  href: https://artifacts.apis.io/airfordable/well-known/airfordable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/airfordable-well-known.yml
- group: other
  href: https://artifacts.apis.io/airfordable/hosts/airfordable-hosts.yml
  title: ''
  type: Hosts
  url: hosts/airfordable-hosts.yml
- group: other
  href: https://artifacts.apis.io/airfordable/vendors/airfordable-vendors.yml
  title: ''
  type: Vendors
  url: vendors/airfordable-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.airfordable.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airfordable.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.airfordable.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Airfordable
- group: auth
  href: https://artifacts.apis.io/airfordable/security/airfordable-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/airfordable-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/airfordable/security/airfordable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airfordable-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.airfordable.com
coverage:
  checked: '2026-12-07'
  detail: No OpenAPI, AsyncAPI, GraphQL or other contract was discoverable despite probing documented endpoints.
  evidence:
  - status: 0
    url: https://api.airfordable.com/openapi.json
  - status: 404
    url: https://v1.airfordable.com/openapi.json
  - status: 404
    url: https://v2.airfordable.com/openapi.json
  - status: 404
    url: https://www.airfordable.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Airfordable offers a flight purchase service that lets travelers buy airline tickets by paying a small upfront fraction and the remaining balance in flexible installments before departure. The platform aims to make air travel more affordable by providing layaway-style payment plans, with transparent terms and a user-friendly checkout experience. It targets consumers seeking budget-friendly travel options and partners with airlines to integrate installment financing into the booking flow.
image: https://v2.airfordable.com/share.png
layout: provider
modified: '2026-12-06'
name: Airfordable
nav: Providers
network: true
overview: Airfordable is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Flights, Payments, Installments, and Travel.
random_paper: 27
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 19.5
      score: 20.0
      weight: 0.15
    base: 12.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.29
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
    discoverability: 69.6
    operational_transparency: 14.3
  previous_composite: 12.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/airfordable/airfordable-2026-12-08T092345.png
security:
- kind: domain-security
  name: Airfordable Domain Security
  slug: airfordable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Airfordable Vulnerability Disclosure
  slug: airfordable-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: airfordable
tags:
- Company
- Flights
- Payments
- Installments
- Travel
website: https://www.airfordable.com
---
