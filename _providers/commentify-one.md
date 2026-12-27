---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Commentify is an MCP server that lets an AI agent read a team's design feedback from Figma, Jira and Notion, answer questions about it, and on the Pro plan reply in a thread or mark it done. Documente
  name: Commentify MCP Server
  slug: commentify-mcp-server
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/commentify-one/rate-limits/commentify-one-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/commentify-one-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/commentify-one/plans/commentify-one-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/commentify-one-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/commentify-one/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/commentify-one/changelog/commentify-one-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/commentify-one-changelog.yml
- group: design
  href: https://artifacts.apis.io/commentify-one/conventions/commentify-one-conventions.yml
  title: ''
  type: Conventions
  url: conventions/commentify-one-conventions.yml
- group: auth
  href: https://artifacts.apis.io/commentify-one/authentication/commentify-one-authentication.yml
  title: ''
  type: Authentication
  url: authentication/commentify-one-authentication.yml
- group: design
  href: https://artifacts.apis.io/commentify-one/conformance/commentify-one-conformance.yml
  title: ''
  type: Conformance
  url: conformance/commentify-one-conformance.yml
- group: agent
  href: https://artifacts.apis.io/commentify-one/mcp/commentify-one-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/commentify-one-mcp.yml
- group: agent
  href: https://artifacts.apis.io/commentify-one/well-known/commentify-one-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/commentify-one-well-known.yml
- group: other
  href: https://artifacts.apis.io/commentify-one/hosts/commentify-one-hosts.yml
  title: ''
  type: Hosts
  url: hosts/commentify-one-hosts.yml
- group: build
  href: https://artifacts.apis.io/commentify-one/integrations/commentify-one-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/commentify-one-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/commentify-one/vendors/commentify-one-vendors.yml
  title: ''
  type: Vendors
  url: vendors/commentify-one-vendors.yml
- group: build
  href: https://artifacts.apis.io/commentify-one/packages/commentify-one-packages.yml
  title: ''
  type: SDKs
  url: packages/commentify-one-packages.yml
- group: build
  href: https://artifacts.apis.io/commentify-one/packages/commentify-one-packages.yml
  title: ''
  type: Packages
  url: packages/commentify-one-packages.yml
- group: auth
  href: https://artifacts.apis.io/commentify-one/security/commentify-one-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commentify-one-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://commentify.one/
- group: docs
  title: ''
  type: Documentation
  url: https://app.commentify.one/docs/agents
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.commentify.one/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.commentify.one/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.commentify.one
- group: start
  title: ''
  type: Login
  url: https://app.commentify.one/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.commentify.one/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.commentify.one/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oneSlash-app
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/oneSlash-app/commentify-plugin
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/ZWscdv3p2V
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/90432894/
- group: commercial
  href: https://artifacts.apis.io/commentify-one/terms/commentify-one-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/commentify-one-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/commentify-one/privacy/commentify-one-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commentify-one-privacy-policy.yml
created: '2026-11-04'
description: Commentify, built by oneSlash, is an agent-ready feedback inbox that collects the comments people leave on design and product work in Figma, Jira and Notion into one list, so teams can see what is new, reply in place and mark threads done. Commentify is also a remote MCP server (https://app.commentify.one/api/mcp) that lets AI agents such as Claude, ChatGPT, Cursor and Gemini search, read and summarize that feedback, and on the Pro plan reply in a thread or set its status. A Free plan is offered, with Pro AI at $2.99 per month.
image: https://app.commentify.one/logo64Light.svg
layout: provider
mcp_servers:
- description: Remote MCP server at app.commentify.one over streamable HTTP requiring OAuth; 6 tools listed.
  name: Commentify MCP Server
  slug: commentify
modified: '2026-11-04'
name: Commentify
nav: Providers
network: true
overview: 'Commentify is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Feedback, Design Collaboration, Comments, and MCP.


  Commentify''s developer surface includes changelog, authentication, documentation, pricing, signup flow, support, and 23 more developer resources.'
plans:
- name: Commentify Plans Pricing
  plan_count: 2
  slug: commentify-one-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 8
  name: Commentify Rate Limits
  slug: commentify-one-rate-limits
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 34.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.29
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 68.3
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.3
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Commentify Authentication
  slug: commentify-one-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Commentify Domain Security
  slug: commentify-one-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: close-feedback-threads
  slug: commentify-one-close-feedback-threads
  url: https://artifacts.apis.io/commentify-one/skills/commentify-one-close-feedback-threads.md
- name: design-feedback-digest
  slug: commentify-one-design-feedback-digest
  url: https://artifacts.apis.io/commentify-one/skills/commentify-one-design-feedback-digest.md
- name: feedback-for-code
  slug: commentify-one-feedback-for-code
  url: https://artifacts.apis.io/commentify-one/skills/commentify-one-feedback-for-code.md
- name: reply-to-feedback
  slug: commentify-one-reply-to-feedback
  url: https://artifacts.apis.io/commentify-one/skills/commentify-one-reply-to-feedback.md
slug: commentify-one
tags:
- Company
- Feedback
- Design Collaboration
- Comments
- MCP
- AI Agents
- Figma
- Jira
- Notion
website: https://commentify.one/
---
