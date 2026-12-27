---
access_model:
  confidence: high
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
  - scopes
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
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server that starts quick or full AI visibility audits of a website and reads their status, issues, sections, action plan and AI-assistant visibility results. Sign-in is OAut
  name: AI Visibility Check MCP Server
  slug: ai-visibility-check-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/aivisibilitycheck-io/plans/aivisibilitycheck-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aivisibilitycheck-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/aivisibilitycheck-io/authentication/aivisibilitycheck-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aivisibilitycheck-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aivisibilitycheck-io/scopes/aivisibilitycheck-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aivisibilitycheck-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/aivisibilitycheck-io/conformance/aivisibilitycheck-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aivisibilitycheck-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aivisibilitycheck-io/llms/aivisibilitycheck-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aivisibilitycheck-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/aivisibilitycheck-io/mcp/aivisibilitycheck-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aivisibilitycheck-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aivisibilitycheck-io/well-known/aivisibilitycheck-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aivisibilitycheck-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/aivisibilitycheck-io/hosts/aivisibilitycheck-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aivisibilitycheck-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/aivisibilitycheck-io/integrations/aivisibilitycheck-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aivisibilitycheck-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aivisibilitycheck-io/vendors/aivisibilitycheck-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aivisibilitycheck-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/aivisibilitycheck-io/packages/aivisibilitycheck-io-packages.yml
  title: ''
  type: SDKs
  url: packages/aivisibilitycheck-io-packages.yml
- group: build
  href: https://artifacts.apis.io/aivisibilitycheck-io/packages/aivisibilitycheck-io-packages.yml
  title: ''
  type: Packages
  url: packages/aivisibilitycheck-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/aivisibilitycheck-io/security/aivisibilitycheck-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aivisibilitycheck-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aivisibilitycheck.io/
- group: docs
  title: ''
  type: Documentation
  url: https://aivisibilitycheck.io/methodology/
- group: start
  title: ''
  type: GettingStarted
  url: https://aivisibilitycheck.io/free-seo-audit/
- group: company
  title: ''
  type: Blog
  url: https://aivisibilitycheck.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://aivisibilitycheck.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aivisibilitycheck.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aivisibilitycheck.io/terms/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thecyberspark
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thecyberspark
- group: start
  title: ''
  type: Login
  url: https://aivisibilitycheck.io/account
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aivisibilitycheck.io/privacy/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://aivisibilitycheck.io/mcp
  - status: 200
    url: https://aivisibilitycheck.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: AI Visibility Check is a product of Cyber Spark IT Services LTD (UK company number 14891489) that audits whether ChatGPT, Google and other AI assistants and search engines can find, understand and recommend a business, scoring the result out of 100. It offers free quick audits of a homepage and deeper audits that crawl and render the whole site, check outside sources and sample AI models, and exposes the same audits through a remote OAuth-protected MCP server used by Claude, ChatGPT and other MCP clients, a Chrome extension and a WordPress plugin.
image: https://aivisibilitycheck.io/social-preview.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at aivisibilitycheck.io over streamable HTTP requiring OAuth; 14 tools listed.
  name: AI Visibility Check MCP Server
  slug: io-aivisibilitycheck-mcp
modified: '2026-12-24'
name: AI Visibility Check
nav: Providers
network: true
overview: 'AI Visibility Check is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Visibility, SEO, Generative Engine Optimization, and MCP.


  AI Visibility Check''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: AI Visibility Check Plans Pricing
  plan_count: 3
  slug: aivisibilitycheck-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: AI Visibility Check Rate Limits
  slug: aivisibilitycheck-io-rate-limits
scopes:
- name: AI Visibility Check Scopes
  scope_count: 8
  slug: aivisibilitycheck-io-scopes
  summary_line: 8 scopes
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.99
      facet: regulatory
      mean: 15.1
      score: 35.0
      weight: 0.15
    base: 31.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.01
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AI Visibility Check Authentication
  slug: aivisibilitycheck-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AI Visibility Check Domain Security
  slug: aivisibilitycheck-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: aivisibilitycheck-io
tags:
- Company
- AI Visibility
- SEO
- Generative Engine Optimization
- MCP
- Website Audit
- Marketing
website: https://aivisibilitycheck.io/
---
