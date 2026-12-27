---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
  score: 24.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for GTM platform providing AI‑driven sales assistance.
  name: GTM API
  slug: gtm-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/gtm-work-com/authentication/gtm-work-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gtm-work-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/gtm-work-com/llms/gtm-work-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gtm-work-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gtm-work-com/mcp/gtm-work-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gtm-work-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gtm-work-com/well-known/gtm-work-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gtm-work-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gtm-work-com/hosts/gtm-work-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gtm-work-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gtm-work-com/vendors/gtm-work-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gtm-work-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gtm-work.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gtm-work.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://gtm-work.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://gtm-work.com/changelog
- group: start
  title: ''
  type: SignUp
  url: https://app.gtm-work.com/signup`
- group: start
  title: ''
  type: GettingStarted
  url: https://gtm-work.com/agent-setup/prompt
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gtm-work.com/
- group: auth
  href: https://artifacts.apis.io/gtm-work-com/security/gtm-work-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gtm-work-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gtm-work.com/
coverage:
  checked: '2026-11-11'
  detail: Docs are public HTML but no OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://docs.gtm-work.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Gtm provides AI‑driven agents that help founders and sales teams identify buying signals, track accounts, and prioritize outreach. The platform creates autonomous agents that surface actionable insights, enabling revenue teams to focus on high‑value prospects and accelerate growth. It combines real‑time data with machine learning to deliver a proactive sales assistant for modern businesses.
image: https://gtm-work.com/og/home-4c63f5997b.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.gtm-work.com.
  name: Gtm MCP Server
  slug: gtm-work-com-mcp-yml
modified: '2026-11-10'
name: Gtm
nav: Providers
network: true
overview: 'Gtm is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Sales, Revenue, Automation, and Software-as-a-Service.


  Gtm''s developer surface includes authentication, pricing, changelog, signup flow, getting-started guide, documentation, and 9 more developer resources.'
plans:
- name: Gtm Plans Pricing
  plan_count: 0
  slug: gtm-work-com-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 16.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.96
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gtm-work-com/gtm-work-com-2026-12-08T213509.png
security:
- kind: authentication
  name: Gtm Authentication
  slug: gtm-work-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Gtm Domain Security
  slug: gtm-work-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gtm-work-com
tags:
- Artificial Intelligence
- Sales
- Revenue
- Automation
- Software-as-a-Service
website: https://gtm-work.com/
---
