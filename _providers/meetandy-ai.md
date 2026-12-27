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
    agent_card: false
    agent_skills: documented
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
    mcp_server: verified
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
  score: 9.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://meetandy.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/meetandy-ai/plans/meetandy-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meetandy-ai-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://meetandy.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.meetandy.ai/en/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.meetandy.ai/en/docs/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/meettomorrow
- group: start
  title: ''
  type: SignUp
  url: https://meetandy.ai/design-partners
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meetandy.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meetandy.ai/privacy
- group: agent
  href: https://artifacts.apis.io/meetandy-ai/mcp/meetandy-ai-mcp.yml
  title: MeetAndy MCP server
  type: MCPServer
  url: mcp/meetandy-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/meetandy-ai/skills/_index.yml
  title: MeetAndy Claude Code skills
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/meetandy-ai/llms/meetandy-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meetandy-ai-llms.txt
- group: operate
  href: https://artifacts.apis.io/meetandy-ai/changelog/meetandy-ai-changelog.yml
  title: MeetAndy release notes
  type: ChangeLog
  url: changelog/meetandy-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/meetandy-ai/security/meetandy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meetandy-ai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/meetandy-ai/terms/meetandy-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/meetandy-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/meetandy-ai/privacy/meetandy-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/meetandy-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/meetandy-ai/eligibility/meetandy-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/meetandy-ai-eligibility.yml
created: '2026-07-17'
description: 'MeetAndy (operated by MeetTomorrow Inc.) is an AI project assistant — an "AI teammate" that lives in Slack, Google Chat, GitHub, GitLab, and Jira and turns plain-language requests into reviewable plans, opens pull requests, runs CI, and reports back. Its Coding Agent writes the code Andy plans and hands off work to human review, while Team Memory preserves architectural decisions and conventions as searchable context. MeetAndy exposes an agent-native surface rather than a public REST API: a hosted MCP server (hub.meetandy.ai) for external tools like Claude Code to read tasks and Spaces, a published llms.txt, and public Claude Code Agent Skills. Founded 2024; backed by 500 Global and NVIDIA Inception.'
image: https://meetandy.ai/images/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at hub.meetandy.ai over HTTP; 3 tools listed.
  name: MeetAndy MCP server
  slug: meetandy
modified: '2026-07-20'
name: MeetAndy AI
nav: Providers
network: true
overview: 'MeetAndy AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Agents, Developer Tools, and DevOps.


  MeetAndy AI''s developer surface includes pricing, documentation, getting-started guide, signup flow, changelog, and 12 more developer resources.'
plans:
- name: MeetAndy AI Plans Pricing
  plan_count: 3
  slug: meetandy-ai-plans-pricing
random_paper: 22
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 28.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.43
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 58.3
    operational_transparency: 19.0
  previous_composite: 27.4
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meetandy-ai/meetandy-ai-2026-08-07T172522.png
security:
- kind: domain-security
  name: MeetAndy AI Domain Security
  slug: meetandy-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: address-pr-review
  slug: meetandy-ai-address-pr-review
  url: https://artifacts.apis.io/meetandy-ai/skills/meetandy-ai-address-pr-review.md
slug: meetandy-ai
tags:
- Company
- Artificial Intelligence
- Agents
- Developer Tools
- DevOps
- Software Delivery
- MCP
- Coding Agents
- Slack
- Project Management
website: https://meetandy.ai
---
