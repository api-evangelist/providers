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
- description: Remote Model Context Protocol server for the Parameter security platform. It is an OAuth 2.0 protected resource (RFC 9728 metadata, dynamic client registration, authorization code with PKCE) whose adv
  name: Parameter MCP Server
  slug: parameter-mcp-server
artifact_total: 9
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.parameter.ai/
- group: auth
  href: https://artifacts.apis.io/parameter/authentication/parameter-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parameter-authentication.yml
- group: auth
  href: https://artifacts.apis.io/parameter/scopes/parameter-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/parameter-scopes.yml
- group: design
  href: https://artifacts.apis.io/parameter/conformance/parameter-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parameter-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parameter/llms/parameter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parameter-llms.txt
- group: auth
  href: https://artifacts.apis.io/parameter/well-known/parameter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/parameter-security.txt
- group: auth
  href: https://artifacts.apis.io/parameter/well-known/parameter-parameter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/parameter-parameter-security.txt
- group: agent
  href: https://artifacts.apis.io/parameter/well-known/parameter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parameter-well-known.yml
- group: other
  href: https://artifacts.apis.io/parameter/hosts/parameter-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/parameter-hosts.yml
- group: build
  href: https://artifacts.apis.io/parameter/integrations/parameter-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/parameter-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/parameter/vendors/parameter-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/parameter-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.parameter.ai/security
- group: company
  title: ''
  type: Website
  url: https://www.parameter.ai/
- group: auth
  href: https://artifacts.apis.io/parameter/security/parameter-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/parameter-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/parameter/security/parameter-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/parameter-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/parameter/security/parameter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parameter-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.parameter.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.parameter.ai/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.parameter.ai/legal/terms
- group: start
  title: ''
  type: Login
  url: https://app.parameter.ai/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/param-ai
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.parameter.ai/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.parameter.ai/legal/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.parameter.ai/legal/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.parameter.ai/api/mcp
  - status: 200
    url: https://parameter.ai?utm_source=ycombinator&utm_medium=referral&utm_campaign=parameter-profile
  reason: partner-login
  state: gated
created: '2026-12-23'
description: Parameter (formerly Hex Security) gives engineering and security teams AI agents that pentest every release, prove each finding with a working exploit, and hand over the fix. Its products cover automated penetration testing of web applications, APIs and Android backends, Sentinel pull-request security review, Watchtower external attack-surface monitoring, cloud security and software supply-chain checks, with compliance evidence for SOC 2, ISO 27001, PCI DSS and FedRAMP audits. Customers reach the platform programmatically through a remote, OAuth-protected MCP server at app.parameter.ai.
image: https://www.parameter.ai/og/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.parameter.ai over HTTP requiring OAuth.
  name: Parameter MCP Server
  slug: parameter
modified: '2026-12-23'
name: Parameter
nav: Providers
network: true
overview: 'Parameter is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Pentesting, Cloud Security, Attack Surface Management, Vulnerability Scanning, and API Security.


  Parameter''s developer surface includes authentication, engineering blog, and 22 more developer resources.'
plans:
- name: Parameter Plans Pricing
  plan_count: 0
  slug: parameter-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Parameter Rate Limits
  slug: parameter-rate-limits
scopes:
- name: Parameter Scopes
  scope_count: 5
  slug: parameter-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.28
      facet: regulatory
      mean: 15.1
      score: 57.0
      weight: 0.15
    base: 22.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.08
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 85.0
    operational_transparency: 9.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 57.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Parameter Authentication
  slug: parameter-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Parameter Domain Security
  slug: parameter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Parameter Vulnerability Disclosure
  slug: parameter-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Parameter Trust Center
  slug: parameter-trust-center
  summary_line: HIPAA, SOC 2 Type I, SOC 2 Type II, GDPR
slug: parameter
tags:
- Pentesting
- Cloud Security
- Attack Surface Management
- Vulnerability Scanning
- API Security
- Web Application Security
- Red team as a service
- Supply Chain Security
- MCP
- Security
website: https://www.parameter.ai/
---
