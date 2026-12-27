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
  score: 0.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Create, plan, and write fact‑checked articles from your own code or AI agent. REST API v1 and an MCP server, API‑key auth.
  name: Blogo API
  slug: blogo-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/blogo/plans/blogo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blogo-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/blogo/llms/blogo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blogo-llms.txt
- group: agent
  href: https://artifacts.apis.io/blogo/mcp/blogo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/blogo-mcp.yml
- group: other
  href: https://artifacts.apis.io/blogo/hosts/blogo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blogo-hosts.yml
- group: other
  href: https://artifacts.apis.io/blogo/vendors/blogo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blogo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/blogo/security/blogo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blogo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.blogo.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.blogo.ai/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.blogo.ai/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.blogo.ai/onboarding
- group: operate
  title: ''
  type: Support
  url: https://www.blogo.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://www.blogo.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.blogo.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blogo.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blogo.ai/terms-of-service
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://www.blogo.ai/api/mcp
  - status: 200
    url: https://www.blogo.ai/
  reason: partner-login
  state: gated
created: '2026-12-02'
description: Blogo provides AI‑assisted B2B content creation tools that help marketers generate fact‑checked articles, blog posts, and product copy optimized for Google and AI search. The platform integrates with existing website content, offers a review workflow, and supports multiple content formats such as blog outlines, SEO briefs, and technical product descriptions. Users can customize prompts, collaborate on drafts, and export final markdown for publishing, ensuring high‑quality, searchable content that drives engagement and leads.
image: https://www.blogo.ai/media/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.blogo.ai requiring an API key.
  name: Blogo MCP Server
  slug: blogo-mcp-yml
modified: '2026-12-02'
name: Blogo
nav: Providers
network: true
overview: 'Blogo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Content, Marketing, B2B, and Automation.


  Blogo''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Blogo Plans Pricing
  plan_count: 4
  slug: blogo-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 23.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.11
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.1
  provenance:
    mcp: derived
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
  name: Blogo Domain Security
  slug: blogo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: blogo
tags:
- Artificial Intelligence
- Content
- Marketing
- B2B
- Automation
- Company
website: https://www.blogo.ai/
---
