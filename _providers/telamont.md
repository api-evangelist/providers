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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server that connects a Telamont account to AI assistants (Claude, ChatGPT). Signed-in users can list projects, documents and project members, read risks with the excerpts
  name: Telamont MCP Server
  slug: telamont-mcp-server
artifact_total: 8
common:
- group: docs
  title: ''
  type: Documentation
  url: https://dev.telamont.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.telamont.com/
- group: auth
  href: https://artifacts.apis.io/telamont/security/telamont-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/telamont-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/telamont/authentication/telamont-authentication.yml
  title: ''
  type: Authentication
  url: authentication/telamont-authentication.yml
- group: auth
  href: https://artifacts.apis.io/telamont/scopes/telamont-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/telamont-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://telamont.statuspage.datadoghq.com/
- group: design
  href: https://artifacts.apis.io/telamont/lifecycle/telamont-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/telamont-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/telamont/conformance/telamont-conformance.yml
  title: ''
  type: Conformance
  url: conformance/telamont-conformance.yml
- group: agent
  href: https://artifacts.apis.io/telamont/llms/telamont-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/telamont-llms.txt
- group: agent
  href: https://artifacts.apis.io/telamont/mcp/telamont-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/telamont-mcp.yml
- group: agent
  href: https://artifacts.apis.io/telamont/well-known/telamont-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/telamont-well-known.yml
- group: other
  href: https://artifacts.apis.io/telamont/hosts/telamont-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/telamont-hosts.yml
- group: build
  href: https://artifacts.apis.io/telamont/integrations/telamont-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/telamont-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/telamont/vendors/telamont-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/telamont-vendors.yml
- group: auth
  href: https://artifacts.apis.io/telamont/security/telamont-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telamont-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.telamont.com/
- group: start
  title: ''
  type: Login
  url: https://app.telamont.com
- group: company
  title: ''
  type: Blog
  url: https://www.telamont.com/resources
- group: company
  title: ''
  type: Newsroom
  url: https://www.telamont.com/press
- group: company
  title: ''
  type: About
  url: https://www.telamont.com/about
- group: operate
  title: ''
  type: Contact
  url: https://www.telamont.com/contact
- group: learn
  title: ''
  type: Training
  url: https://learn.telamont.com/accueil
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.telamont.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.telamont.com/terms-of-service
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/telamont/
- group: other
  title: ''
  type: X
  url: https://x.com/Telamontai
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.telamont.com/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.telamont.com/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.telamont.com/privacy-policy
created: '2026-12-24'
description: Telamont (Telamont Technologies inc., Quebec City, Y Combinator-backed) is construction risk software that reads a project's contracts, specifications, drawings and codes to find errors, omissions, contradictions, code-compliance gaps and contractual risks, tracks each risk to an owner and a decision, and drafts the notices and RFIs that follow. It has no public REST API or developer program; its agent surface is a remote, OAuth-protected MCP server (https://mcp.telamont.com/mcp) published as a connector in the Claude directory and as a ChatGPT plugin, letting a signed-in customer read and update project risks, notices and RFIs and ask questions about project documents.
image: https://cdn.prod.website-files.com/69a9f731b9e571eada527dff/6aa8c9ae010553fd25e584ae_telamont-icon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.telamont.com over streamable HTTP requiring OAuth; 20 tools listed.
  name: Telamont
  slug: telamont
modified: '2026-12-24'
name: Telamont
nav: Providers
network: true
overview: 'Telamont is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Construction Technology, Contract Management, and Risk Management.


  Telamont''s developer surface includes documentation, authentication, engineering blog, training material, and 25 more developer resources.'
plans:
- name: Telamont Plans Pricing
  plan_count: 0
  slug: telamont-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Telamont Rate Limits
  slug: telamont-rate-limits
scopes:
- name: Telamont Scopes
  scope_count: 1
  slug: telamont-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.99
      facet: regulatory
      mean: 15.1
      score: 41.7
      weight: 0.15
    base: 24.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.44
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 76.7
    operational_transparency: 14.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Telamont Authentication
  slug: telamont-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Telamont Domain Security
  slug: telamont-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Telamont Trust Center
  slug: telamont-trust-center
  summary_line: SOC 2 Type II
slug: telamont
tags:
- Company
- Construction
- Construction Technology
- Contract Management
- Risk Management
- Artificial Intelligence
- MCP
- Document Analysis
website: https://www.telamont.com/
---
