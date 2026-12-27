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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: REST API that generates fiscal documents (SdI/FatturaPA XML, PEPPOL BIS UBL, KSeF FA(3) XML, ZUGFeRD/Factur-X bundles and PDFs) from one shared POP payload and optionally sends them through the accoun
  name: POP Cloud API
  slug: pop-cloud-api
- description: Headless account creation and setup flow (OTP request and verification, wizard status, account-setup read and save) built for MCP clients, LLMs and external integrations, independent of the browser lo
  name: POP Onboarding API
  slug: pop-onboarding-api
- description: Official Model Context Protocol server for POP, offered both as a hosted stateless Streamable HTTP endpoint at mcp.popapi.io/mcp (Bearer license key) and as the local stdio npm package @getpopapi/pop-
  name: POP MCP Server
  slug: pop-mcp-server
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/popapi-io/llms/popapi-io-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/popapi-io-docs-llms.txt
- group: operate
  href: https://artifacts.apis.io/popapi-io/rate-limits/popapi-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/popapi-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/popapi-io/plans/popapi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/popapi-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/popapi-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/popapi-io/changelog/popapi-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/popapi-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/popapi-io/conventions/popapi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/popapi-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/popapi-io/sandbox/popapi-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/popapi-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/popapi-io/authentication/popapi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/popapi-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/popapi-io/lifecycle/popapi-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/popapi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/popapi-io/lifecycle/popapi-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/popapi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/popapi-io/errors/popapi-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/popapi-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/popapi-io/conformance/popapi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/popapi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/popapi-io/llms/popapi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/popapi-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/popapi-io/mcp/popapi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/popapi-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/popapi-io/hosts/popapi-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/popapi-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/popapi-io/integrations/popapi-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/popapi-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/popapi-io/vendors/popapi-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/popapi-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/popapi-io/packages/popapi-io-packages.yml
  title: ''
  type: SDKs
  url: packages/popapi-io-packages.yml
- group: build
  href: https://artifacts.apis.io/popapi-io/packages/popapi-io-packages.yml
  title: ''
  type: Packages
  url: packages/popapi-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/popapi-io/security/popapi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/popapi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://popapi.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.popapi.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.popapi.io/en/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.popapi.io/en/guides/getting-started/get-your-license-key
- group: commercial
  title: ''
  type: Pricing
  url: https://popapi.io/pricing/
- group: operate
  title: ''
  type: Support
  url: https://assistenza.popapi.io/support/tickets/new
- group: commercial
  title: ''
  type: TermsOfService
  url: https://popapi.io/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://popapi.io/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getpopapi
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/getpopapi/pop-api-public-docs/
- group: build
  title: ''
  type: Integrations
  url: https://popapi.io/integrations/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.popapi.io/en/release-notes/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://popapi.io/privacy-policy/
created: '2026-12-25'
description: POP (popapi.io), operated by Babini Mazzari S.r.l. of Lugo, Italy, is a European e-invoicing platform for e-commerce. Its POP Cloud API generates fiscal documents (Italian SdI/FatturaPA XML, PEPPOL BIS UBL, Polish KSeF FA(3), German ZUGFeRD/Factur-X and PDF) from a single shared payload and delivers them through active channels such as SdI, PEPPOL, KSeF, Zoho and webhooks. POP also ships WooCommerce and Shopify apps, official n8n nodes, a local stdio MCP package and a hosted remote MCP server at mcp.popapi.io, plus a sandbox gateway for testing without spending credits.
image: https://popapi.io/seo/pop-og-1200x630.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.popapi.io requiring an API key; 16 tools listed.
  name: POP MCP Server
  slug: io-github-popapidev-pop-mcp
modified: '2026-12-25'
name: POP
nav: Providers
network: true
overview: 'POP is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Cloud API, and 2 more. Tagged areas include Company, E-Invoicing, Invoicing, Tax Compliance, and Peppol.


  POP''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 26 more developer resources.'
plans:
- name: POP Plans Pricing
  plan_count: 5
  slug: popapi-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: POP Rate Limits
  slug: popapi-io-rate-limits
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 40.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.67
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 69.8
    discoverability: 80.0
    operational_transparency: 45.2
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: POP Authentication
  slug: popapi-io-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: POP Domain Security
  slug: popapi-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 2
skills:
- name: pop-invoicing
  slug: popapi-io-pop-invoicing-codex
  url: https://artifacts.apis.io/popapi-io/skills/popapi-io-pop-invoicing-codex.md
- name: pop-invoicing
  slug: popapi-io-pop-invoicing
  url: https://artifacts.apis.io/popapi-io/skills/popapi-io-pop-invoicing.md
slug: popapi-io
tags:
- Company
- E-Invoicing
- Invoicing
- Tax Compliance
- Peppol
- FatturaPA
- KSeF
- ZUGFeRD
- E-Commerce
- MCP
website: https://popapi.io/
---
