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
- description: API for Nodiom Cloud platform, documented at the Docs page.
  name: Nodiom Cloud API
  slug: nodiom-cloud-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/nodiom-md/plans/nodiom-md-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nodiom-md-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.nodiom.md/security
- group: agent
  href: https://artifacts.apis.io/nodiom-md/well-known/nodiom-md-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nodiom-md-well-known.yml
- group: other
  href: https://artifacts.apis.io/nodiom-md/hosts/nodiom-md-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nodiom-md-hosts.yml
- group: other
  href: https://artifacts.apis.io/nodiom-md/vendors/nodiom-md-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nodiom-md-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nodiom.md/terms
- group: operate
  title: ''
  type: Support
  url: https://www.nodiom.md/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nodiom.md/privacy
- group: auth
  href: https://artifacts.apis.io/nodiom-md/security/nodiom-md-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nodiom-md-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nodiom-md/security/nodiom-md-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nodiom-md-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nodiom.md/
- group: docs
  title: ''
  type: Documentation
  url: https://app.nodiom.md/docs
- group: docs
  title: ''
  type: APIReference
  url: https://app.nodiom.md/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nodiom.md/pricing
- group: auth
  title: ''
  type: Security
  url: https://www.nodiom.md/security
- group: other
  title: ''
  type: OpenSource
  url: https://www.nodiom.md/open-source
- group: start
  title: ''
  type: SignUp
  url: https://app.nodiom.md/sign-up
coverage:
  checked: '2026-11-19'
  detail: Docs page renders via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://app.nodiom.md/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: Nodiom provides a platform for AI agents to coordinate work, keep tools and memory, and manage tasks. It offers a cloud service where agents can track what needs to be done, who is responsible, and await approvals. The system integrates with Claude, ChatGPT, Cursor, and any MCP client, enabling seamless collaboration among multiple AI assistants.
image: https://www.nodiom.md/opengraph-image?e73f8f1857f3a21f
layout: provider
modified: '2026-11-19'
name: Nodiom
nav: Providers
network: true
overview: 'Nodiom is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Collaboration, Task Management, Automation, and Company.


  Nodiom''s developer surface includes support, documentation, API reference, pricing, signup flow, and 12 more developer resources.'
plans:
- name: Nodiom Plans Pricing
  plan_count: 3
  slug: nodiom-md-plans-pricing
random_paper: 20
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 26.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nodiom Domain Security
  slug: nodiom-md-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Nodiom Trust Center
  slug: nodiom-md-trust-center
  summary_line: SOC 2, ISO 27001
slug: nodiom-md
tags:
- Artificial Intelligence
- Collaboration
- Task Management
- Automation
- Company
website: https://www.nodiom.md/
---
