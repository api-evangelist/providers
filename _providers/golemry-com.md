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
api_count: 0
artifact_total: 4
common:
- group: docs
  title: ''
  type: Documentation
  url: https://docs.golemry.com/
- group: commercial
  href: https://artifacts.apis.io/golemry-com/plans/golemry-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/golemry-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://golemry.com/security
- group: agent
  href: https://artifacts.apis.io/golemry-com/llms/golemry-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/golemry-com-llms.txt
- group: other
  href: https://artifacts.apis.io/golemry-com/hosts/golemry-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/golemry-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/golemry-com/vendors/golemry-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/golemry-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://golemry.com/security
- group: operate
  title: ''
  type: Roadmap
  url: https://golemry.com/roadmap
- group: start
  title: ''
  type: Login
  url: https://golemry.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.golemry.com/getting-started/quickstart/
- group: auth
  href: https://artifacts.apis.io/golemry-com/security/golemry-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/golemry-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/golemry-com/security/golemry-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/golemry-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/golemry-com/security/golemry-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/golemry-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://golemry.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://golemry.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://golemry.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://golemry.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://golemry.com/privacy
coverage:
  checked: '2026-11-10'
  detail: Docs site renders HTML with JavaScript and provides no machine‑readable OpenAPI/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://docs.golemry.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: Golemry provides a platform to automate recurring tasks using AI agents. Users can define workflows that run on schedules or triggers in the cloud, with overseers reviewing results. The service integrates with various connectors like Notion, Gmail, Shopify, Zoom, HubSpot, Airtable, Stripe, QuickBooks, Mailchimp, Google Calendar, and more, enabling seamless automation across tools. Golemry aims to simplify task automation without the need for constant supervision, offering a low-code interface for building and managing AI-driven processes.
image: https://golemry.com/og-image.png
layout: provider
modified: '2026-11-10'
name: Golemry
nav: Providers
network: true
overview: 'Golemry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automation, Artificial Intelligence, Integration, and Low-Code.


  Golemry''s developer surface includes documentation, getting-started guide, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Golemry Plans Pricing
  plan_count: 4
  slug: golemry-com-plans-pricing
random_paper: 11
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 26.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.23
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 14.3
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
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/golemry-com/golemry-com-2026-12-08T213010.png
security:
- kind: domain-security
  name: Golemry Domain Security
  slug: golemry-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Golemry Vulnerability Disclosure
  slug: golemry-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Golemry Trust Center
  slug: golemry-com-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: golemry-com
tags:
- Company
- Automation
- Artificial Intelligence
- Integration
- Low-Code
website: https://golemry.com/
---
