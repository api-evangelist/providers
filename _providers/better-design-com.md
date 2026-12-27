---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Better Design UI component service
  name: Better Design API
  slug: better-design-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/better-design-com/plans/better-design-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/better-design-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/better-design-com/cli/better-design-com-cli.yml
  title: ''
  type: CLI
  url: cli/better-design-com-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://better-design.com/security
- group: agent
  href: https://artifacts.apis.io/better-design-com/llms/better-design-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/better-design-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/better-design-com/well-known/better-design-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/better-design-com-security.txt
- group: agent
  href: https://artifacts.apis.io/better-design-com/well-known/better-design-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/better-design-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/better-design-com/hosts/better-design-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/better-design-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/better-design-com/vendors/better-design-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/better-design-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://better-design.com/security
- group: start
  title: ''
  type: Login
  url: https://better-design.com/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/marvkr
- group: operate
  title: ''
  type: ChangeLog
  url: https://better-design.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://better-design.com/blog/connect-linear-mcp-to-codex
- group: auth
  href: https://artifacts.apis.io/better-design-com/security/better-design-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/better-design-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/better-design-com/security/better-design-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/better-design-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/better-design-com/security/better-design-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/better-design-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://better-design.com/
- group: docs
  title: ''
  type: Documentation
  url: https://better-design.com/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://better-design.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://better-design.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://better-design.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://better-design.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://better-design.com/support
- group: operate
  title: ''
  type: Contact
  url: https://better-design.com/contact
- group: commercial
  href: https://artifacts.apis.io/better-design-com/terms/better-design-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/better-design-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/better-design-com/privacy/better-design-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/better-design-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/better-design-com/eligibility/better-design-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/better-design-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/better-design-com/ai-preferences/better-design-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/better-design-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/better-design-com/data-license/better-design-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/better-design-com-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: Documentation is available but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec is published.
  evidence:
  - status: 200
    url: https://better-design.com/docs/icons.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: Better Design provides AI coding agents with real design systems, offering 87 components each through a single MCP server. It aims to replace generic-looking apps with brand‑consistent UI, enabling faster, higher‑quality development.
image: https://better-design.com/api/og/page?path=%2F&v=51c840621038
layout: provider
modified: '2026-11-02'
name: Better Design
nav: Providers
network: true
overview: 'Better Design is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Design, Artificial Intelligence, Components, MCP, and UI.


  Better Design''s developer surface includes CLI, changelog, getting-started guide, documentation, pricing, engineering blog, support, and 22 more developer resources.'
plans:
- name: Better Design Plans Pricing
  plan_count: 3
  slug: better-design-com-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: Better Design Rate Limits
  slug: better-design-com-rate-limits
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 39.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.06
  coverage:
    artifact_dirs: 26
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.1
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Better Design Authentication
  slug: better-design-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Better Design Domain Security
  slug: better-design-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Better Design Vulnerability Disclosure
  slug: better-design-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Better Design Trust Center
  slug: better-design-com-trust-center
  summary_line: trust center published
slug: better-design-com
tags:
- Design
- Artificial Intelligence
- Components
- MCP
- UI
website: https://better-design.com/
---
