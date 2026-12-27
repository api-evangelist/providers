---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Documented HTTP ingress for Sanifu automations: the on_webhook_received trigger ("Custom Inbound API Event") generates a unique Sanifu HTTP endpoint per webhook to which a user-controlled or custom ex'
  name: Sanifu Custom Inbound API Event
  slug: custom-inbound-api-event
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/sanifu/plans/sanifu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sanifu-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sanifu/conventions/sanifu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sanifu-conventions.yml
- group: start
  href: https://artifacts.apis.io/sanifu/sandbox/sanifu-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sanifu-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/sanifu/security/sanifu-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sanifu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sanifu/authentication/sanifu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sanifu-authentication.yml
- group: other
  href: https://artifacts.apis.io/sanifu/hosts/sanifu-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sanifu-hosts.yml
- group: build
  href: https://artifacts.apis.io/sanifu/integrations/sanifu-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sanifu-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sanifu/vendors/sanifu-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sanifu-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sanifu/security/sanifu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sanifu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sanifu/security/sanifu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sanifu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sanifu.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sanifu.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sanifu.ai/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://sanifu.ai/blog
- group: company
  title: ''
  type: Newsroom
  url: https://sanifu.ai/press
- group: commercial
  title: ''
  type: Pricing
  url: https://sanifu.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://sanifu.ai/contact
- group: start
  title: ''
  type: SignUp
  url: https://sanifu.ai/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.sanifu.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sanifu.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sanifu.ai/privacy
coverage:
  checked: '2026-12-23'
  detail: docs.sanifu.ai documents workflow components and a per-webhook generated inbound JSON endpoint (on_webhook_received) but publishes no platform API reference, base URL or OpenAPI/AsyncAPI/GraphQL/MCP contract; spec paths on docs.sanifu.ai and app.sanifu.ai return the HTML catch-all.
  evidence:
  - status: 200
    url: https://docs.sanifu.ai/docs/generated/components/catalogue/triggers/webhook/on_webhook_received/OnWebhookReceivedModel
  - status: 200
    url: https://docs.sanifu.ai/docs/reference
  - status: 200
    url: https://docs.sanifu.ai/openapi.json
  - status: 200
    url: https://app.sanifu.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Sanifu (sanifu.ai) is a platform for independent consultants, domain experts and agencies to build, sell and manage AI automations for their clients. From one login it runs automations across every client with failure alerts, updates rolled out across clients, secure credential requests, a branded storefront and marketplace, and invoicing in the operator's own name, and its AI can build the automations and operational data apps itself. Backed by Y Combinator.
image: https://sanifu.ai/social/pages/home-20261124.jpg
layout: provider
modified: '2026-12-23'
name: Sanifu
nav: Providers
network: true
overview: 'Sanifu is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Automation, Workflow Automation, Agencies, and Consultants.


  Sanifu''s developer surface includes sandbox, authentication, documentation, getting-started guide, engineering blog, pricing, support, and 14 more developer resources.'
plans:
- name: Sanifu Plans Pricing
  plan_count: 3
  slug: sanifu-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Sanifu Rate Limits
  slug: sanifu-rate-limits
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 28.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.61
  coverage:
    artifact_dirs: 15
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sanifu Authentication
  slug: sanifu-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Sanifu Domain Security
  slug: sanifu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sanifu Vulnerability Disclosure
  slug: sanifu-vulnerability-disclosure
  summary_line: no policy recorded
slug: sanifu
tags:
- Company
- AI Automation
- Workflow Automation
- Agencies
- Consultants
- Data Apps
- Marketplace
- Y Combinator
website: https://sanifu.ai
---
