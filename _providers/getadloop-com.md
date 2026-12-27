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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AdLoop API provides endpoints for managing ad campaigns and retrieving performance data via AI assistants. Documentation is available at the developer portal.
  name: AdLoop API
  slug: adloop-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/getadloop-com/plans/getadloop-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getadloop-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/getadloop-com/authentication/getadloop-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getadloop-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/getadloop-com/llms/getadloop-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getadloop-com-llms.txt
- group: other
  href: https://artifacts.apis.io/getadloop-com/a2a/getadloop-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getadloop-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/getadloop-com/hosts/getadloop-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getadloop-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getadloop-com/vendors/getadloop-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getadloop-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getadloop.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.getadloop.com/register?lang=de
- group: auth
  title: ''
  type: Security
  url: https://getadloop.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getadloop.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://getadloop.com/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getadloop.com/reference/tools
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getadloop.com/quickstart/cloud
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getadloop.com/
- group: auth
  href: https://artifacts.apis.io/getadloop-com/security/getadloop-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getadloop-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getadloop.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.getadloop.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.getadloop.com/.well-known/skills/index.json
coverage:
  checked: '2026-11-09'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.getadloop.com/reference/tools
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: AdLoop provides an AI‑powered bridge between Google Ads, Google Analytics and major LLMs, enabling marketers to query ad performance, manage campaigns and automate reporting via Claude, ChatGPT, Cursor and other AI assistants. The platform offers a cloud service hosted on European infrastructure, with GDPR‑compliant data handling, open‑source core, and integrations for Google Ads, Reddit Ads, GA4, Tag Manager, Search Console, Merchant Center and PageSpeed. Users can sign up for free, connect their accounts in two clicks, and interact with their ad data through natural‑language prompts, improving efficiency and reducing manual work.
image: https://getadloop.com/og.png
layout: provider
modified: '2026-11-09'
name: AdLoop
nav: Providers
network: true
overview: 'AdLoop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Artificial Intelligence, Analytics, Agency Tools, and Open Source.


  AdLoop''s developer surface includes authentication, signup flow, pricing, API reference, getting-started guide, documentation, and 12 more developer resources.'
plans:
- name: AdLoop Plans Pricing
  plan_count: 3
  slug: getadloop-com-plans-pricing
random_paper: 3
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 29.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.48
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 45.8
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 29.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getadloop-com/getadloop-com-2026-12-08T211935.png
security:
- kind: authentication
  name: AdLoop Authentication
  slug: getadloop-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AdLoop Domain Security
  slug: getadloop-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getadloop-com
tags:
- Advertising
- Artificial Intelligence
- Analytics
- Agency Tools
- Open Source
- GDPR
- Cloud
website: https://getadloop.com/
---
