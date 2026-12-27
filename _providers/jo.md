---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
- description: API for Jo AI assistant platform
  name: Jo API
  slug: jo-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/jo/llms/jo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jo-llms.txt
- group: other
  href: https://artifacts.apis.io/jo/hosts/jo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jo-hosts.yml
- group: other
  href: https://artifacts.apis.io/jo/vendors/jo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jo-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.askjo.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.askjo.ai/
- group: start
  title: ''
  type: SignUp
  url: https://askjo.ai/signup?return_to=%2Fapp&method=email&signup_source=homepage_ai_computer_family
- group: company
  title: ''
  type: Blog
  url: https://blog.askjo.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://askjo.ai/use/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.askjo.ai/
- group: auth
  href: https://artifacts.apis.io/jo/security/jo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://askjo.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://askjo.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://askjo.ai/terms
- group: operate
  title: ''
  type: FAQ
  url: https://askjo.ai/faq
- group: auth
  href: https://artifacts.apis.io/jo/security/jo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://askjo.ai
coverage:
  checked: '2026-12-17'
  detail: Documentation site renders via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.askjo.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Jo is a private AI assistant platform that helps users manage to‑do lists, shop, and automate personal tasks across iMessage, WhatsApp, Telegram, and email. It offers features like grocery list integration with Whole Foods, meal‑prep recipe suggestions, email monitoring, multi‑shop inquiries, and automatic short‑form video creation. Jo emphasizes privacy, stating data will never be sold or used to train frontier AI models, and provides customizable AI behavior with credit‑card payment capabilities.
image: https://askjo.ai/static/og-image.jpg?v=20260915
layout: provider
modified: '2026-12-17'
name: Jo
nav: Providers
network: true
overview: 'Jo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Jo''s developer surface includes support, signup flow, engineering blog, getting-started guide, documentation, FAQ, and 10 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 18.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.78
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 17.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Jo Domain Security
  slug: jo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jo
tags:
- Company
website: https://askjo.ai
---
