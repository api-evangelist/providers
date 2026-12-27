---
access_model:
  confidence: medium
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: DarkFunnels provides a WhatsApp AI sales‑agent platform; the documentation is markdown and does not expose a machine‑readable API specification.
  name: DarkFunnels API
  slug: darkfunnels-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/darkfunnels-ai/rate-limits/darkfunnels-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/darkfunnels-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/darkfunnels-ai/plans/darkfunnels-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/darkfunnels-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/darkfunnels-ai/llms/darkfunnels-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/darkfunnels-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/darkfunnels-ai/a2a/darkfunnels-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/darkfunnels-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/darkfunnels-ai/mcp/darkfunnels-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/darkfunnels-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/darkfunnels-ai/well-known/darkfunnels-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/darkfunnels-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/darkfunnels-ai/hosts/darkfunnels-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/darkfunnels-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/darkfunnels-ai/vendors/darkfunnels-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/darkfunnels-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/darkfunnels-ai/security/darkfunnels-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/darkfunnels-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://darkfunnels.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.darkfunnels.ai/en
- group: docs
  title: ''
  type: Documentation
  url: https://docs.darkfunnels.ai/en
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.darkfunnels.ai/en/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.darkfunnels.ai/en/getting-started/pricing
- group: start
  title: ''
  type: SignUp
  url: https://optimind.darkfunnels.ai/register
- group: operate
  title: ''
  type: Support
  url: https://darkfunnels.ai/agents
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://darkfunnels.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://darkfunnels.ai/terminos
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/darkfunnels-ai
- group: commercial
  href: https://artifacts.apis.io/darkfunnels-ai/terms/darkfunnels-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/darkfunnels-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/darkfunnels-ai/privacy/darkfunnels-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/darkfunnels-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/darkfunnels-ai/eligibility/darkfunnels-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/darkfunnels-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/darkfunnels-ai/ai-preferences/darkfunnels-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/darkfunnels-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/darkfunnels-ai/data-license/darkfunnels-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/darkfunnels-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/darkfunnels-ai/optimind-skills
coverage:
  checked: '2026-10-30'
  detail: Documentation is provided as markdown pages without any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://docs.darkfunnels.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: DarkFunnels AI provides AI‑powered sales agents for WhatsApp, enabling businesses in Peru and Latin America to automate customer interactions, quote products, process payments, and record orders without needing Meta’s Business API. The platform offers a remote MCP server for integration with Claude, ChatGPT, or other tools, and includes a 7‑day trial with credit. It emphasizes human control, privacy, and compliance, targeting Spanish‑speaking merchants.
image: https://darkfunnels.ai/favicon.ico?v=20260924-1
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.darkfunnels.ai.
  name: darkfunnels-ai MCP Server
  slug: darkfunnels-ai-mcp-yml
modified: '2026-10-29'
name: darkfunnels-ai
nav: Providers
network: true
overview: 'darkfunnels-ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, WhatsApp, Sales Automation, Peru, and Automation.


  darkfunnels-ai''s developer surface includes documentation, getting-started guide, pricing, signup flow, support, and 20 more developer resources.'
plans:
- name: darkfunnels-ai Plans Pricing
  plan_count: 2
  slug: darkfunnels-ai-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: darkfunnels-ai Rate Limits
  slug: darkfunnels-ai-rate-limits
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 32.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.41
  coverage:
    artifact_dirs: 18
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.2
    discoverability: 66.7
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - peru
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/darkfunnels-ai/darkfunnels-ai-2026-11-03T130109.png
security:
- kind: domain-security
  name: darkfunnels-ai Domain Security
  slug: darkfunnels-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: darkfunnels-ai
tags:
- Artificial Intelligence
- WhatsApp
- Sales Automation
- Peru
- Automation
website: https://darkfunnels.ai/
---
