---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 26.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (streamable HTTP) exposing Clarid compliance tools: HMDA LAR validation and edit results, marketing and social media compliance checks, compliance reports, regulat'
  name: Clarid MCP Server
  slug: clarid-mcp-server
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/clarid-ai/plans/clarid-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clarid-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/clarid-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/clarid-ai/security/clarid-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clarid-ai-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.clarid.ai/security
- group: auth
  href: https://artifacts.apis.io/clarid-ai/authentication/clarid-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clarid-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clarid-ai/scopes/clarid-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clarid-ai-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clarid.ai/
- group: design
  href: https://artifacts.apis.io/clarid-ai/lifecycle/clarid-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clarid-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clarid-ai/conformance/clarid-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clarid-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clarid-ai/mcp/clarid-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clarid-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/clarid-ai/well-known/clarid-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clarid-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/clarid-ai/well-known/clarid-ai-clarid-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clarid-ai-clarid-security.txt
- group: agent
  href: https://artifacts.apis.io/clarid-ai/well-known/clarid-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clarid-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/clarid-ai/hosts/clarid-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/clarid-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/clarid-ai/integrations/clarid-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/clarid-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clarid-ai/vendors/clarid-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/clarid-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/clarid-ai/packages/clarid-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/clarid-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/clarid-ai/packages/clarid-ai-packages.yml
  title: ''
  type: Packages
  url: packages/clarid-ai-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.clarid.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.clarid.ai/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clarid.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.clarid.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clarid.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://www.clarid.ai/login
- group: company
  title: ''
  type: Blog
  url: https://www.clarid.ai/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clarid-ai
- group: auth
  href: https://artifacts.apis.io/clarid-ai/security/clarid-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clarid-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clarid-ai/security/clarid-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clarid-ai-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.clarid.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://www.clarid.ai/security
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.clarid.ai/mcp
  - status: 200
    url: https://clarid.ai/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Clarid, Inc. (listed in the MCP Registry as Clarid Compliance) builds a compliance operating system for community banks and credit unions, covering marketing compliance review against FDIC, NCUA, Reg Z, Reg DD, UDAAP and fair housing rules, HMDA LAR validation against CFPB edit checks, fair lending and CRA analysis, regression analysis and examiner-ready exam packages. Its compliance tools are exposed to AI assistants such as Claude, ChatGPT and Microsoft Copilot through a remote MCP server secured with OAuth 2.0 (PKCE, dynamic client registration) or a Bearer API key, included with the Enterprise plan.
image: https://clarid.ai/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.clarid.ai over streamable HTTP requiring OAuth; 32 tools listed.
  name: Clarid MCP Server
  slug: clarid-mcp-server
modified: '2026-12-24'
name: Clarid
nav: Providers
network: true
overview: 'Clarid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, Banking, RegTech, and HMDA.


  Clarid''s developer surface includes authentication, documentation, pricing, support, engineering blog, and 25 more developer resources.'
plans:
- name: Clarid Plans Pricing
  plan_count: 2
  slug: clarid-ai-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Clarid Rate Limits
  slug: clarid-ai-rate-limits
scopes:
- name: Clarid Scopes
  scope_count: 2
  slug: clarid-ai-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 20.4
      score: 39.4
      weight: 0.15
    base: 31.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.18
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 68.3
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 39.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Clarid Authentication
  slug: clarid-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Clarid Domain Security
  slug: clarid-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Clarid Vulnerability Disclosure
  slug: clarid-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Clarid Trust Center
  slug: clarid-ai-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: fair-lending
  slug: clarid-ai-fair-lending
  url: https://artifacts.apis.io/clarid-ai/skills/clarid-ai-fair-lending.md
- name: hmda-validation
  slug: clarid-ai-hmda-validation
  url: https://artifacts.apis.io/clarid-ai/skills/clarid-ai-hmda-validation.md
- name: marketing-compliance
  slug: clarid-ai-marketing-compliance
  url: https://artifacts.apis.io/clarid-ai/skills/clarid-ai-marketing-compliance.md
slug: clarid-ai
tags:
- Company
- Compliance
- Banking
- RegTech
- HMDA
- Fair Lending
- MCP
- Credit Union
website: https://www.clarid.ai/
---
