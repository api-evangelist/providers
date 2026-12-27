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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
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
  score: 33.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Public remote Model Context Protocol server (Streamable HTTP, JSON-RPC 2.0) with read-only tools for the company profile, services, case studies, free tools, content search and page reading as Markdow
  name: Strataigize MCP Server
  slug: strataigize-mcp-server
- description: Agent-to-Agent Protocol 1.0 agent (JSON-RPC, synchronous replies, no auth header) whose skills mirror the MCP read tools and answer from published site content in the language of the message.
  name: Strataigize A2A Agent
  slug: strataigize-a2a-agent
- description: 'OAuth 2.0 protected HTTP endpoint (client_credentials, open dynamic client registration, scope audit:request) that lets an agent submit a request for the free growth consultation on behalf of a human '
  name: Strataigize Audit Request API
  slug: strataigize-audit-request-api
artifact_total: 16
common:
- group: other
  title: ''
  type: Leadership
  url: https://www.strataigize.com/about/team/ian/
- group: design
  href: https://artifacts.apis.io/strataigize-com/conformance/strataigize-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/strataigize-com-conformance.yml
- group: operate
  href: https://artifacts.apis.io/strataigize-com/rate-limits/strataigize-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/strataigize-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/strataigize-com/plans/strataigize-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/strataigize-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/strataigize-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/strataigize-com/conventions/strataigize-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/strataigize-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.strataigize.com/trust/
- group: auth
  title: ''
  type: Security
  url: https://www.strataigize.com/trust/#vulnerability-disclosure
- group: auth
  href: https://artifacts.apis.io/strataigize-com/authentication/strataigize-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/strataigize-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/strataigize-com/scopes/strataigize-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/strataigize-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/strataigize-com/lifecycle/strataigize-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/strataigize-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/strataigize-com/llms/strataigize-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/strataigize-com-llms.txt
- group: other
  href: https://artifacts.apis.io/strataigize-com/a2a/strataigize-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/strataigize-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/strataigize-com/mcp/strataigize-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/strataigize-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/strataigize-com/well-known/strataigize-com-strataigize-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/strataigize-com-strataigize-security.txt
- group: auth
  href: https://artifacts.apis.io/strataigize-com/well-known/strataigize-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/strataigize-com-security.txt
- group: agent
  href: https://artifacts.apis.io/strataigize-com/well-known/strataigize-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/strataigize-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/strataigize-com/hosts/strataigize-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/strataigize-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/strataigize-com/integrations/strataigize-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/strataigize-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/strataigize-com/vendors/strataigize-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/strataigize-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.strataigize.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.strataigize.com/auth.md
- group: commercial
  title: ''
  type: Pricing
  url: https://www.strataigize.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.strataigize.com/policies/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.strataigize.com/policies/terms-conditions/
- group: company
  title: ''
  type: Blog
  url: https://www.strataigize.com/insights/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/strataigize/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/strataigize
- group: auth
  href: https://artifacts.apis.io/strataigize-com/security/strataigize-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/strataigize-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/strataigize-com/security/strataigize-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/strataigize-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/strataigize-com/security/strataigize-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strataigize-com-domain-security.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://www.strataigize.com/trust/
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://www.strataigize.com/trust/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.strataigize.com/policies/privacy-policy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.strataigize.com/trust/
created: '2026-12-23'
description: Strataigize (Strat-Ai-Gize Marketing & Automation Ltd.) is a Vancouver-based performance marketing, development and AI automation agency founded in 2023, with deep expertise in mobile app marketing (user acquisition and ASO), paid media, SEO and generative-engine optimization, conversion-rate optimization, creative, attribution and custom software. For agents it runs a public remote MCP server and an A2A agent that answer read-only questions about its services, case studies, free tools and published content, plus one OAuth-protected write path for requesting a growth consultation on behalf of a human.
image: https://www.strataigize.com/logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.strataigize.com over streamable HTTP; 8 tools listed.
  name: Strataigize MCP Server
  slug: strataigize
modified: '2026-12-23'
name: Strataigize
nav: Providers
network: true
overview: 'Strataigize is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Performance Marketing, Mobile App Marketing, and AI Automation.


  Strataigize''s developer surface includes authentication, documentation, pricing, engineering blog, and 31 more developer resources.'
plans:
- name: Strataigize Plans Pricing
  plan_count: 12
  slug: strataigize-com-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 6
  name: Strataigize Rate Limits
  slug: strataigize-com-rate-limits
scopes:
- name: Strataigize Scopes
  scope_count: 1
  slug: strataigize-com-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 7.19
      facet: regulatory
      mean: 15.1
      score: 63.0
      weight: 0.15
    base: 35.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.92
  coverage:
    artifact_dirs: 18
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 91.7
    operational_transparency: 42.9
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 63.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Strataigize Authentication
  slug: strataigize-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Strataigize Domain Security
  slug: strataigize-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Strataigize Vulnerability Disclosure
  slug: strataigize-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Strataigize Trust Center
  slug: strataigize-com-trust-center
  summary_line: PIPEDA (self-declaration), GDPR processor obligations (self-declaration)
skill_count: 5
skills:
- name: ad-spend-waste-audit
  slug: strataigize-com-ad-spend-waste-audit
  url: https://artifacts.apis.io/strataigize-com/skills/strataigize-com-ad-spend-waste-audit.md
- name: aso-listing-audit
  slug: strataigize-com-aso-listing-audit
  url: https://artifacts.apis.io/strataigize-com/skills/strataigize-com-aso-listing-audit.md
- name: geo-visibility-audit
  slug: strataigize-com-geo-visibility-audit
  url: https://artifacts.apis.io/strataigize-com/skills/strataigize-com-geo-visibility-audit.md
- name: growth-bottleneck-diagnostic
  slug: strataigize-com-growth-bottleneck-diagnostic
  url: https://artifacts.apis.io/strataigize-com/skills/strataigize-com-growth-bottleneck-diagnostic.md
- name: strataigize-agent-auth
  slug: strataigize-com-strataigize-agent-auth
  url: https://artifacts.apis.io/strataigize-com/skills/strataigize-com-strataigize-agent-auth.md
slug: strataigize-com
tags:
- Company
- Marketing
- Performance Marketing
- Mobile App Marketing
- AI Automation
- Generative Engine Optimization
- MCP
- A2A
- Agency
website: https://www.strataigize.com/
---
