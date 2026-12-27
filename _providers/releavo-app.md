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
- description: API for Releavo platform, documented at the guides page.
  name: Releavo API
  slug: releavo-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/releavo-app/plans/releavo-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/releavo-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/releavo-app/llms/releavo-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/releavo-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/releavo-app/well-known/releavo-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/releavo-app-security.txt
- group: agent
  href: https://artifacts.apis.io/releavo-app/well-known/releavo-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/releavo-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/releavo-app/hosts/releavo-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/releavo-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/releavo-app/vendors/releavo-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/releavo-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://releavo.app/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://releavo.app/templates/release-notes
- group: auth
  href: https://artifacts.apis.io/releavo-app/security/releavo-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/releavo-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/releavo-app/security/releavo-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/releavo-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://releavo.app/
- group: docs
  title: ''
  type: Documentation
  url: https://releavo.app/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://releavo.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://releavo.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://releavo.app/privacy
- group: auth
  title: ''
  type: Security
  url: https://releavo.app/security
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://releavo.app/mcp
  - status: 200
    url: https://releavo.app/
  reason: partner-login
  state: gated
created: '2026-11-22'
description: Releavo provides an AI‑powered workspace that unifies product lifecycle management for software teams. It connects tools like Jira, GitHub, and Figma, offering AI‑generated PRDs, designs, code drafts, and release planning in a single loop. Teams can collaborate across roles, with AI handling repetitive drafting while humans approve decisions, ensuring a single source of truth from idea to release.
image: https://releavo.app/opengraph-image.png?opengraph-image.2i9msegbfpad3.png
layout: provider
modified: '2026-11-22'
name: Releavo
nav: Providers
network: true
overview: 'Releavo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Workspace, Product Management, Collaboration, and Software Teams.


  Releavo''s developer surface includes changelog, documentation, pricing, and 13 more developer resources.'
plans:
- name: Releavo Plans Pricing
  plan_count: 7
  slug: releavo-app-plans-pricing
random_paper: 36
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 24.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.35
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
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Releavo Domain Security
  slug: releavo-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Releavo Vulnerability Disclosure
  slug: releavo-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: releavo-app
tags:
- Artificial Intelligence
- Workspace
- Product Management
- Collaboration
- Software Teams
- Company
website: https://releavo.app/
---
