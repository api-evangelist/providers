---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.token.security/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/token/security/token-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/token-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.token.security/
- group: company
  title: ''
  type: Blog
  url: https://www.token.security/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tokensec
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.token.security/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.token.security/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/token/security/token-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/token-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.token.security/
- group: auth
  title: ''
  type: Security
  url: https://trust.token.security/
- group: auth
  href: https://artifacts.apis.io/token/security/token-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/token-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/token/conformance/token-conformance.yml
  title: ''
  type: Conformance
  url: conformance/token-conformance.yml
- group: agent
  href: https://artifacts.apis.io/token/mcp/token-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/token-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/token/terms/token-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/token-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/token/privacy/token-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/token-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/token/eligibility/token-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/token-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/token/ai-preferences/token-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/token-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/token/data-license/token-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/token-data-license.yml
created: '2026-07-17'
description: Token Security is a cybersecurity company that secures non-human identities (NHIs) and AI agents across on-premises, hybrid, and cloud environments. Its platform continuously discovers every AI agent, service account, and machine identity, maps ownership and security posture, detects identity threats, and automates remediation. Capabilities span NHI inventory, security posture management, lifecycle management, secrets, and identity threat detection and response. The company also ships the Token MCP Server and a native Token AI Agent so security teams can query and act on NHI data conversationally from Claude, ChatGPT, Gemini, or Cursor. Backed by Bloomberg Beta, GGV Capital, and Qiming, Token Security serves enterprise security teams, CISOs, and IAM professionals governing machine and agent identity at scale.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/token.png
layout: provider
mcp_servers:
- description: The Token MCP Server exposes the Token Security non-human identity (NHI) platform to AI assistants and agents over the Model Context Protocol. It lets an operator query and act on NHI data conversatio
  name: Token MCP Server
  slug: token-mcp-server
modified: '2026-10-06'
name: Token
nav: Providers
network: true
overview: 'Token is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Non-Human Identity, and Identity and Access Management.


  Token''s developer surface includes engineering blog and 17 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 18.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.18
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.0
    operational_transparency: 14.3
  previous_composite: 21.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/token/token-2026-09-02T163846.png
security:
- kind: domain-security
  name: Token Domain Security
  slug: token-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Token Vulnerability Disclosure
  slug: token-vulnerability-disclosure
  summary_line: disclosure policy published
- kind: trust-center
  name: Token Trust Center
  slug: token-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022
slug: token
tags:
- Company
- Security
- Cybersecurity
- Non-Human Identity
- Identity and Access Management
- AI Agents
- MCP
website: https://www.token.security/
---
