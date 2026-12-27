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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Managed AI platform API documented at docs.mspilot.io
  name: MSPilot API
  slug: mspilot-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/mspilot/changelog/mspilot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mspilot-changelog.yml
- group: design
  href: https://artifacts.apis.io/mspilot/conformance/mspilot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mspilot-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mspilot/llms/mspilot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mspilot-llms.txt
- group: other
  href: https://artifacts.apis.io/mspilot/a2a/mspilot-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mspilot-a2a.yml
- group: agent
  href: https://artifacts.apis.io/mspilot/well-known/mspilot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mspilot-well-known.yml
- group: other
  href: https://artifacts.apis.io/mspilot/hosts/mspilot-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mspilot-hosts.yml
- group: other
  href: https://artifacts.apis.io/mspilot/vendors/mspilot-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mspilot-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mspilot.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mspilot.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mspilot.io/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kolima
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.mspilot.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mspilot.io/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mspilot.io/
- group: auth
  href: https://artifacts.apis.io/mspilot/security/mspilot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mspilot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mspilot.io
created: '2026-12-22'
description: MSPilot provides a managed AI platform for Managed Service Providers (MSPs) to resell governed AI tools to their clients. The solution offers shadow AI blocking, data residency, compliance controls, and multi‑tenant isolation, enabling MSPs to monetize AI while protecting client data. Backed by Y Combinator and built on AI infrastructure, MSPilot integrates with existing RMM and PSA stacks, offering a turnkey, results‑based pricing model.
layout: provider
modified: '2026-12-22'
name: MSPilot
nav: Providers
network: true
overview: 'MSPilot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Managed Service, MSP, Platform, and Y Combinator.


  MSPilot''s developer surface includes changelog, pricing, getting-started guide, documentation, and 12 more developer resources.'
plans:
- name: MSPilot Plans Pricing
  plan_count: 0
  slug: mspilot-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 20.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.88
  coverage:
    artifact_dirs: 12
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 60.7
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MSPilot Domain Security
  slug: mspilot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mspilot
tags:
- Artificial Intelligence
- Managed Service
- MSP
- Platform
- Y Combinator
website: https://mspilot.io
---
