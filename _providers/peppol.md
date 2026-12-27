---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
- description: Peppol provides a lookup service and testbed for electronic invoicing. Documentation is available at the Peppol documentation site. No machine‑readable API contract was found.
  name: Peppol API
  slug: peppol-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/peppol/plans/peppol-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/peppol-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/peppol/conformance/peppol-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peppol-conformance.yml
- group: other
  href: https://artifacts.apis.io/peppol/hosts/peppol-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peppol-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://peppol.org/support/?service-desk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peppol.org/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://peppol.org/news/
- group: docs
  title: ''
  type: Documentation
  url: https://peppol.org/documentation/
- group: auth
  href: https://artifacts.apis.io/peppol/security/peppol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peppol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peppol.org/
coverage:
  checked: '2026-11-16'
  detail: Documentation pages are public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract was discovered.
  evidence:
  - status: 200
    url: https://peppol.org/documentation/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: OpenPeppol is a not‑for‑profit organisation that operates the Peppol network, enabling interoperable electronic invoicing and other digital trade documents across Europe and beyond. It develops and maintains the Peppol standards, provides a lookup service, testbed, and supports participants in adopting the network.
layout: provider
modified: '2026-11-16'
name: Peppol network (OpenPeppol)
nav: Providers
network: true
overview: 'Peppol network (OpenPeppol) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Peppol, e-Delivery, Digital Trade, Interoperability, and Open Source.


  Peppol network (OpenPeppol)''s developer surface includes support, documentation, and 7 more developer resources.'
plans:
- name: Peppol network (OpenPeppol) Plans Pricing
  plan_count: 40
  slug: peppol-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 17.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.65
  coverage:
    artifact_dirs: 12
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.6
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
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Peppol network (OpenPeppol) Domain Security
  slug: peppol-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: peppol
tags:
- Peppol
- e-Delivery
- Digital Trade
- Interoperability
- Open Source
website: https://peppol.org/
---
