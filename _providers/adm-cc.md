---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server from ADM (Lisp Limited) that lets AI coding tools such as Claude Code, Codex, Cursor and Windsurf pull Google Ads reports, analyze search terms and draft AI Search ca
  name: ADM Google Ads MCP Server
  slug: adm-google-ads-mcp
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/adm-cc/llms/adm-cc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adm-cc-llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://adm.cc/blog/google-ads-campaign-setup
- group: agent
  href: https://artifacts.apis.io/adm-cc/mcp/adm-cc-hosted-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adm-cc-hosted-mcp.yml
- group: build
  href: https://artifacts.apis.io/adm-cc/integrations/adm-cc-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/adm-cc-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/adm-cc/mcp/adm-cc-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/adm-cc-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/adm-cc/hosts/adm-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adm-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/adm-cc/vendors/adm-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adm-cc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adm.cc/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adm.cc/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://adm.cc/pricing
- group: start
  title: ''
  type: Login
  url: https://adm.cc/identity/account/login
- group: start
  title: ''
  type: SignUp
  url: https://adm.cc/identity/account/register
- group: company
  title: ''
  type: Blog
  url: https://adm.cc/blog
- group: auth
  href: https://artifacts.apis.io/adm-cc/security/adm-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adm-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adm.cc
- group: docs
  title: ''
  type: Documentation
  url: https://adm.cc/docs/google-ads-skill
- group: commercial
  href: https://artifacts.apis.io/adm-cc/terms/adm-cc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adm-cc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adm-cc/privacy/adm-cc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adm-cc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adm-cc/eligibility/adm-cc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adm-cc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/adm-cc/ai-preferences/adm-cc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/adm-cc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/adm-cc/data-license/adm-cc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adm-cc-data-license.yml
coverage:
  checked: '2026-12-06'
  detail: ADM's only API is the remote MCP server at app.adm.cc/mcp (MCP Registry cc.adm/google-ads), which needs an adm_ Bearer API key from a signed-in account; no OpenAPI or REST reference was found on adm.cc or app.adm.cc, and adm.cc's edge returned 403 to every request from this run on 2026-12-06.
  evidence:
  - status: 200
    url: https://registry.modelcontextprotocol.io/v0/servers?search=cc.adm
  - status: 403
    url: https://app.adm.cc/mcp
  - status: 403
    url: https://adm.cc/openapi.json
  - status: 403
    url: https://app.adm.cc/openapi.json
  reason: auth-required
  state: gated
created: '2026-10-11'
description: ADM, developed by Lisp Limited of Hong Kong, is an AI Google Ads optimizer that finds wasted spend in keywords, search terms, ad copy and bids and applies fixes the advertiser approves. For developers it publishes a remote MCP server (registered in the official MCP Registry as cc.adm/google-ads) that gives Claude Code, Codex, Cursor and Windsurf access to Google Ads reports, search term analysis and AI Search campaign drafts, authenticated with an ADM API key. No public OpenAPI is published.
layout: provider
mcp_servers:
- description: Remote MCP server at app.adm.cc requiring an API key.
  name: ADM MCP Server
  slug: adm-cc-hosted-mcp-yml
modified: '2026-12-02'
name: ADM
nav: Providers
network: true
overview: 'ADM is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Marketing, Google Ads, and MCP.


  ADM''s developer surface includes getting-started guide, pricing, signup flow, engineering blog, documentation, and 16 more developer resources.'
plans:
- name: ADM Plans Pricing
  plan_count: 4
  slug: adm-cc-plans-pricing
random_paper: 29
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 29.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.56
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 29.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adm-cc/adm-cc-2026-11-03T120317.png
security:
- kind: authentication
  name: ADM Authentication
  slug: adm-cc-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ADM Domain Security
  slug: adm-cc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adm-cc
tags:
- Company
- Advertising
- Marketing
- Google Ads
- MCP
website: https://adm.cc
---
