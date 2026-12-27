---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    auth_clarity: open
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free, no-login remote MCP connector that brings SkillsInput.ai career data into AI assistants. It exposes five tools (find_jobs_by_skill, nlp_search, skills_intelligence, career_roadmap, resume_genera
  name: SKILLSINPUT.AI MCP Server
  slug: skillsinput-ai-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/skillsinput-ai/plans/skillsinput-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skillsinput-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skillsinput-ai/conventions/skillsinput-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skillsinput-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/skillsinput-ai/authentication/skillsinput-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skillsinput-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/skillsinput-ai/llms/skillsinput-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skillsinput-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/skillsinput-ai/mcp/skillsinput-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/skillsinput-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/skillsinput-ai/mcp/skillsinput-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skillsinput-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/skillsinput-ai/hosts/skillsinput-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skillsinput-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/skillsinput-ai/integrations/skillsinput-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skillsinput-ai-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://skillsinput.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://skillsinput.ai/mcp.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skillsinput.ai/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skillsinput.ai/privacy-policy.html
- group: auth
  href: https://artifacts.apis.io/skillsinput-ai/security/skillsinput-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skillsinput-ai-domain-security.yml
created: '2026-11-30'
description: 'SKILLSINPUT.AI (also written SkillsInput.ai) is a free, skills-first career discovery platform: users enter a skill they already have (such as Excel, Python, nursing or sales) and get matching careers, natural-language job search, salary ranges, skills-demand insights, career roadmaps, resume drafts, Smart Apply cover letters and interview answers, with no login required. It also publishes a free remote MCP connector (https://mcp.skillsinput.ai/mcp) that exposes its career tools to AI assistants.'
image: https://skillsinput.ai/logo5.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.skillsinput.ai over streamable HTTP; 5 tools listed.
  name: SKILLSINPUT.AI MCP Server
  slug: skillsinput-chatgpt-mcp
modified: '2026-11-30'
name: SKILLSINPUT.AI
nav: Providers
network: true
overview: 'SKILLSINPUT.AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Careers, Job Search, Skills, and Artificial Intelligence.


  SKILLSINPUT.AI''s developer surface includes authentication, documentation, and 11 more developer resources.'
plans:
- name: SKILLSINPUT.AI Plans Pricing
  plan_count: 1
  slug: skillsinput-ai-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: SKILLSINPUT.AI Rate Limits
  slug: skillsinput-ai-rate-limits
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 18.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.18
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 18.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SKILLSINPUT.AI Authentication
  slug: skillsinput-ai-authentication
  summary_line: none · 1 scheme
- kind: domain-security
  name: SKILLSINPUT.AI Domain Security
  slug: skillsinput-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: skillsinput-ai
tags:
- Company
- Careers
- Job Search
- Skills
- Artificial Intelligence
- MCP
- Resume
- Salary Data
website: https://skillsinput.ai/
---
