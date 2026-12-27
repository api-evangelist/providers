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
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: ADAGuard Agentic Access
  operation_count: 11
  slug: adaguard-io-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 2
apis:
- description: Hosted remote MCP server (streamable HTTP) that lets AI apps such as ChatGPT, Claude, Cursor and VS Code check pages for accessibility problems, read scan results and issues with their fixes, and comp
  name: ADAGuard MCP Server
  slug: adaguard-mcp-server
- baseURL: https://api.adaguard.io/v1
  baseurl_source: declared
  description: The Badges API from ADAGuard, for badges.
  name: ADAGuard Badges API
  slug: adaguard-io-badges-api
- baseURL: https://api.adaguard.io/v1
  baseurl_source: declared
  description: The Public API v1 API from ADAGuard, for public api v1.
  name: ADAGuard Public API v1 API
  slug: adaguard-io-public-api-v1-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/adaguard-io/agentic-access/adaguard-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adaguard-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/adaguard-io/rate-limits/adaguard-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adaguard-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/adaguard-io/plans/adaguard-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adaguard-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/adaguard-io/rules/adaguard-io-rules.yml
  title: ''
  type: Spectral
  url: rules/adaguard-io-rules.yml
- group: design
  href: https://artifacts.apis.io/adaguard-io/json-ld/adaguard-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adaguard-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/adaguard-io/vocabulary/adaguard-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/adaguard-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/adaguard-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/adaguard-io/data-model/adaguard-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adaguard-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/adaguard-io/conventions/adaguard-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/adaguard-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/adaguard-io/conventions/adaguard-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adaguard-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/adaguard-io/security/adaguard-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/adaguard-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/adaguard-io/authentication/adaguard-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adaguard-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/adaguard-io/scopes/adaguard-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/adaguard-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/adaguard-io/lifecycle/adaguard-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/adaguard-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/adaguard-io/errors/adaguard-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/adaguard-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/adaguard-io/errors/adaguard-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adaguard-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adaguard-io/conformance/adaguard-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adaguard-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/adaguard-io/llms/adaguard-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adaguard-io-llms.txt
- group: build
  href: https://artifacts.apis.io/adaguard-io/mcp/adaguard-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/adaguard-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/adaguard-io/mcp/adaguard-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adaguard-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/adaguard-io/well-known/adaguard-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/adaguard-io-security.txt
- group: auth
  href: https://artifacts.apis.io/adaguard-io/well-known/adaguard-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/adaguard-io-app-security.txt
- group: auth
  href: https://artifacts.apis.io/adaguard-io/well-known/adaguard-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/adaguard-io-api-security.txt
- group: auth
  href: https://artifacts.apis.io/adaguard-io/well-known/adaguard-io-adaguard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/adaguard-io-adaguard-security.txt
- group: agent
  href: https://artifacts.apis.io/adaguard-io/well-known/adaguard-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adaguard-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/adaguard-io/hosts/adaguard-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/adaguard-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/adaguard-io/integrations/adaguard-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/adaguard-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/adaguard-io/vendors/adaguard-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/adaguard-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/adaguard-io/packages/adaguard-io-packages.yml
  title: ''
  type: SDKs
  url: packages/adaguard-io-packages.yml
- group: build
  href: https://artifacts.apis.io/adaguard-io/packages/adaguard-io-packages.yml
  title: ''
  type: Packages
  url: packages/adaguard-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/adaguard-io/security/adaguard-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/adaguard-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/adaguard-io/security/adaguard-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adaguard-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adaguard.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.adaguard.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.adaguard.io/docs/api
- group: operate
  title: ''
  type: Support
  url: https://www.adaguard.io/help
- group: company
  title: ''
  type: Blog
  url: https://www.adaguard.io/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.adaguard.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.adaguard.io/register
- group: start
  title: ''
  type: Login
  url: https://app.adaguard.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adaguard.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adaguard.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adaguard-io
- group: operate
  title: ''
  type: Contact
  url: https://www.adaguard.io/contact
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://www.adaguard.io/accessibility-statement
- group: other
  title: ''
  type: Subprocessors
  url: https://www.adaguard.io/gdpr
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.adaguard.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.adaguard.io/gdpr
created: '2026-12-24'
description: ADAGuard offers automated website accessibility scanning tools that test pages against WCAG 2.2 and ADA compliance standards. It serves online retailers, SaaS products, e‑commerce sites, and developers using platforms such as WordPress, Shopify, Squarespace, React, and GitHub. The service provides real‑browser scans, issue fixes, VPAT reports, and integrations like a GitHub App, Action, and REST API.
image: https://www.adaguard.io/brand/adaguard-app-icon.png
json_schemas:
- name: ScanRequest
  property_count: 9
  slug: adaguard-io-scan-request
jsonld:
- class_count: 3
  name: Adaguard Io Context
  property_count: 13
  slug: adaguard-io-context
layout: provider
mcp_servers:
- description: ADAGuard's hosted remote MCP server lets MCP clients (ChatGPT, Claude, Cursor, VS Code, Claude Code) check pages for WCAG problems and read results in the signed-in person's ADAGuard account.
  name: ADAGuard MCP Server
  slug: adaguard-mcp-server
modified: '2026-12-24'
name: ADAGuard
nav: Providers
network: true
overview: 'ADAGuard publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Badges API, Public API v1 API, and 1 more. Tagged areas include Accessibility, Compliance, Web Accessibility Testing, ADA, and WCAG.


  The ADAGuard catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ADAGuard''s developer surface includes authentication, documentation, API reference, support, engineering blog, pricing, signup flow, and 41 more developer resources.'
plans:
- name: ADAGuard Plans Pricing
  plan_count: 6
  slug: adaguard-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: ADAGuard Rate Limits
  slug: adaguard-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: ADAGuard API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: adaguard-io-rules
scopes:
- name: ADAGuard Scopes
  scope_count: 5
  slug: adaguard-io-scopes
  summary_line: 5 scopes
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.15
      facet: regulatory
      mean: 15.1
      score: 56.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.4
  coverage:
    artifact_dirs: 26
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 66.2
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 56.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ADAGuard Authentication
  slug: adaguard-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ADAGuard Domain Security
  slug: adaguard-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ADAGuard Vulnerability Disclosure
  slug: adaguard-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: manage-scan-history
  slug: adaguard-io-manage-scan-history
  url: https://artifacts.apis.io/adaguard-io/skills/adaguard-io-manage-scan-history.md
- name: run-accessibility-scan
  slug: adaguard-io-run-accessibility-scan
  url: https://artifacts.apis.io/adaguard-io/skills/adaguard-io-run-accessibility-scan.md
slug: adaguard-io
tags:
- Accessibility
- Compliance
- Web Accessibility Testing
- ADA
- WCAG
- Software-as-a-Service
- E-Commerce
- Developer Tools
- MCP
website: https://adaguard.io/
---
