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
api_count: 1
apis:
- description: Trial Commander provides a litigation readiness platform with case management, AI assistance, and integrations.
  name: Trial Commander API
  slug: trial-commander-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/trialcommander-com/plans/trialcommander-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trialcommander-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.trialcommander.com/security
- group: design
  href: https://artifacts.apis.io/trialcommander-com/conformance/trialcommander-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trialcommander-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trialcommander-com/llms/trialcommander-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trialcommander-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/trialcommander-com/well-known/trialcommander-com-trialcommander-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trialcommander-com-trialcommander-security.txt
- group: auth
  href: https://artifacts.apis.io/trialcommander-com/well-known/trialcommander-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trialcommander-com-security.txt
- group: auth
  href: https://artifacts.apis.io/trialcommander-com/well-known/trialcommander-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trialcommander-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/trialcommander-com/well-known/trialcommander-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trialcommander-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trialcommander-com/hosts/trialcommander-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trialcommander-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trialcommander.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://www.trialcommander.com/status
- group: start
  title: ''
  type: SignUp
  url: https://www.trialcommander.com/sign-up
- group: auth
  title: ''
  type: Security
  url: https://www.trialcommander.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trialcommander.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trialcommander.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.trialcommander.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.trialcommander.com/changelog
- group: auth
  href: https://artifacts.apis.io/trialcommander-com/security/trialcommander-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trialcommander-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trialcommander-com/security/trialcommander-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trialcommander-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trialcommander-com/security/trialcommander-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trialcommander-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trialcommander.com/
coverage:
  checked: '2026-11-27'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI, GraphQL or AsyncAPI spec is available.
  evidence:
  - status: 200
    url: https://www.trialcommander.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Trial Commander is a litigation readiness platform that helps law firms manage cases from start to trial. It offers matter management, deadline tracking, AI‑assisted drafting, discovery review, time‑tracking, billing, client portals, and trust accounting. Built for the age of AI, it supports civil litigation across multiple practice areas and provides state‑specific statutory content for Florida and Texas.
image: https://www.trialcommander.com/og.png
layout: provider
modified: '2026-11-26'
name: Trial Commander
nav: Providers
network: true
overview: 'Trial Commander is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Litigation, Legal Tech, Artificial Intelligence, Software-as-a-Service, and Platform.


  Trial Commander''s developer surface includes signup flow, pricing, documentation, changelog, and 17 more developer resources.'
plans:
- name: Trial Commander Plans Pricing
  plan_count: 5
  slug: trialcommander-com-plans-pricing
random_paper: 14
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 31.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.25
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trial Commander Domain Security
  slug: trialcommander-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Trial Commander Vulnerability Disclosure
  slug: trialcommander-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Trial Commander Trust Center
  slug: trialcommander-com-trust-center
  summary_line: SOC 2, HIPAA
slug: trialcommander-com
tags:
- Litigation
- Legal Tech
- Artificial Intelligence
- Software-as-a-Service
- Platform
website: https://trialcommander.com/
---
