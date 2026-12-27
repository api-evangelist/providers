---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Prismix AI hub providing status and news feeds
  name: Prismix API
  slug: prismix-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/prismix-dev/plans/prismix-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prismix-dev-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/prismix-dev/authentication/prismix-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prismix-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/prismix-dev/conformance/prismix-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prismix-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prismix-dev/llms/prismix-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prismix-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/prismix-dev/well-known/prismix-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/prismix-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/prismix-dev/well-known/prismix-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prismix-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/prismix-dev/hosts/prismix-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prismix-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/prismix-dev/vendors/prismix-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prismix-dev-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://prismix.dev/status
- group: operate
  title: ''
  type: Roadmap
  url: https://prismix.dev/roadmap
- group: company
  title: ''
  type: Newsroom
  url: https://prismix.dev/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Prismor
- group: docs
  title: ''
  type: Documentation
  url: https://prismix.dev/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://prismix.dev/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://prismix.dev/mcp-server
- group: auth
  href: https://artifacts.apis.io/prismix-dev/security/prismix-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/prismix-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/prismix-dev/security/prismix-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prismix-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prismix.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://prismix.dev/mcp
- group: company
  title: ''
  type: About
  url: https://prismix.dev/about
- group: operate
  title: ''
  type: Contact
  url: https://prismix.dev/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prismix.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prismix.dev/terms
- group: auth
  title: ''
  type: Security
  url: https://prismix.dev/security
- group: commercial
  title: ''
  type: Pricing
  url: https://prismix.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://prismix.dev/sign-in
coverage:
  checked: '2026-11-21'
  detail: Documentation pages are JavaScript‑rendered and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://prismix.dev/mcp/tag/reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: Prismix provides an AI hub that aggregates real‑time status, news, and troubleshooting guides for over 77 AI services and more than 500 MCP servers, including Claude and Cursor. The platform offers free access without signup, delivering incident feeds, RSS/Atom news, and a comprehensive overview of AI service health and updates.
image: https://prismix.dev/og.png
layout: provider
modified: '2026-11-21'
name: Prismix
nav: Providers
network: true
overview: 'Prismix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Hub, Status, News, and MCP.


  Prismix''s developer surface includes authentication, documentation, changelog, getting-started guide, API reference, pricing, signup flow, and 19 more developer resources.'
plans:
- name: Prismix Plans Pricing
  plan_count: 3
  slug: prismix-dev-plans-pricing
random_paper: 24
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 36.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.03
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 76.8
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.0
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Prismix Authentication
  slug: prismix-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Prismix Domain Security
  slug: prismix-dev-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Prismix Vulnerability Disclosure
  slug: prismix-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: prismix-dev
tags:
- Artificial Intelligence
- Hub
- Status
- News
- MCP
website: https://prismix.dev/
---
