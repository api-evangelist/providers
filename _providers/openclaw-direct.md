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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for OpenClaw Direct platform, documented at the developer portal.
  name: OpenClaw Direct API
  slug: openclaw-direct-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/openclaw-direct/plans/openclaw-direct-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openclaw-direct-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://openclaw.direct/security
- group: auth
  href: https://artifacts.apis.io/openclaw-direct/authentication/openclaw-direct-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openclaw-direct-authentication.yml
- group: agent
  href: https://artifacts.apis.io/openclaw-direct/llms/openclaw-direct-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openclaw-direct-llms.txt
- group: agent
  href: https://artifacts.apis.io/openclaw-direct/well-known/openclaw-direct-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openclaw-direct-well-known.yml
- group: other
  href: https://artifacts.apis.io/openclaw-direct/hosts/openclaw-direct-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openclaw-direct-hosts.yml
- group: other
  href: https://artifacts.apis.io/openclaw-direct/vendors/openclaw-direct-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openclaw-direct-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.openclaw.direct/
- group: auth
  title: ''
  type: Security
  url: https://openclaw.direct/security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://openclaw.direct/for/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://openclaw.direct/blog/whatsapp-ban-openclaw-telegram-setup
- group: auth
  href: https://artifacts.apis.io/openclaw-direct/security/openclaw-direct-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/openclaw-direct-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/openclaw-direct/security/openclaw-direct-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openclaw-direct-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openclaw-direct/security/openclaw-direct-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openclaw-direct-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openclaw.direct/
- group: commercial
  title: ''
  type: Pricing
  url: https://openclaw.direct/pricing
- group: company
  title: ''
  type: Blog
  url: https://openclaw.direct/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openclaw.direct/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openclaw.direct/privacy
coverage:
  checked: '2026-11-20'
  detail: Developer portal pages are JavaScript‑rendered and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://openclaw.direct/for/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: OpenClaw Direct provides a managed AI assistant platform that allows teams to deploy isolated OpenClaw instances without running their own servers. The service offers guided setup, health checks, multiple pricing plans, and integrates with messaging channels like Telegram and Slack. It emphasizes data security with encrypted API keys and isolated resources, and includes trial credits for AI usage.
image: https://openclaw.direct/assets/banner-d9d3bed2.png
layout: provider
modified: '2026-11-19'
name: OpenClaw Direct
nav: Providers
network: true
overview: 'OpenClaw Direct is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Platform, Managed Service, Open Claw, and Assistant.


  OpenClaw Direct''s developer surface includes authentication, getting-started guide, pricing, engineering blog, and 15 more developer resources.'
plans:
- name: OpenClaw Direct Plans Pricing
  plan_count: 3
  slug: openclaw-direct-plans-pricing
random_paper: 17
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 30.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.7
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OpenClaw Direct Authentication
  slug: openclaw-direct-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OpenClaw Direct Domain Security
  slug: openclaw-direct-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: OpenClaw Direct Vulnerability Disclosure
  slug: openclaw-direct-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: OpenClaw Direct Trust Center
  slug: openclaw-direct-trust-center
  summary_line: SOC 2, GDPR
slug: openclaw-direct
tags:
- Artificial Intelligence
- Platform
- Managed Service
- Open Claw
- Assistant
website: https://openclaw.direct/
---
