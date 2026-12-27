---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: Agenlify MCP provides a Machine-Readable Control Protocol for interacting with Agenlify's AI agent directory.
  name: Agenlify MCP
  slug: agenlify-mcp
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/agenlify-ai/plans/agenlify-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agenlify-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/agenlify-ai/mcp/agenlify-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agenlify-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/agenlify-ai/hosts/agenlify-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agenlify-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/agenlify-ai/vendors/agenlify-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agenlify-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agenlify.ai/terms/
- group: operate
  title: ''
  type: Support
  url: https://agenlify.ai/categories/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agenlify.ai/privacy/
- group: start
  title: ''
  type: Login
  url: https://agenlify.ai/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://agenlify.ai/compare/?agents=intercom-fin,tidio-lyro,gorgias-ai-agent
- group: auth
  href: https://artifacts.apis.io/agenlify-ai/security/agenlify-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agenlify-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agenlify.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://agenlify.ai/developers/mcp/
- group: company
  title: ''
  type: Blog
  url: https://agenlify.ai/blog/
- group: company
  title: ''
  type: About
  url: https://agenlify.ai/about/
- group: commercial
  href: https://artifacts.apis.io/agenlify-ai/terms/agenlify-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agenlify-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agenlify-ai/privacy/agenlify-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agenlify-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agenlify-ai/eligibility/agenlify-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agenlify-ai-eligibility.yml
coverage:
  checked: '2026-11-01'
  detail: The provider only offers an MCP endpoint requiring POST, with no public OpenAPI or other machine-readable contract.
  evidence:
  - status: 405
    url: https://agenlify.ai/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: Agenlify is a directory that helps individuals and small teams choose AI agents for specific tasks. It catalogs over 470 AI products across categories like research, building, content creation, data analysis, automation, and customer support. The site provides detailed reviews, pricing, setup limits, and source links, aiming to simplify the selection process for AI tools.
image: https://agenlify.ai/social.svg
layout: provider
mcp_servers:
- description: Remote MCP server at agenlify.ai.
  name: Agenlify MCP Server
  slug: agenlify-ai-mcp-yml
modified: '2026-10-31'
name: Agenlify
nav: Providers
network: true
overview: 'Agenlify is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Directory, Tools, Comparison, and Agents.


  Agenlify''s developer surface includes support, getting-started guide, documentation, engineering blog, and 13 more developer resources.'
plans:
- name: Agenlify Plans Pricing
  plan_count: 5
  slug: agenlify-ai-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 24.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.26
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 27.9
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agenlify-ai/agenlify-ai-2026-12-08T091526.png
security:
- kind: domain-security
  name: Agenlify Domain Security
  slug: agenlify-ai-domain-security
  summary_line: TLSv1.3
slug: agenlify-ai
tags:
- Artificial Intelligence
- Directory
- Tools
- Comparison
- Agents
website: https://agenlify.ai/
---
