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
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Rankvisit provides AI‑powered analytics via a read‑only API connecting Google Search Console, Google Analytics, Bing Webmaster Tools and privacy‑friendly analytics platforms.
  name: Rankvisit API
  slug: rankvisit-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/rankvisit-com/plans/rankvisit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rankvisit-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rankvisit-com/changelog/rankvisit-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rankvisit-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/rankvisit-com/conformance/rankvisit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rankvisit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rankvisit-com/llms/rankvisit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rankvisit-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/rankvisit-com/mcp/rankvisit-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rankvisit-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rankvisit-com/well-known/rankvisit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rankvisit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rankvisit-com/hosts/rankvisit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rankvisit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rankvisit-com/vendors/rankvisit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rankvisit-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://rankvisit.com/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://rankvisit.com/changelog
- group: auth
  href: https://artifacts.apis.io/rankvisit-com/security/rankvisit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rankvisit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rankvisit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rankvisit.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://rankvisit.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://rankvisit.com/blog
- group: operate
  title: ''
  type: Support
  url: https://rankvisit.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rankvisit.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rankvisit.com/terms
coverage:
  detail: Docs page renders via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://rankvisit.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Rankvisit is an AI‑powered analytics assistant that connects Google Search Console, Google Analytics and privacy‑friendly analytics platforms like Fathom and Simple Analytics to large language models such as Claude and ChatGPT. It lets users ask natural‑language questions about their website traffic, providing insights like which pages get many impressions but few visits, and offers tools for title and description optimization. Rankvisit reads data read‑only, never stores search or analytics data, and emphasizes privacy‑first principles. Developed by Halfmage, a small software studio in Wrocław, Poland, it aims to help web creators make data‑driven decisions without compromising user privacy.
image: https://rankvisit.com/social.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at rankvisit.com requiring OAuth.
  name: Rankvisit MCP Server
  slug: rankvisit-com-mcp-yml
modified: '2026-11-22'
name: Rankvisit
nav: Providers
network: true
overview: 'Rankvisit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Analytics, SEO, and Privacy.


  Rankvisit''s developer surface includes changelog, documentation, pricing, engineering blog, support, and 13 more developer resources.'
plans:
- name: Rankvisit Plans Pricing
  plan_count: 2
  slug: rankvisit-com-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 24.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.96
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rankvisit Domain Security
  slug: rankvisit-com-domain-security
  summary_line: TLSv1.3
slug: rankvisit-com
tags:
- Company
- Artificial Intelligence
- Analytics
- SEO
- Privacy
website: https://rankvisit.com/
---
