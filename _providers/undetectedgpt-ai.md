---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/undetectedgpt-ai/llms/undetectedgpt-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/undetectedgpt-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/undetectedgpt-ai/mcp/undetectedgpt-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/undetectedgpt-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/undetectedgpt-ai/hosts/undetectedgpt-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/undetectedgpt-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/undetectedgpt-ai/vendors/undetectedgpt-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/undetectedgpt-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.undetectedgpt.ai/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.undetectedgpt.ai/dev/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.undetectedgpt.ai/dev/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/undetectedgpt-ai/security/undetectedgpt-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/undetectedgpt-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://undetectedgpt.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.undetectedgpt.ai/dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.undetectedgpt.ai/feature/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.undetectedgpt.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.undetectedgpt.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.undetectedgpt.ai/legal/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.undetectedgpt.ai/legal/privacy-policy
coverage:
  checked: '2026-11-27'
  detail: Documentation pages are served as a JavaScript single-page app, preventing machine‑readable contract extraction.
  evidence:
  - status: 200
    url: https://www.undetectedgpt.ai/dev/docs/api-reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: UndetectedGPT provides AI-powered tools that rewrite AI‑generated text to make it sound human and pass AI detectors. Founded in Montréal in November 2024, the service offers a Humanizer, Ghost Writer workspace, AI Detector, citation and reference generators, and a REST API plus MCP server for developers. It supports over 100 languages and offers a free tier with 1,000 words, targeting writers, marketers, students, and agencies seeking authentic‑sounding content.
image: https://www.undetectedgpt.ai/images/default-og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.undetectedgpt.ai requiring an API key.
  name: UndetectedGPT MCP Server
  slug: undetectedgpt-ai-mcp-yml
modified: '2026-11-27'
name: UndetectedGPT
nav: Providers
network: true
overview: 'UndetectedGPT is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Humanizer, Text Generation, and Tools.


  UndetectedGPT''s developer surface includes changelog, getting-started guide, documentation, API reference, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: UndetectedGPT Plans Pricing
  plan_count: 0
  slug: undetectedgpt-ai-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 20.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 50.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UndetectedGPT Domain Security
  slug: undetectedgpt-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: undetectedgpt-ai
tags:
- Artificial Intelligence
- Humanizer
- Text Generation
- Tools
website: https://undetectedgpt.ai/
---
