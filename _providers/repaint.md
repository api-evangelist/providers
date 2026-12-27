---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/repaint/plans/repaint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/repaint-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://repaint.com/abuse
- group: auth
  href: https://artifacts.apis.io/repaint/security/repaint-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/repaint-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/repaint/hosts/repaint-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/repaint-hosts.yml
- group: other
  href: https://artifacts.apis.io/repaint/vendors/repaint-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/repaint-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://repaint.com
- group: commercial
  title: ''
  type: Pricing
  url: https://repaint.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://repaint.com/blog
- group: operate
  title: ''
  type: Support
  url: https://repaint.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://repaint.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://repaint.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.repaint.com/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/repaint-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/RepaintHQ
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://repaint.com/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://repaint.com/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://repaint.com/dpa
- group: operate
  title: ''
  type: IncidentNotification
  url: https://repaint.com/dpa
- group: other
  title: ''
  type: NoticeAndAction
  url: https://repaint.com/abuse
- group: auth
  href: https://artifacts.apis.io/repaint/security/repaint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/repaint-domain-security.yml
coverage:
  checked: '2026-12-23'
  detail: Repaint sells a chat-driven AI site builder whose help center says integrations are built per site by the AI and code is not exportable; repaint.com publishes no API docs, SDK, OpenAPI or MCP documentation (/docs and /developers 404), and the api.repaint.com and app.repaint.com/mcp backends it runs are undocumented.
  evidence:
  - status: 200
    url: https://repaint.com/help/integrations
  - status: 404
    url: https://repaint.com/docs
  - status: 404
    url: https://repaint.com/developers
  - status: 404
    url: https://api.repaint.com/
  - status: 403
    url: https://app.repaint.com/mcp
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Repaint is a Y Combinator-backed AI business builder (operated by AutoEmber Inc., a Delaware corporation doing business as Repaint) that lets non-technical owners build websites, online stores, booking systems, memberships, courses and custom apps by chatting with AI, with built-in hosting, payments, email sending, customer accounts, data storage and dashboards. Integrations are built per site by the AI on request; Repaint does not publish a public developer API, SDK or documented MCP server, and it does not offer code export.
image: https://repaint.com/og-image.webp
layout: provider
modified: '2026-12-23'
name: Repaint
nav: Providers
network: true
overview: 'Repaint is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Website Builder, No-Code, E-Commerce, and Scheduling.


  Repaint''s developer surface includes pricing, engineering blog, support, and 17 more developer resources.'
plans:
- name: Repaint Plans Pricing
  plan_count: 2
  slug: repaint-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 18.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.17
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Repaint Domain Security
  slug: repaint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Repaint Vulnerability Disclosure
  slug: repaint-vulnerability-disclosure
  summary_line: contact published
slug: repaint
tags:
- Company
- AI Website Builder
- No-Code
- E-Commerce
- Scheduling
- Membership
- Email Marketing
- CRM
website: https://repaint.com
---
