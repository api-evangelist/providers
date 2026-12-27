---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 50.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Apixies Agentic Access
  operation_count: 54
  slug: apixies-io-agentic-access
  summary_line: 54 operations · 19 acting
api_count: 2
apis:
- description: Model Context Protocol server exposing the Apixies utility APIs as tools for AI assistants. Offered as a hosted streamable-HTTP server at https://apixies.io/mcp with OAuth sign-in using an Apixies acc
  name: Apixies MCP Server
  slug: apixies-mcp-server
- baseURL: https://apixies.io
  baseurl_source: declared
  description: Convert data between formats
  name: Apixies Converter API
  slug: apixies-io-converter-api
- baseURL: https://apixies.io
  baseurl_source: declared
  description: Generate values, images and documents
  name: Apixies Generator API
  slug: apixies-io-generator-api
- baseURL: https://apixies.io
  baseurl_source: declared
  description: Inspect domains, URLs, certificates, headers and other resources
  name: Apixies Inspector API
  slug: apixies-io-inspector-api
- baseURL: https://apixies.io
  baseurl_source: declared
  description: Lookup
  name: Apixies Lookup API
  slug: apixies-io-lookup-api
- baseURL: https://apixies.io
  baseurl_source: declared
  description: Health and readiness checks
  name: Apixies System API
  slug: apixies-io-system-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/apixies-io/agentic-access/apixies-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apixies-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/apixies-io/rate-limits/apixies-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apixies-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apixies-io/plans/apixies-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apixies-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/apixies-io/rules/apixies-io-rules.yml
  title: ''
  type: Spectral
  url: rules/apixies-io-rules.yml
- group: design
  href: https://artifacts.apis.io/apixies-io/json-ld/apixies-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apixies-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/apixies-io/vocabulary/apixies-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apixies-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/apixies-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/apixies-io/data-model/apixies-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apixies-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/apixies-io/changelog/apixies-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/apixies-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/apixies-io/conventions/apixies-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apixies-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/apixies-io/security/apixies-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/apixies-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apixies-io/authentication/apixies-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apixies-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/apixies-io/lifecycle/apixies-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apixies-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/apixies-io/errors/apixies-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/apixies-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/apixies-io/errors/apixies-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apixies-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apixies-io/conformance/apixies-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apixies-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apixies-io/llms/apixies-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apixies-io-llms.txt
- group: build
  href: https://artifacts.apis.io/apixies-io/mcp/apixies-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/apixies-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/apixies-io/mcp/apixies-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apixies-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/apixies-io/well-known/apixies-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apixies-io-security.txt
- group: agent
  href: https://artifacts.apis.io/apixies-io/well-known/apixies-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apixies-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/apixies-io/hosts/apixies-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/apixies-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/apixies-io/packages/apixies-io-packages.yml
  title: ''
  type: SDKs
  url: packages/apixies-io-packages.yml
- group: build
  href: https://artifacts.apis.io/apixies-io/packages/apixies-io-packages.yml
  title: ''
  type: Packages
  url: packages/apixies-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://apixies.io/
- group: docs
  title: ''
  type: Documentation
  url: https://apixies.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://apixies.io/docs/endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://apixies.io/guides/getting-started-mcp-server
- group: operate
  title: ''
  type: ChangeLog
  url: https://apixies.io/changelog
- group: operate
  title: ''
  type: Support
  url: https://apixies.io/contact
- group: docs
  title: ''
  type: Guides
  url: https://apixies.io/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://apixies.io/#dev-tier
- group: start
  title: ''
  type: SignUp
  url: https://apixies.io/register
- group: start
  title: ''
  type: Login
  url: https://apixies.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apixies.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apixies.io/privacy
- group: other
  title: ''
  type: Playground
  url: https://apixies.io/playground
- group: company
  title: ''
  type: About
  url: https://apixies.io/about
- group: auth
  href: https://artifacts.apis.io/apixies-io/security/apixies-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apixies-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apixies-io/security/apixies-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apixies-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://apixies.io/privacy
created: '2026-12-24'
description: 'Apixies is a free developer API suite built in Switzerland: small, focused REST utility APIs behind a single X-API-Key, covering web and security inspection (SSL certificates, security headers, DNS lookup and propagation, WHOIS, redirects, CORS, email and email-auth validation), format conversion (HTML/Markdown to PDF, JSON/CSV/YAML/XML), and generators (QR codes, UUIDs, passwords, screenshots). Every endpoint answers in one consistent JSON envelope, and the same tools are exposed to AI assistants through a hosted OAuth MCP server and a local stdio MCP package listed in the official MCP Registry as io.apixies/mcp-server.'
image: https://apixies.io/apple-touch-icon.png
json_schemas:
- name: SuccessEnvelope
  property_count: 5
  slug: apixies-io-success-envelope
jsonld:
- class_count: 2
  name: Apixies Io Context
  property_count: 6
  slug: apixies-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at apixies.io requiring OAuth; 45 tools listed.
  name: Apixies MCP Server
  slug: apixies-mcp-server
modified: '2026-12-24'
name: Apixies
nav: Providers
network: true
overview: 'Apixies publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Converter API, Generator API, Inspector API, and 3 more. Tagged areas include Company, Developer Tools, Utilities, SSL, and DNS.


  The Apixies catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Apixies'' developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, pricing, and 34 more developer resources.'
plans:
- name: Apixies Plans Pricing
  plan_count: 3
  slug: apixies-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: Apixies Rate Limits
  slug: apixies-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Apixies API Rules
  rule_count: 65
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 7
  slug: apixies-io-rules
score:
  band: strong
  composite: 60.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.27
      facet: regulatory
      mean: 13.2
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.57
  coverage:
    artifact_dirs: 28
    catalog_earned: 77.2
    catalog_earned_first_party: 24.0
    catalog_gap: 37.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.5
    developer_ergonomics: 59.9
    discoverability: 85.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Apixies Authentication
  slug: apixies-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Apixies Domain Security
  slug: apixies-io-domain-security
  summary_line: TLSv1.2 · HSTS
- kind: vulnerability-disclosure
  name: Apixies Vulnerability Disclosure
  slug: apixies-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: apixies-io-audit-domain-security
  slug: apixies-io-audit-domain-security
  url: https://artifacts.apis.io/apixies-io/skills/apixies-io-audit-domain-security.md
- name: apixies-io-convert-data-formats
  slug: apixies-io-convert-data-formats
  url: https://artifacts.apis.io/apixies-io/skills/apixies-io-convert-data-formats.md
- name: apixies-io-inspect-web-page
  slug: apixies-io-inspect-web-page
  url: https://artifacts.apis.io/apixies-io/skills/apixies-io-inspect-web-page.md
- name: apixies-io-render-documents-to-pdf
  slug: apixies-io-render-documents-to-pdf
  url: https://artifacts.apis.io/apixies-io/skills/apixies-io-render-documents-to-pdf.md
slug: apixies-io
tags:
- Company
- Developer Tools
- Utilities
- SSL
- DNS
- Email Verification
- PDF Generation
- Data Conversion
- MCP
- Web Inspection
website: https://apixies.io/
---
