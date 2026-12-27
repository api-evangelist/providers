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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (Streamable HTTP) that connects AI assistants and company agents to Peoplebox data: 1:1 meetings, people and reporting lines, goals and check-ins, performance revi'
  name: Peoplebox MCP Server
  slug: peoplebox-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/peopleboxai/plans/peopleboxai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/peopleboxai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/peopleboxai/conventions/peopleboxai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/peopleboxai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/peopleboxai/security/peopleboxai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/peopleboxai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/peopleboxai/authentication/peopleboxai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/peopleboxai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/peopleboxai/scopes/peopleboxai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/peopleboxai-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.peoplebox.ai/
- group: design
  href: https://artifacts.apis.io/peopleboxai/lifecycle/peopleboxai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/peopleboxai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/peopleboxai/llms/peopleboxai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peopleboxai-llms.txt
- group: agent
  href: https://artifacts.apis.io/peopleboxai/mcp/peopleboxai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/peopleboxai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/peopleboxai/well-known/peopleboxai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peopleboxai-well-known.yml
- group: other
  href: https://artifacts.apis.io/peopleboxai/hosts/peopleboxai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/peopleboxai-hosts.yml
- group: build
  href: https://artifacts.apis.io/peopleboxai/integrations/peopleboxai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/peopleboxai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/peopleboxai/vendors/peopleboxai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/peopleboxai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/peopleboxai/security/peopleboxai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/peopleboxai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/peopleboxai/security/peopleboxai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peopleboxai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.peoplebox.ai
- group: operate
  title: ''
  type: Support
  url: https://help.peoplebox.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.peoplebox.ai/hc/peoplebox-help-center/en/categories/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.peoplebox.ai/pricing/
- group: start
  title: ''
  type: Login
  url: https://dashboard.peoplebox.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.peoplebox.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.peoplebox.ai/terms-and-conditions/
- group: company
  title: ''
  type: Blog
  url: https://www.peoplebox.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/peoplebox
- group: build
  title: ''
  type: Integrations
  url: https://www.peoplebox.ai/integrations/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.peoplebox.ai/privacy-policy/
- group: other
  title: ''
  type: Subprocessors
  url: https://www.peoplebox.ai/data-processing-addendum/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.peoplebox.ai/data-processing-addendum/
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.peoplebox.ai/
- group: other
  title: ''
  type: DataResidency
  url: https://help.peoplebox.ai/hc/peoplebox-help-center/articles/1792464447-connect-ai-assistants-to-peoplebox-mcp
created: '2026-12-23'
description: Peoplebox.ai is an AI-powered talent platform for HR and talent acquisition teams, combining performance management (OKRs and goals, performance reviews, 360 feedback, 1:1s, engagement surveys, compensation) with Nova, an AI interviewer for resume screening, sourcing and interviews. Its developer surface is a remote MCP server at ai.peoplebox.ai that lets Claude, ChatGPT, Copilot and custom agents read and update a user's goals, reviews, 1:1s and development plans under per-user OAuth.
image: https://www.peoplebox.ai/wp-content/uploads/2026/02/Peoplebox.ai-Logo-OG-Img.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at ai.peoplebox.ai over streamable HTTP requiring OAuth; 6 tools listed.
  name: Peoplebox MCP Server
  slug: peoplebox-mcp-server
modified: '2026-12-23'
name: Peoplebox.ai
nav: Providers
network: true
overview: 'Peoplebox.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Talent Management, Performance Management, AI Hiring, Employee Engagement, and OKRs.


  Peoplebox.ai''s developer surface includes authentication, support, getting-started guide, pricing, engineering blog, and 25 more developer resources.'
plans:
- name: Peoplebox.ai Plans Pricing
  plan_count: 6
  slug: peopleboxai-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Peoplebox.ai Rate Limits
  slug: peopleboxai-rate-limits
scopes:
- name: Peoplebox.ai Scopes
  scope_count: 4
  slug: peopleboxai-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.29
      facet: regulatory
      mean: 18.8
      score: 54.1
      weight: 0.15
    base: 31.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.75
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 54.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Peoplebox.ai Authentication
  slug: peopleboxai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Peoplebox.ai Domain Security
  slug: peopleboxai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Peoplebox.ai Vulnerability Disclosure
  slug: peopleboxai-vulnerability-disclosure
  summary_line: no policy recorded
slug: peopleboxai
tags:
- Talent Management
- Performance Management
- AI Hiring
- Employee Engagement
- OKRs
- Compensation Planning
- Applicant Tracking
- Resume Screening
- MCP
- Human Resources
website: https://www.peoplebox.ai
---
