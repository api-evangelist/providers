---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/betterpost-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/betterpost-ai/llms/betterpost-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/betterpost-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/betterpost-ai/mcp/betterpost-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/betterpost-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/betterpost-ai/well-known/betterpost-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/betterpost-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/betterpost-ai/hosts/betterpost-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/betterpost-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/betterpost-ai/vendors/betterpost-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/betterpost-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://betterpost.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://betterpost.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://betterpost.ai/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://betterpost.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://betterpost.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/betterpost
- group: auth
  href: https://artifacts.apis.io/betterpost-ai/security/betterpost-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/betterpost-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://betterpost.ai/
- group: commercial
  href: https://artifacts.apis.io/betterpost-ai/terms/betterpost-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/betterpost-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/betterpost-ai/privacy/betterpost-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/betterpost-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/betterpost-ai/eligibility/betterpost-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/betterpost-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/betterpost-ai/ai-preferences/betterpost-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/betterpost-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/betterpost-ai/data-license/betterpost-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/betterpost-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/betterpost/betterpost-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://betterpost.ai/.well-known/skills/index.json
coverage:
  checked: '2026-11-02'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://betterpost.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: BetterPost is a writing tool that surfaces this week’s most relevant articles, blogs, and news, then drafts a complete post with working links. It provides timely, well‑sourced drafts for newsletters, blog articles, LinkedIn, and social threads, grounded in dated sources. Ten free generations are available with no signup, making it easy for agents to call and get publish‑ready content.
image: https://betterpost.ai/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at betterpost.ai.
  name: BetterPost MCP Server
  slug: betterpost-ai-mcp-yml
modified: '2026-11-02'
name: BetterPost
nav: Providers
network: true
overview: 'BetterPost is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Content Generation, AI Writing, Newsletters, and Energy News.


  BetterPost''s developer surface includes support, documentation, engineering blog, and 18 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 13.2
      score: 7.4
      weight: 0.15
    base: 18.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.84
  coverage:
    artifact_dirs: 28
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BetterPost Authentication
  slug: betterpost-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: BetterPost Domain Security
  slug: betterpost-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: betterpost
  slug: betterpost-ai-skill
  url: https://artifacts.apis.io/betterpost-ai/skills/betterpost-ai-skill.md
slug: betterpost-ai
tags:
- Content Generation
- AI Writing
- Newsletters
- Energy News
website: https://betterpost.ai/
---
