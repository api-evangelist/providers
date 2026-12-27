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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: OpenQR.io Agentic Access
  operation_count: 14
  slug: openqr-io-agentic-access
  summary_line: 14 operations · 8 acting
api_count: 1
apis:
- description: Hosted remote MCP server (Streamable HTTP) that lets AI assistants such as Claude and ChatGPT list, create, preview, update and archive QR codes, read scan statistics and manage folders in an OpenQR a
  name: OpenQR.io MCP Server
  slug: openqr-io-mcp
- baseURL: https://api.openqr.io/api/v1
  baseurl_source: declared
  description: Upload logos and list the logos you can place in the middle of a QR code.
  name: OpenQR.io Files API
  slug: openqr-io-files-api
- baseURL: https://api.openqr.io/api/v1
  baseurl_source: declared
  description: Organise your QR codes in folders. A QR code can be in one folder at a time.
  name: OpenQR.io Folders API
  slug: openqr-io-folders-api
- baseURL: https://api.openqr.io/api/v1
  baseurl_source: declared
  description: Create, preview, update and archive static and dynamic QR codes, and design how they look.
  name: OpenQR.io QR Codes API
  slug: openqr-io-qr-codes-api
- baseURL: https://api.openqr.io/api/v1
  baseurl_source: declared
  description: Your account's plan and how many QR codes you can still create.
  name: OpenQR.io Users API
  slug: openqr-io-users-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/openqr-io/agentic-access/openqr-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openqr-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/openqr-io/rate-limits/openqr-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openqr-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openqr-io/plans/openqr-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openqr-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/openqr-io/rules/openqr-io-rules.yml
  title: ''
  type: Spectral
  url: rules/openqr-io-rules.yml
- group: design
  href: https://artifacts.apis.io/openqr-io/json-ld/openqr-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openqr-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/openqr-io/vocabulary/openqr-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openqr-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openqr-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openqr-io/data-model/openqr-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openqr-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/openqr-io/conventions/openqr-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openqr-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/openqr-io/scopes/openqr-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/openqr-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/openqr-io/errors/openqr-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openqr-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openqr-io/conformance/openqr-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openqr-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openqr-io/llms/openqr-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openqr-io-llms.txt
- group: build
  href: https://artifacts.apis.io/openqr-io/mcp/openqr-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/openqr-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/openqr-io/mcp/openqr-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openqr-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/openqr-io/well-known/openqr-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openqr-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/openqr-io/hosts/openqr-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/openqr-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/openqr-io/integrations/openqr-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/openqr-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/openqr-io/vendors/openqr-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/openqr-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/openqr-io/packages/openqr-io-packages.yml
  title: ''
  type: SDKs
  url: packages/openqr-io-packages.yml
- group: build
  href: https://artifacts.apis.io/openqr-io/packages/openqr-io-packages.yml
  title: ''
  type: Packages
  url: packages/openqr-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/openqr-io/authentication/openqr-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openqr-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://openqr.io/
- group: auth
  href: https://artifacts.apis.io/openqr-io/security/openqr-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openqr-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.openqr.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.openqr.io/#tag/QR-Codes
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.openqr.io/guides/introduction.md
- group: company
  title: ''
  type: Blog
  url: https://openqr.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OpenQR
- group: commercial
  title: ''
  type: Pricing
  url: https://openqr.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.openqr.io/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openqr.io/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openqr.io/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://openqr.io/contact-us/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://openqr.io/privacy-policy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://openqr.io/privacy-policy/
created: '2026-12-25'
description: OpenQR.io is a dynamic and static QR code generator and management platform for businesses, founded in 2023 in Lithuania. Customers create a QR code once, print it, and change where it points later without reprinting, with scan analytics on every dynamic code. Developers manage QR codes, folders and logo files through a bearer-key REST API at api.openqr.io, AI assistants connect through a hosted OAuth-protected MCP server at mcp.openqr.io, and no-code users work through an official n8n community node.
image: https://mcp.openqr.io/assets/icons/openqr-192x192.png
jsonld:
- class_count: 18
  name: Openqr Io Context
  property_count: 67
  slug: openqr-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.openqr.io requiring OAuth; 12 tools listed.
  name: OpenQR.io MCP server
  slug: openqr-io-mcp-server
modified: '2026-12-25'
name: OpenQR.io
nav: Providers
network: true
overview: 'OpenQR.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Files API, Folders API, QR Codes API, and 2 more. Tagged areas include Company, QR Codes, Dynamic QR Codes, Marketing, and Analytics.


  The OpenQR.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenQR.io''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 29 more developer resources.'
plans:
- name: OpenQR.io Plans Pricing
  plan_count: 5
  slug: openqr-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: OpenQR.io Rate Limits
  slug: openqr-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: OpenQR.io API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: openqr-io-rules
scopes:
- name: OpenQR.io Scopes
  scope_count: 1
  slug: openqr-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 59.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.54
  coverage:
    artifact_dirs: 24
    catalog_earned: 77.8
    catalog_earned_first_party: 24.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.1
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OpenQR.io Authentication
  slug: openqr-io-authentication
  summary_line: http/oauth2/apiKey · 3 schemes
- kind: domain-security
  name: OpenQR.io Domain Security
  slug: openqr-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: openqr-io-change-qr-destination
  slug: openqr-io-change-qr-destination
  url: https://artifacts.apis.io/openqr-io/skills/openqr-io-change-qr-destination.md
- name: openqr-io-create-dynamic-qr-code
  slug: openqr-io-create-dynamic-qr-code
  url: https://artifacts.apis.io/openqr-io/skills/openqr-io-create-dynamic-qr-code.md
- name: openqr-io-preview-then-save
  slug: openqr-io-preview-then-save
  url: https://artifacts.apis.io/openqr-io/skills/openqr-io-preview-then-save.md
slug: openqr-io
tags:
- Company
- QR Codes
- Dynamic QR Codes
- Marketing
- Analytics
- MCP
- Link Management
website: https://openqr.io/
---
