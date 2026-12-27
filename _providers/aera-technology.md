---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'An authenticated Model Context Protocol (MCP) endpoint served from Aera Technology''s own corporate WordPress host. Anonymous discovery works: the site publishes RFC 9728 protected-resource metadata an'
  name: Aera Technology MCP Server
  slug: aera-technology-mcp-server
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://www.aeratechnology.com/
- group: company
  title: ''
  type: Blog
  url: https://www.aeratechnology.com/resources/?category=blogs
- group: company
  title: ''
  type: BlogRSS
  url: https://www.aeratechnology.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://community.aeratechnology.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aeratechnology.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aeratechnology.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aeratechnology.com/aera-security-privacy-documentation/
- group: auth
  href: https://artifacts.apis.io/aera-technology/security/aera-technology-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aera-technology-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trustcenter.aeratechnology.com/
- group: auth
  title: ''
  type: Security
  url: https://app.sprinto.com/rdp/view/cc144494-8eb2-4c06-ad55-671eeba8881f
- group: company
  title: ''
  type: Partners
  url: https://www.aeratechnology.com/partners/
- group: agent
  href: https://artifacts.apis.io/aera-technology/well-known/aera-technology-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aera-technology-well-known.yml
- group: agent
  href: https://artifacts.apis.io/aera-technology/llms/aera-technology-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aera-technology-llms.txt
- group: design
  href: https://artifacts.apis.io/aera-technology/lifecycle/aera-technology-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aera-technology-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aera-technology/conformance/aera-technology-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aera-technology-conformance.yml
- group: auth
  href: https://artifacts.apis.io/aera-technology/security/aera-technology-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aera-technology-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aera-technology/security/aera-technology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aera-technology-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/aera-technology/mcp/aera-technology-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aera-technology-mcp.yml
- group: auth
  href: https://artifacts.apis.io/aera-technology/authentication/aera-technology-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aera-technology-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aera-technology/scopes/aera-technology-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aera-technology-scopes.yml
- group: design
  href: https://artifacts.apis.io/aera-technology/errors/aera-technology-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aera-technology-problem-types.yml
- group: other
  href: https://artifacts.apis.io/aera-technology/privacy/aera-technology-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aera-technology-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aera-technology/compliance/aera-technology-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aera-technology-compliance.yml
coverage:
  checked: '2026-08-06'
  detail: Aera Decision Cloud's Document360 documentation site at docs.aeratechnology.com 302-redirects to Aera's identity provider (idp-dev.aeratechnology.com), so the product API reference and any spec require an active customer tenant; the only publicly discoverable machine surface is an auth-gated MCP server on the corporate WordPress host.
  evidence:
  - status: 302
    url: https://docs.aeratechnology.com/
  - status: 401
    url: https://www.aeratechnology.com/wp-json/mcp/mcp-oauth-server
  - status: 200
    url: https://www.aeratechnology.com/.well-known/oauth-protected-resource
  - status: 404
    url: https://www.aeratechnology.com/openapi.json
  reason: customer-only-docs
  state: gated
created: '2026-08-06'
description: Aera Technology is the Decision Intelligence company behind Aera Decision Cloud, an enterprise platform that digitizes, augments and automates operational decision making across supply chain, procurement, finance and commercial functions. The platform combines the Aera Decision Data Model, the Cortex AI/ML engine, multi-engine orchestration and agentic ambient intelligence with packaged Aera Skills, and is built and extended by customers through Aera Developer using low-code builders plus SQL, Java, Python and R. Aera Decision Cloud runs as a multi-tenant SaaS across US and EU regions; its developer documentation and API reference sit behind a customer SSO login, so no public OpenAPI or developer portal is available. The corporate site does publish an authenticated Model Context Protocol server discoverable through RFC 8414 / RFC 9728 well-known metadata.
image: https://www.aeratechnology.com/wp-content/uploads/2025/11/aera-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.aeratechnology.com over HTTP.
  name: Aera Technology MCP Server
  slug: aera-technology
modified: '2026-08-06'
name: Aera Technology
nav: Providers
network: true
overview: 'Aera Technology is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Decision Intelligence, Artificial Intelligence, Enterprise Software, and Supply Chain.


  Aera Technology''s developer surface includes engineering blog, support, authentication, and 20 more developer resources.'
random_paper: 18
scopes:
- name: Aera Technology Scopes
  scope_count: 1
  slug: aera-technology-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.15
      facet: regulatory
      mean: 15.1
      score: 42.8
      weight: 0.15
    base: 24.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.31
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 28.3
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa-cpra
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aera-technology/aera-technology-2026-10-11T092922.png
security:
- kind: authentication
  name: Aera Technology Authentication
  slug: aera-technology-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Aera Technology Domain Security
  slug: aera-technology-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Aera Technology Vulnerability Disclosure
  slug: aera-technology-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Aera Technology Trust Center
  slug: aera-technology-trust-center
  summary_line: ISO 27001, SOC 2, ISO 42001, GDPR, CPRA (formerly CCPA)
slug: aera-technology
tags:
- Company
- Decision Intelligence
- Artificial Intelligence
- Enterprise Software
- Supply Chain
- Automation
- Analytics
- Agents
website: https://www.aeratechnology.com/
---
