---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) that connects Simplify to AI assistants such as Claude, ChatGPT, Codex, Grok and Gemini so a user can search jobs, read matches, profile, resumes, Job Tracker and A
  name: Simplify MCP Server
  slug: simplify-mcp-server
artifact_total: 7
common:
- group: build
  href: https://artifacts.apis.io/simplify/integrations/simplify-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/simplify-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/simplify/rate-limits/simplify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/simplify-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/simplify/plans/simplify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simplify-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/simplify/conventions/simplify-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simplify-conventions.yml
- group: auth
  href: https://artifacts.apis.io/simplify/authentication/simplify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simplify-authentication.yml
- group: auth
  href: https://artifacts.apis.io/simplify/scopes/simplify-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/simplify-scopes.yml
- group: design
  href: https://artifacts.apis.io/simplify/lifecycle/simplify-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/simplify-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/simplify/conformance/simplify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simplify-conformance.yml
- group: agent
  href: https://artifacts.apis.io/simplify/llms/simplify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simplify-llms.txt
- group: agent
  href: https://artifacts.apis.io/simplify/llms/simplify-help-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simplify-help-llms.txt
- group: agent
  href: https://artifacts.apis.io/simplify/mcp/simplify-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/simplify-mcp.yml
- group: agent
  href: https://artifacts.apis.io/simplify/well-known/simplify-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simplify-well-known.yml
- group: other
  href: https://artifacts.apis.io/simplify/hosts/simplify-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/simplify-hosts.yml
- group: other
  href: https://artifacts.apis.io/simplify/vendors/simplify-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/simplify-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.simplify.jobs/articles/8396475-edit-your-profile-after-onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://help.simplify.jobs/
- group: auth
  href: https://artifacts.apis.io/simplify/security/simplify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplify-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simplify.jobs
- group: company
  title: ''
  type: Blog
  url: https://simplify.jobs/blog
- group: operate
  title: ''
  type: Support
  url: https://help.simplify.jobs
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.simplify.jobs/roadmap
- group: operate
  title: ''
  type: StatusPage
  url: https://status.simplify.jobs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SimplifyJobs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/simplifyjobs/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/joinsimplify
- group: start
  title: ''
  type: SignUp
  url: https://simplify.jobs/auth/register
- group: start
  title: ''
  type: Login
  url: https://simplify.jobs/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simplify.jobs/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simplify.jobs/privacy
created: '2026-12-21'
description: Simplify (Simplify Jobs, Inc.) builds an AI-powered job search platform for job seekers. Its tools help users find roles that fit, tailor resumes, and connect with people at target companies, with Copilot, a browser extension that autofills job applications, and Autopilot, which applies to jobs the user chooses. Simplify also publishes open job and internship listings through its SimplifyJobs GitHub organization.
image: https://assets.simplify.jobs/og/default.png
layout: provider
mcp_servers:
- description: Simplify's official remote MCP server (Streamable HTTP, OAuth). It connects a Simplify candidate account to AI assistants (Claude, Claude Code, ChatGPT, Codex, Grok, Gemini and other remote-MCP client
  name: Simplify MCP Server
  slug: simplify-mcp-server
modified: '2026-12-24'
name: Simplify
nav: Providers
network: true
overview: 'Simplify is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job Search, Careers, Recruiting, and Artificial Intelligence.


  Simplify''s developer surface includes authentication, getting-started guide, documentation, engineering blog, support, signup flow, and 23 more developer resources.'
plans:
- name: Simplify Plans Pricing
  plan_count: 3
  slug: simplify-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 7
  name: Simplify Rate Limits
  slug: simplify-rate-limits
scopes:
- name: Simplify Scopes
  scope_count: 2
  slug: simplify-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.4
      facet: regulatory
      mean: 18.8
      score: 28.1
      weight: 0.15
    base: 35.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.43
  coverage:
    artifact_dirs: 16
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Simplify Authentication
  slug: simplify-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Simplify Domain Security
  slug: simplify-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: simplify
tags:
- Company
- Job Search
- Careers
- Recruiting
- Artificial Intelligence
- Resume
- Browser Extension
- Human Resources
website: https://simplify.jobs
---
