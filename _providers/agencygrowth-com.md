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
    agent_card: conformant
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
  score: 10.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Agency Growth platform, documented via MCP endpoint but no machine‑readable contract found.
  name: Agency Growth API
  slug: agency-growth-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/agencygrowth-com/plans/agencygrowth-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agencygrowth-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/agencygrowth-com/llms/agencygrowth-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agencygrowth-com-llms.txt
- group: other
  href: https://artifacts.apis.io/agencygrowth-com/a2a/agencygrowth-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agencygrowth-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/agencygrowth-com/mcp/agencygrowth-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agencygrowth-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/agencygrowth-com/hosts/agencygrowth-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agencygrowth-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agencygrowth-com/vendors/agencygrowth-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agencygrowth-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://agencygrowth.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://agencygrowth.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://agencygrowth.com/grok-bot-setup
- group: auth
  href: https://artifacts.apis.io/agencygrowth-com/security/agencygrowth-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agencygrowth-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agencygrowth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://agencygrowth.com/mcp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agencygrowth.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agencygrowth.com/terms
- group: commercial
  href: https://artifacts.apis.io/agencygrowth-com/terms/agencygrowth-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agencygrowth-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agencygrowth-com/privacy/agencygrowth-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agencygrowth-com-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/agencygrowth-com/ai-preferences/agencygrowth-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agencygrowth-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agencygrowth-com/data-license/agencygrowth-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agencygrowth-com-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: MCP endpoint requires POST and returns error, no OpenAPI or other spec discovered.
  evidence:
  - status: 405
    url: https://agencygrowth.com/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: Agency Growth provides AI-powered agents that help marketing agencies automate content creation, client outreach, and revenue growth. Their platform offers tools for generating social media posts, videos, and carousels, as well as AI-driven lead generation and client retention solutions. The service includes a customizable Growth Plan, white‑label AI agents, and integrations with popular tools, aiming to boost agency efficiency and scale without hiring additional staff.
image: https://agencygrowth.com/opengraph-image?2496c4313993d7e4
layout: provider
mcp_servers:
- description: Remote MCP server at agencygrowth.com.
  name: Agency Growth MCP Server
  slug: agencygrowth-com-mcp-yml
modified: '2026-10-31'
name: Agency Growth
nav: Providers
network: true
overview: 'Agency Growth is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Artificial Intelligence, Automation, Software-as-a-Service, and Agency.


  Agency Growth''s developer surface includes support, pricing, getting-started guide, documentation, and 14 more developer resources.'
plans:
- name: Agency Growth Plans Pricing
  plan_count: 5
  slug: agencygrowth-com-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 24.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.79
  coverage:
    artifact_dirs: 16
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
    developer_ergonomics: 25.6
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.8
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
screenshot: https://apis.io/screenshots/agencygrowth-com/agencygrowth-com-2026-12-08T091523.png
security:
- kind: domain-security
  name: Agency Growth Domain Security
  slug: agencygrowth-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agencygrowth-com
tags:
- Marketing
- Artificial Intelligence
- Automation
- Software-as-a-Service
- Agency
website: https://agencygrowth.com/
---
