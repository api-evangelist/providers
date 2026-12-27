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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/hubity-io/plans/hubity-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hubity-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hubity-io/changelog/hubity-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hubity-io-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://hubity.io/security
- group: design
  href: https://artifacts.apis.io/hubity-io/conformance/hubity-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hubity-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hubity-io/llms/hubity-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hubity-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/hubity-io/well-known/hubity-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hubity-io-security.txt
- group: agent
  href: https://artifacts.apis.io/hubity-io/well-known/hubity-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hubity-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/hubity-io/hosts/hubity-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hubity-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/hubity-io/vendors/hubity-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hubity-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hubity.io/terms
- group: operate
  title: ''
  type: Support
  url: https://hubity.io/support
- group: operate
  title: ''
  type: StatusPage
  url: https://hubity.io/status
- group: auth
  title: ''
  type: Security
  url: https://hubity.io/security
- group: operate
  title: ''
  type: Roadmap
  url: https://hubity.io/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hubity.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://hubity.io/plans
- group: company
  title: ''
  type: Newsroom
  url: https://hubity.io/press
- group: start
  title: ''
  type: Login
  url: https://hubity.io/login
- group: other
  title: ''
  type: Leadership
  url: https://hubity.io/features/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://hubity.io/changelog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.hubity.io/
- group: auth
  href: https://artifacts.apis.io/hubity-io/security/hubity-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hubity-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hubity-io/security/hubity-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hubity-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hubity-io/security/hubity-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hubity-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hubity.io/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://hubity.io/api/mcp
  - status: 401
    url: https://hubity.io/api/graphql
  - status: 401
    url: https://dev.hubity.io/mcp
  - status: 200
    url: https://hubity.io/
  reason: partner-login
  state: gated
created: '2026-11-11'
description: Hubity is a productivity hub that consolidates all company operations—clients, projects, finances, people, and team knowledge—into a single platform. It offers a unified workspace where teams can collaborate, access data, and receive AI‑driven answers from their own work, enhancing efficiency and decision‑making across the organization.
image: https://hubity.io/og?route=home&locale=en&shape=landscape&v=160.1.23608
layout: provider
modified: '2026-11-11'
name: Hubity
nav: Providers
network: true
overview: 'Hubity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Productivity, Business Intelligence, Knowledge Base, Team Collaboration, and Hub.


  Hubity''s developer surface includes changelog, support, pricing, documentation, and 21 more developer resources.'
plans:
- name: Hubity Plans Pricing
  plan_count: 4
  slug: hubity-io-plans-pricing
random_paper: 2
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    base: 31.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.89
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 69.6
    operational_transparency: 42.9
  previous_composite: 34.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hubity-io/hubity-io-2026-12-08T215325.png
security:
- kind: domain-security
  name: Hubity Domain Security
  slug: hubity-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Hubity Vulnerability Disclosure
  slug: hubity-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Hubity Trust Center
  slug: hubity-io-trust-center
  summary_line: SOC 2
slug: hubity-io
tags:
- Productivity
- Business Intelligence
- Knowledge Base
- Team Collaboration
- Hub
website: https://hubity.io/
---
