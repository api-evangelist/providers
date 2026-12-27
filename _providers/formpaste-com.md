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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Formpaste provides a free contact form API for submitting forms via https://api.formpaste.com/submit and related endpoints.
  name: Formpaste API
  slug: formpaste-api
artifact_total: 6
asyncapis:
- description: ''
  name: Formpaste Com Webhooks
  slug: formpaste-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/formpaste-com/plans/formpaste-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formpaste-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/formpaste-com/asyncapi/formpaste-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/formpaste-com-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/formpaste-com/authentication/formpaste-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/formpaste-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/formpaste-com/llms/formpaste-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/formpaste-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/formpaste-com/mcp/formpaste-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/formpaste-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/formpaste-com/hosts/formpaste-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formpaste-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/formpaste-com/vendors/formpaste-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/formpaste-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/formpaste-com/security/formpaste-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formpaste-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://formpaste.com/
- group: docs
  title: ''
  type: Documentation
  url: https://formpaste.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://formpaste.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://formpaste.com/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://formpaste.com/help
- group: company
  title: ''
  type: Blog
  url: https://formpaste.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://formpaste.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://formpaste.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://formpaste.com/privacy
- group: commercial
  href: https://artifacts.apis.io/formpaste-com/terms/formpaste-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/formpaste-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/formpaste-com/privacy/formpaste-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/formpaste-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/formpaste-com/eligibility/formpaste-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/formpaste-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/formpaste-com/data-license/formpaste-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/formpaste-com-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: Documentation pages are rendered via JavaScript and block direct spec discovery.
  evidence:
  - status: 200
    url: https://formpaste.com/docs/reference/options
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-30'
description: Formpaste provides a free contact form API that developers can integrate into HTML, Astro, React, Next.js, and other web projects. It offers spam filtering without CAPTCHAs, supports up to 250 submissions per month for free, and includes features like AI assistance, customizable templates, and a dashboard for managing submissions. The service aims to simplify form handling for developers and AI agents, providing a ready-to-use endpoint and documentation for quick integration.
image: https://formpaste.com/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.formpaste.com requiring an API key.
  name: formpaste-com MCP Server
  slug: formpaste-com-mcp-yml
modified: '2026-10-30'
name: formpaste-com
nav: Providers
network: true
overview: 'formpaste-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Form, Contact, and Free.


  The formpaste-com catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  formpaste-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: formpaste-com Plans Pricing
  plan_count: 2
  slug: formpaste-com-plans-pricing
random_paper: 21
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 37.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.88
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 46.5
    discoverability: 66.7
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/formpaste-com/formpaste-com-2026-11-03T132239.png
security:
- kind: authentication
  name: formpaste-com Authentication
  slug: formpaste-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: formpaste-com Domain Security
  slug: formpaste-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: formpaste-com
tags:
- Company
- Form
- Contact
- Free
website: https://formpaste.com/
---
