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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/s2reason-com/conformance/s2reason-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/s2reason-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/s2reason-com/llms/s2reason-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/s2reason-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/s2reason-com/well-known/s2reason-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/s2reason-com-security.txt
- group: agent
  href: https://artifacts.apis.io/s2reason-com/well-known/s2reason-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/s2reason-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/s2reason-com/hosts/s2reason-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/s2reason-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/s2reason-com/vendors/s2reason-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/s2reason-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://s2reason.com/terms
- group: auth
  title: ''
  type: Security
  url: https://s2reason.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://s2reason.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://s2reason.com/medicare-rate/releases
- group: auth
  href: https://artifacts.apis.io/s2reason-com/security/s2reason-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/s2reason-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/s2reason-com/security/s2reason-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/s2reason-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://s2reason.com/
coverage:
  checked: '2026-11-23'
  detail: Provider's site offers HTML docs but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://s2reason.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: 'S2Reason builds medical document software for three kinds of buyer. Desk is medical bill review software for anyone who has to defend what a medical bill should have cost: certified coders, nurses, physicians and bill review firms who write expert reports on medical charges. Desk runs in a dedicated single-tenant cloud the client controls, and the expert signs every report. New Jersey PIP law firms use PIP Engine, Brief Agent and the Provider Portal to process no-fault billing disputes and file arbitrations. RecordFlow sorts medical records into one file ordered by date of service, inside both systems or on its own. S2Reason also publishes free Medicare, New Jersey PIP and ambulance fee schedule lookups.'
image: https://s2reason.com/og/home.jpg
layout: provider
modified: '2026-11-23'
name: S2Reason
nav: Providers
network: true
overview: 'S2Reason is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical, Billing, Software, and Healthcare.


  S2Reason''s developer surface includes changelog and 12 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 12.1
      score: 21.3
      weight: 0.15
    base: 14.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.77
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: S2Reason Domain Security
  slug: s2reason-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: S2Reason Vulnerability Disclosure
  slug: s2reason-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: s2reason-com
tags:
- Medical
- Billing
- Software
- Healthcare
website: https://s2reason.com/
---
