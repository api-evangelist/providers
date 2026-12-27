---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
    mcp_server: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/linx-security
- group: company
  title: ''
  type: Website
  url: https://www.linx.security
- group: company
  title: ''
  type: Blog
  url: https://www.linx.security/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.linx.security/docs/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.linx.security/docs/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.linxsecurity.io
- group: start
  title: ''
  type: SignUp
  url: https://www.linx.security/demo
- group: operate
  title: ''
  type: Support
  url: https://www.linx.security/resource-center
- group: operate
  title: ''
  type: StatusPage
  url: https://status.linxsecurity.io
- group: auth
  title: ''
  type: Compliance
  url: https://trust.linx.security
- group: auth
  href: https://artifacts.apis.io/linx-security/security/linx-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/linx-security-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/linx-security/mcp/linx-security-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/linx-security-mcp.yml
- group: agent
  href: https://artifacts.apis.io/linx-security/llms/linx-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linx-security-llms.txt
- group: design
  href: https://artifacts.apis.io/linx-security/lifecycle/linx-security-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/linx-security-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/linx-security/conformance/linx-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linx-security-conformance.yml
- group: auth
  href: https://artifacts.apis.io/linx-security/security/linx-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linx-security-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/linx-security/terms/linx-security-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/linx-security-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/linx-security/privacy/linx-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/linx-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/linx-security/compliance/linx-security-compliance.yml
  title: ''
  type: Attestations
  url: compliance/linx-security-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/linx-security/data-license/linx-security-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/linx-security-data-license.yml
created: '2026-07-17'
description: Linx Security is an AI-native identity security and governance platform that unifies identity visibility, governance, and enforcement across human, non-human, and AI agent identities. The platform spans modern Identity Governance and Administration (IGA), Identity Security Posture Management (ISPM), just-in-time access, identity lifecycle management, and agentic identity governance, built on a graph-based identity fabric with AI-driven analytics, automation, and remediation. Linx also ships an MCP Gateway and an MCP Server that give AI agents governed, audited access to identity data and actions. The company was founded by Israel Duanis and Niv Goldenberg, emerged from stealth with $33M in funding, and has since raised a $50M Series B. The product is delivered as gated enterprise SaaS at app.linxsecurity.io; no public API documentation or developer portal is published at this time.
image: https://cdn.prod.website-files.com/69529b4327b8e0f645d9edff/6994d775451e099494971ae4_OG.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.linx.security.
  name: Linx Security MCP Server
  slug: linx
modified: '2026-07-19'
name: Linx Security
nav: Providers
network: true
overview: 'Linx Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Identity, Identity Governance, and Identity and Access Management.


  Linx Security''s developer surface includes engineering blog, signup flow, support, and 17 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 21.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.12
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 16.7
  previous_composite: 21.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linx-security/linx-security-2026-07-25T225305.png
security:
- kind: domain-security
  name: Linx Security Domain Security
  slug: linx-security-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Linx Security Trust Center
  slug: linx-security-trust-center
  summary_line: trust center published
slug: linx-security
tags:
- Company
- Security
- Identity
- Identity Governance
- Identity and Access Management
- Identity Security
- Non-Human Identity
- AI Agents
- MCP
website: https://www.linx.security
---
