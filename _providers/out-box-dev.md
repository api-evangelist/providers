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
- description: API for Outbox platform allowing AI agents to publish HTML artifacts via HTTP endpoints.
  name: Outbox API
  slug: outbox-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/out-box-dev/plans/out-box-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/out-box-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/out-box-dev/llms/out-box-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/out-box-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/out-box-dev/well-known/out-box-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/out-box-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/out-box-dev/well-known/out-box-dev-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/out-box-dev-api-security.txt
- group: agent
  href: https://artifacts.apis.io/out-box-dev/well-known/out-box-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/out-box-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/out-box-dev/hosts/out-box-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/out-box-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/out-box-dev/vendors/out-box-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/out-box-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/out-box-dev/packages/out-box-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/out-box-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/out-box-dev/packages/out-box-dev-packages.yml
  title: ''
  type: Packages
  url: packages/out-box-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://out-box.dev/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://out-box.dev/support
- group: operate
  title: ''
  type: StatusPage
  url: https://out-box.dev/status
- group: start
  title: ''
  type: SignUp
  url: https://out-box.dev/signup/email
- group: auth
  title: ''
  type: Security
  url: https://out-box.dev/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://out-box.dev/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://out-box.dev/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://out-box.dev/en/guides
- group: auth
  href: https://artifacts.apis.io/out-box-dev/security/out-box-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/out-box-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/out-box-dev/security/out-box-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/out-box-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://out-box.dev/
coverage:
  checked: '2026-11-20'
  detail: Documentation pages are JavaScript-rendered and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://out-box.dev/en/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: Outbox provides a platform where AI agents can publish HTML artifacts to private links per person, with alerts when opened, optional passwords and expirations. It supports team spaces for shared client links and personal libraries for agents' outputs, offering permanent, citable URLs and versioned, shareable content.
image: https://out-box.dev/static/og/outbox-og-en.png
layout: provider
modified: '2026-11-20'
name: Outbox
nav: Providers
network: true
overview: 'Outbox is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Publishing, Private Links, Team Collaboration, and Documentation.


  Outbox''s developer surface includes support, signup flow, pricing, documentation, and 16 more developer resources.'
plans:
- name: Outbox Plans Pricing
  plan_count: 5
  slug: out-box-dev-plans-pricing
random_paper: 2
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    base: 27.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.21
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Outbox Domain Security
  slug: out-box-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Outbox Vulnerability Disclosure
  slug: out-box-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: out-box-dev
tags:
- Artificial Intelligence
- Publishing
- Private Links
- Team Collaboration
- Documentation
website: https://out-box.dev/
---
