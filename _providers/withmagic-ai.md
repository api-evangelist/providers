---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote MCP server (no sign-in) that tells an AI assistant what AI work costs from prices posted on AI consultant websites, checks whether a quote is in the usual range, lists covered cities and return
  name: AI Agent Cost Checker MCP Server
  slug: ai-agent-cost-checker-mcp
- description: Remote MCP server (no sign-in) that estimates what a repeated business chore costs, what an AI fix costs from posted consultant prices, and how many months until it pays back, with checked consultants
  name: AI Payback Finder MCP Server
  slug: ai-payback-finder-mcp
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/withmagic-ai/integrations/withmagic-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/withmagic-ai-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/withmagic-ai/rate-limits/withmagic-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/withmagic-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/withmagic-ai/plans/withmagic-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/withmagic-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/withmagic-ai/conventions/withmagic-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/withmagic-ai-conventions.yml
- group: agent
  href: https://artifacts.apis.io/withmagic-ai/llms/withmagic-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/withmagic-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/withmagic-ai/hosts/withmagic-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/withmagic-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/withmagic-ai/vendors/withmagic-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/withmagic-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/withmagic-ai/security/withmagic-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withmagic-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withmagic.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://withmagic.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withmagic.ai/Terms
- group: docs
  title: ''
  type: Documentation
  url: https://aiconsultants.withmagic.ai/ai-agent-cost-checker/
- group: commercial
  title: ''
  type: Pricing
  url: https://aiconsultants.withmagic.ai/ai-agent-cost-checker/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://withmagic.ai/privacy
created: '2026-12-24'
description: WithMagic is the studio of Raj Lakhani in Hermosa Beach, California, which builds and runs small single-purpose web apps (Doctor Notes, SendLetters, Job Scout, Live Cash Poker, RingPilot) and the AI Consultants Directory. Its machine-readable surface is AI Agent Cost Checker, a free, no-sign-in remote MCP server listed in Claude's connector directory that estimates what AI agents, chatbots, phone agents and automation cost from prices posted on AI consultant websites and finds hand-checked consultants by US city, plus a sibling MCP server, AI Payback Finder, that estimates whether automating a business chore with AI pays back.
image: https://withmagic.ai/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at aiconsultants.withmagic.ai; 4 tools listed.
  name: WithMagic MCP Server
  slug: ai-agent-cost-checker
modified: '2026-12-24'
name: WithMagic
nav: Providers
network: true
overview: 'WithMagic is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Artificial Intelligence, AI Consultants, and Pricing.


  WithMagic''s developer surface includes documentation, pricing, and 12 more developer resources.'
plans:
- name: WithMagic Plans Pricing
  plan_count: 1
  slug: withmagic-ai-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 2
  name: WithMagic Rate Limits
  slug: withmagic-ai-rate-limits
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 20.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.95
  coverage:
    artifact_dirs: 11
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WithMagic Domain Security
  slug: withmagic-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: withmagic-ai
tags:
- Company
- MCP
- Artificial Intelligence
- AI Consultants
- Pricing
- Directories
- Small Business
website: https://withmagic.ai/
---
