---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: API for Partelisto guest check‑in solution, documented at the Guides page.
  name: Partelisto API
  slug: partelisto-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/partelisto-es/plans/partelisto-es-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/partelisto-es-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/partelisto-es/security/partelisto-es-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/partelisto-es-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/partelisto-es/conformance/partelisto-es-conformance.yml
  title: ''
  type: Conformance
  url: conformance/partelisto-es-conformance.yml
- group: agent
  href: https://artifacts.apis.io/partelisto-es/llms/partelisto-es-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/partelisto-es-llms.txt
- group: auth
  href: https://artifacts.apis.io/partelisto-es/well-known/partelisto-es-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/partelisto-es-security.txt
- group: agent
  href: https://artifacts.apis.io/partelisto-es/well-known/partelisto-es-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/partelisto-es-well-known.yml
- group: other
  href: https://artifacts.apis.io/partelisto-es/hosts/partelisto-es-hosts.yml
  title: ''
  type: Hosts
  url: hosts/partelisto-es-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://partelisto.es/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://partelisto.es/privacy
- group: auth
  href: https://artifacts.apis.io/partelisto-es/security/partelisto-es-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/partelisto-es-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/partelisto-es/security/partelisto-es-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/partelisto-es-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://partelisto.es/
- group: commercial
  title: ''
  type: Pricing
  url: https://partelisto.es/pricing
- group: operate
  title: ''
  type: Support
  url: https://partelisto.es/contact
coverage:
  checked: '2026-11-20'
  detail: Documentation pages are static HTML without any OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://partelisto.es/guias
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Partelisto provides a web-based guest check‑in solution for Spanish hosts, automatically collecting required guest data and filing the SES.HOSPEDAJES report with the Ministry of the Interior. The service offers a free starter tier, paid plans with advanced PDF templates, and a referral program. It aims to simplify compliance for short‑term rentals, eliminating manual paperwork and ensuring timely reporting.
image: https://partelisto.es/sample-checkin-preview.svg
layout: provider
modified: '2026-11-20'
name: Partelisto
nav: Providers
network: true
overview: 'Partelisto is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Guest Checkin, SES Filing, and AI Integration.


  Partelisto''s developer surface includes pricing, support, and 12 more developer resources.'
plans:
- name: Partelisto Plans Pricing
  plan_count: 3
  slug: partelisto-es-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 21.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.9
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Partelisto Domain Security
  slug: partelisto-es-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Partelisto Vulnerability Disclosure
  slug: partelisto-es-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: partelisto-es
tags:
- Guest Checkin
- SES Filing
- AI Integration
website: https://partelisto.es/
---
