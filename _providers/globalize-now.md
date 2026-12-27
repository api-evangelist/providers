---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Globalize.now localization platform
  name: Globalize.now API
  slug: globalize-now-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/globalize-now/plans/globalize-now-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/globalize-now-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/globalize-now/cli/globalize-now-cli.yml
  title: ''
  type: CLI
  url: cli/globalize-now-cli.yml
- group: auth
  href: https://artifacts.apis.io/globalize-now/authentication/globalize-now-authentication.yml
  title: ''
  type: Authentication
  url: authentication/globalize-now-authentication.yml
- group: agent
  href: https://artifacts.apis.io/globalize-now/llms/globalize-now-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/globalize-now-llms.txt
- group: agent
  href: https://artifacts.apis.io/globalize-now/well-known/globalize-now-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/globalize-now-well-known.yml
- group: other
  href: https://artifacts.apis.io/globalize-now/hosts/globalize-now-hosts.yml
  title: ''
  type: Hosts
  url: hosts/globalize-now-hosts.yml
- group: other
  href: https://artifacts.apis.io/globalize-now/vendors/globalize-now-vendors.yml
  title: ''
  type: Vendors
  url: vendors/globalize-now-vendors.yml
- group: build
  href: https://artifacts.apis.io/globalize-now/packages/globalize-now-packages.yml
  title: ''
  type: SDKs
  url: packages/globalize-now-packages.yml
- group: build
  href: https://artifacts.apis.io/globalize-now/packages/globalize-now-packages.yml
  title: ''
  type: Packages
  url: packages/globalize-now-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://globalize.now/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://globalize.now/en/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://globalize.now/en/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/globalize-now
- group: start
  title: ''
  type: DeveloperPortal
  url: https://globalize.now/en/developers/
- group: company
  title: ''
  type: Blog
  url: https://globalize.now/en/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.globalize.now/hc/docs/articles/1777553943-setup-stalled-or-producing-unexpected-output
- group: docs
  title: ''
  type: Documentation
  url: https://help.globalize.now/
- group: auth
  href: https://artifacts.apis.io/globalize-now/security/globalize-now-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/globalize-now-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://globalize.now/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/globalize-now/globalize-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/globalize-now/lovable-i18n
coverage:
  checked: '2026-11-10'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://globalize.now/en/developers/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: Globalize.now provides AI‑powered localization infrastructure that converts your codebase once – hard‑coded UI strings become translation keys and locale files – then keeps translations in sync on every Git push. It supports i18n for frameworks like Lovable, Cursor and Next.js, offering automatic translation updates without manual exports or review queues, reducing i18n debt and streamlining multilingual releases.
image: https://globalize.now/og-image.png
layout: provider
modified: '2026-11-10'
name: Globalize.now
nav: Providers
network: true
overview: 'Globalize.now is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Localization, AI Translation, Developer Tools, and Git Integration.


  Globalize.now''s developer surface includes CLI, authentication, pricing, engineering blog, getting-started guide, documentation, and 15 more developer resources.'
plans:
- name: Globalize.now Plans Pricing
  plan_count: 3
  slug: globalize-now-plans-pricing
random_paper: 18
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 29.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.74
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 66.7
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/globalize-now/globalize-now-2026-12-08T212520.png
security:
- kind: authentication
  name: Globalize.now Authentication
  slug: globalize-now-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Globalize.now Domain Security
  slug: globalize-now-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: globalize-now
tags:
- Localization
- AI Translation
- Developer Tools
- Git Integration
website: https://globalize.now/
---
