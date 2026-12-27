---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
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
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server that gives AI assistants natural-language access to a customer''s Clutch tenant: querying non-human identity inventory and Identity Lineage across environments, ass'
  name: Clutch Security MCP Server
  slug: clutch-security-mcp-server
artifact_total: 8
common:
- group: company
  title: ''
  type: Newsroom
  url: https://www.clutch.security/press
- group: agent
  href: https://artifacts.apis.io/clutch-security/mcp/clutch-security-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clutch-security-mcp.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.clutch.security/trust-center
- group: auth
  href: https://artifacts.apis.io/clutch-security/security/clutch-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clutch-security-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/clutch-security/authentication/clutch-security-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clutch-security-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clutch-security/scopes/clutch-security-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clutch-security-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clutch.security/
- group: design
  href: https://artifacts.apis.io/clutch-security/lifecycle/clutch-security-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clutch-security-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/clutch-security/llms/clutch-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clutch-security-llms.txt
- group: agent
  href: https://artifacts.apis.io/clutch-security/well-known/clutch-security-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clutch-security-well-known.yml
- group: other
  href: https://artifacts.apis.io/clutch-security/hosts/clutch-security-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/clutch-security-hosts.yml
- group: build
  href: https://artifacts.apis.io/clutch-security/integrations/clutch-security-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/clutch-security-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clutch-security/vendors/clutch-security-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/clutch-security-vendors.yml
- group: build
  href: https://artifacts.apis.io/clutch-security/packages/clutch-security-packages.yml
  title: ''
  type: SDKs
  url: packages/clutch-security-packages.yml
- group: build
  href: https://artifacts.apis.io/clutch-security/packages/clutch-security-packages.yml
  title: ''
  type: Packages
  url: packages/clutch-security-packages.yml
- group: auth
  href: https://artifacts.apis.io/clutch-security/security/clutch-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clutch-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clutch.security/
- group: company
  title: ''
  type: Blog
  url: https://www.clutch.security/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clutchsecurity
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clutch.security/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clutch.security/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.clutch.security/contact-us
- group: start
  title: ''
  type: Login
  url: https://app.clutch.security/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clutch-security/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@clutchsecurity
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.clutch.security/privacy-policy
coverage:
  checked: '2026-12-22'
  detail: OpenAPI endpoint https://api.clutch.security/openapi.json did not return a spec (timeout), and no docs host provides a machine-readable contract.
  evidence:
  - status: timeout
    url: https://api.clutch.security/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: 'Clutch Security (Clutch Security Inc.) builds a security platform for non-human identities, AI agents and secrets: it discovers service accounts, API keys, tokens and AI agents across cloud, SaaS and on-premises environments, maps each one to the people and systems behind it (Identity Lineage), and supports lifecycle management, posture and risk management, threat detection and response, and secret governance. It ships a remote, OAuth-protected Clutch Security MCP Server for customers on app.clutch.security; product documentation sits behind the console login. Its site announces a definitive agreement to be acquired by Palo Alto Networks.'
image: https://cdn.sanity.io/images/9digumky/production/1c37eb86603999dc518dd0b8d129772a57d2fc10-1208x635.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.clutch.security requiring OAuth.
  name: Clutch Security MCP Server
  slug: clutch-security-mcp-server
modified: '2026-12-21'
name: Clutch Security
nav: Providers
network: true
overview: 'Clutch Security is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Identity, Non-Human Identity, and AI Agents.


  Clutch Security''s developer surface includes authentication, engineering blog, support, YouTube channel, and 22 more developer resources.'
plans:
- name: Clutch Security Plans Pricing
  plan_count: 0
  slug: clutch-security-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Clutch Security Rate Limits
  slug: clutch-security-rate-limits
scopes:
- name: Clutch Security Scopes
  scope_count: 3
  slug: clutch-security-scopes
  summary_line: 3 scopes
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    base: 23.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.16
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 76.7
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Clutch Security Authentication
  slug: clutch-security-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Clutch Security Domain Security
  slug: clutch-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Clutch Security Trust Center
  slug: clutch-security-trust-center
  summary_line: SOC 2 Type II, ISO 27001
slug: clutch-security
tags:
- Company
- Security
- Identity
- Non-Human Identity
- AI Agents
- Secrets Management
- MCP
website: https://www.clutch.security/
---
