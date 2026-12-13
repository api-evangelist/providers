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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: API for Keep collaborative workspace platform, as documented at the developer docs.
  name: Keep API
  slug: keep-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/hykeep-app/plans/hykeep-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hykeep-app-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/hykeep-app/security/hykeep-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hykeep-app-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/hykeep-app/llms/hykeep-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hykeep-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/hykeep-app/well-known/hykeep-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hykeep-app-security.txt
- group: agent
  href: https://artifacts.apis.io/hykeep-app/well-known/hykeep-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hykeep-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/hykeep-app/hosts/hykeep-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hykeep-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/hykeep-app/vendors/hykeep-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hykeep-app-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://hykeep.app/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hykeep.app/terms
- group: operate
  title: ''
  type: Support
  url: https://hykeep.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hykeep.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://hykeep.app/pricing
- group: start
  title: ''
  type: Login
  url: https://hykeep.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://hykeep.app/docs
- group: auth
  href: https://artifacts.apis.io/hykeep-app/security/hykeep-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hykeep-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hykeep-app/security/hykeep-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hykeep-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hykeep.app/
coverage:
  checked: '2026-11-12'
  detail: Docs page https://hykeep.app/docs is protected by Cloudflare bot challenge, requiring a browser to view.
  evidence:
  - status: 200
    url: https://hykeep.app/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: Keep is a collaborative workspace platform that unifies human team members and AI agents in a single shared project environment. It provides tools for requirements, tasks, documents, feedback, and decision tracking, enabling software delivery teams to coordinate work, capture context, and automate workflows across people and AI assistants. The platform includes features such as task boards, document vaults, AI‑driven suggestions, and integrations with popular development tools, aiming to streamline project management and accelerate delivery.
image: https://hykeep.app/og.png
layout: provider
modified: '2026-11-11'
name: Keep
nav: Providers
network: true
overview: 'Keep is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Collaboration, Project Management, AI Agents, Software Delivery, and Team Workspace.


  Keep''s developer surface includes support, pricing, documentation, and 14 more developer resources.'
plans:
- name: Keep Plans Pricing
  plan_count: 5
  slug: hykeep-app-plans-pricing
random_paper: 4
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 25.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.57
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 26.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hykeep-app/hykeep-app-2026-12-08T215604.png
security:
- kind: domain-security
  name: Keep Domain Security
  slug: hykeep-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Keep Vulnerability Disclosure
  slug: hykeep-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hykeep-app
tags:
- Collaboration
- Project Management
- AI Agents
- Software Delivery
- Team Workspace
website: https://hykeep.app/
---
