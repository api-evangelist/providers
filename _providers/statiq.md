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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/statiq/conformance/statiq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/statiq-conformance.yml
- group: agent
  href: https://artifacts.apis.io/statiq/well-known/statiq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/statiq-well-known.yml
- group: other
  href: https://artifacts.apis.io/statiq/hosts/statiq-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/statiq-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://www.statiq.in/
- group: auth
  href: https://artifacts.apis.io/statiq/security/statiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/statiq-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.statiq.in/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.statiq.in/privacy-policy-page
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.statiq.in/termsandconditions-page
- group: operate
  title: ''
  type: Support
  url: https://www.statiq.in/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/charger-statiq
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.statiq.in/privacy-policy-page
coverage:
  checked: '2026-12-23'
  detail: Statiq's CSMS and EVlinq OCPI roaming platform are offered only through a 'Request Form' / 'Talk to an Expert' enquiry on statiq.in, with no public API reference, spec or developer portal.
  evidence:
  - status: 200
    url: https://www.statiq.in/ev-charging-software/evlinq
  - status: 200
    url: https://www.statiq.in/ev-charging-software/csms
  reason: sales-gate
  state: gated
created: '2026-12-23'
description: Statiq is an Indian electric-vehicle charging company (legal entity Sharify Service Private Limited) that operates a public fast-charging network, sells AC and DC chargers for homes, fleets and businesses, and runs the Statiq EV charging mobile app. It also offers a Charging Station Management System (CSMS) described as OCPI and OCPP compliant, and EVlinq, an OCPI-based roaming platform connecting charge point operators, eMobility service providers, OEMs and fleet operators through a single integration. Neither platform has public API documentation; access is arranged through a request form.
layout: provider
modified: '2026-12-23'
name: Statiq
nav: Providers
network: true
overview: 'Statiq is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Vehicles, EV Charging, Charging Networks, and OCPI.


  Statiq''s developer surface includes engineering blog, support, and 9 more developer resources.'
plans:
- name: Statiq Plans Pricing
  plan_count: 0
  slug: statiq-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Statiq Rate Limits
  slug: statiq-rate-limits
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.85
      facet: regulatory
      mean: 13.2
      score: 18.9
      weight: 0.15
    base: 9.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.74
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 4.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Statiq Domain Security
  slug: statiq-domain-security
  summary_line: TLSv1.3 · DMARC
slug: statiq
tags:
- Company
- Electric Vehicles
- EV Charging
- Charging Networks
- OCPI
- OCPP
- Roaming
- India
- Energy
website: https://www.statiq.in/
---
