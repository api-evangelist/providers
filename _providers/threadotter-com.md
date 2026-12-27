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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Thread Otter extension integration
  name: Thread Otter API
  slug: thread-otter-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/threadotter-com/plans/threadotter-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/threadotter-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/threadotter-com/llms/threadotter-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/threadotter-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/threadotter-com/mcp/threadotter-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/threadotter-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/threadotter-com/hosts/threadotter-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/threadotter-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/threadotter-com/vendors/threadotter-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/threadotter-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/threadotter-com/security/threadotter-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/threadotter-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.threadotter.com/
- group: company
  title: ''
  type: Blog
  url: https://www.threadotter.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.threadotter.com/subreddit-rules/developer
- group: start
  title: ''
  type: GettingStarted
  url: https://www.threadotter.com/auth/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.threadotter.com/auth/sign-in
- group: commercial
  title: ''
  type: Pricing
  url: https://www.threadotter.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.threadotter.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.threadotter.com/auth/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.threadotter.com/terms
coverage:
  checked: '2026-11-26'
  detail: Developer portal pages are rendered via JavaScript and provide no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://www.threadotter.com/subreddit-rules/developer
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Thread Otter provides a browser extension that helps founders draft replies to social media threads, grounding responses in their product context using AI. It collects minimal account data, offers privacy controls, and integrates with platforms like Twitter and Reddit. The service includes features such as voice profiling, conversation history, and exportable data, while adhering to GDPR principles and offering clear data retention policies. Users can sign up for a free tier or upgrade via Stripe for additional capabilities.
image: https://www.threadotter.com/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at www.threadotter.com.
  name: Thread Otter MCP Server
  slug: threadotter-com-mcp-yml
modified: '2026-11-26'
name: Thread Otter
nav: Providers
network: true
overview: 'Thread Otter is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Productivity, Browser Extension, Social Media, and Startups.


  Thread Otter''s developer surface includes engineering blog, getting-started guide, pricing, signup flow, and 11 more developer resources.'
plans:
- name: Thread Otter Plans Pricing
  plan_count: 3
  slug: threadotter-com-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 23.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.91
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
    developer_ergonomics: 23.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Thread Otter Domain Security
  slug: threadotter-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: threadotter-com
tags:
- Artificial Intelligence
- Productivity
- Browser Extension
- Social Media
- Startups
website: https://www.threadotter.com/
---
