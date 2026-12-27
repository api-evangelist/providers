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
    consent_identity: false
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/sudio-io/changelog/sudio-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sudio-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/sudio-io/conformance/sudio-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sudio-io-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sudio-io/well-known/sudio-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sudio-io-security.txt
- group: agent
  href: https://artifacts.apis.io/sudio-io/well-known/sudio-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sudio-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/sudio-io/hosts/sudio-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sudio-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sudio.io/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://sudio.io/status
- group: auth
  title: ''
  type: Security
  url: https://sudio.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sudio.io/privacy-notice
- group: docs
  title: ''
  type: Documentation
  url: https://sudio.io/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://sudio.io/changelog
- group: auth
  href: https://artifacts.apis.io/sudio-io/security/sudio-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sudio-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sudio-io/security/sudio-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sudio-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sudio.io/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://sudio.io/mcp
  - status: 200
    url: https://sudio.io/
  reason: partner-login
  state: gated
created: '2026-11-25'
description: Sudio is an AI‑powered video studio that automatically creates tutorial videos from web applications. Users provide a link to a page, and Sudio’s agent records the UI flow, writes a script, voices it, and renders a polished video in multiple languages. The service includes storyboard planning, reusable media modules, and secure API access for agents via the BEST protocol. Built by Amarcode Studios Limited in the UK, Sudio emphasizes data privacy, agent‑only control, and transparent usage metering.
image: https://sudio.io/media/landing/hero-poster.jpg
layout: provider
modified: '2026-11-25'
name: Sudio
nav: Providers
network: true
overview: 'Sudio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Tutorial Videos, AI Presenter, Web App Documentation, and AI Agents.


  Sudio''s developer surface includes changelog, documentation, and 12 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 17.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.93
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 38.1
  previous_composite: 19.9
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
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sudio Domain Security
  slug: sudio-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Sudio Vulnerability Disclosure
  slug: sudio-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sudio-io
tags:
- Tutorial Videos
- AI Presenter
- Web App Documentation
- AI Agents
website: https://sudio.io/
---
