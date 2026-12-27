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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 48.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: checkmails Agentic Access
  operation_count: 3
  slug: checkmails-eu-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: Remote MCP server for email verification from AI assistants, advertised in the checkmails OpenAPI info.description at https://checkmails.eu/api/mcp (connect guide https://checkmails.eu/mcp); anonymous
  name: checkmails MCP Server
  slug: checkmails-mcp-server
- baseURL: https://checkmails.eu
  baseurl_source: declared
  description: The Bulk API from checkmails — 1 operation(s) for bulk.
  name: checkmails Bulk API
  slug: checkmails-eu-bulk-api
- baseURL: https://checkmails.eu
  baseurl_source: declared
  description: The Jobs API from checkmails — 1 operation(s) for jobs.
  name: checkmails Jobs API
  slug: checkmails-eu-jobs-api
- baseURL: https://checkmails.eu
  baseurl_source: declared
  description: The Verify API from checkmails — 1 operation(s) for verify.
  name: checkmails Verify API
  slug: checkmails-eu-verify-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/checkmails-eu/mcp/checkmails-eu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/checkmails-eu-mcp.yml
- group: agent
  href: https://artifacts.apis.io/checkmails-eu/agentic-access/checkmails-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/checkmails-eu-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/checkmails-eu/rate-limits/checkmails-eu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/checkmails-eu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/checkmails-eu/plans/checkmails-eu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/checkmails-eu-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/checkmails-eu/rules/checkmails-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/checkmails-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/checkmails-eu/json-ld/checkmails-eu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/checkmails-eu-context.jsonld
- group: design
  href: https://artifacts.apis.io/checkmails-eu/vocabulary/checkmails-eu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/checkmails-eu-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/checkmails-eu/data-model/checkmails-eu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/checkmails-eu-data-model.yml
- group: design
  href: https://artifacts.apis.io/checkmails-eu/conventions/checkmails-eu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/checkmails-eu-conventions.yml
- group: design
  href: https://artifacts.apis.io/checkmails-eu/lifecycle/checkmails-eu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/checkmails-eu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/checkmails-eu/errors/checkmails-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/checkmails-eu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/checkmails-eu/conformance/checkmails-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/checkmails-eu-conformance.yml
- group: other
  href: https://artifacts.apis.io/checkmails-eu/overlays/checkmails-eu-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/checkmails-eu-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/checkmails-eu/llms/checkmails-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/checkmails-eu-llms.txt
- group: other
  href: https://artifacts.apis.io/checkmails-eu/hosts/checkmails-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/checkmails-eu-hosts.yml
- group: build
  href: https://artifacts.apis.io/checkmails-eu/integrations/checkmails-eu-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/checkmails-eu-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/checkmails-eu/packages/checkmails-eu-packages.yml
  title: ''
  type: SDKs
  url: packages/checkmails-eu-packages.yml
- group: build
  href: https://artifacts.apis.io/checkmails-eu/packages/checkmails-eu-packages.yml
  title: ''
  type: Packages
  url: packages/checkmails-eu-packages.yml
- group: auth
  href: https://artifacts.apis.io/checkmails-eu/authentication/checkmails-eu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/checkmails-eu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/checkmails-eu/security/checkmails-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/checkmails-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://checkmails.eu/
- group: docs
  title: ''
  type: Documentation
  url: https://checkmails.eu/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://checkmails.eu/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://checkmails.eu/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://checkmails.eu/cgv
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://checkmails.eu/privacy
- group: auth
  title: ''
  type: Security
  url: https://checkmails.eu/security
- group: commercial
  title: ''
  type: Legal
  url: https://checkmails.eu/legal
- group: other
  title: ''
  type: SubProcessors
  url: https://checkmails.eu/subprocessors
- group: build
  title: ''
  type: Integrations
  url: https://checkmails.eu/odoo
- group: commercial
  href: https://artifacts.apis.io/checkmails-eu/terms/checkmails-eu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/checkmails-eu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/checkmails-eu/privacy/checkmails-eu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/checkmails-eu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/checkmails-eu/eligibility/checkmails-eu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/checkmails-eu-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/checkmails-eu/data-license/checkmails-eu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/checkmails-eu-data-license.yml
created: '2026-11-03'
description: checkmails (checkmails.eu) is a European real-time SMTP email verification service operated by ZENITH SARL (Tourcoing, France; SIREN 104 935 366). It checks addresses live against recipient mail servers (RCPT TO, no email sent), including iCloud/@me/@mac via a dedicated EU proxy, from uploaded Excel/CSV lists, a REST API, an MCP integration for AI assistants, and a free Odoo module. Data is hosted by Scaleway in Paris, payments go through Mollie, files are auto-deleted, and the service is positioned as a GDPR-native alternative to US verifiers.
image: https://checkmails.eu/static/og-card.png
json_schemas:
- name: Result
  property_count: 10
  slug: checkmails-eu-result
jsonld:
- class_count: 2
  name: Checkmails Eu Context
  property_count: 12
  slug: checkmails-eu-context
layout: provider
mcp_servers:
- description: Official remote MCP server published by checkmails.eu for SMTP email verification from AI agents (Claude, Cursor, ChatGPT, any MCP client). JSON-RPC 2.0, MCP protocol revision 2025-06-18.
  name: checkmails MCP server
  slug: checkmails-mcp-server
modified: '2026-11-03'
name: checkmails
nav: Providers
network: true
overview: 'checkmails publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Bulk API, Jobs API, Verify API, and 1 more. Tagged areas include Company, Email Verification, SMTP, GDPR, and Data Quality.


  The checkmails catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  checkmails'' developer surface includes authentication, documentation, pricing, signup flow, legal docs, and 29 more developer resources.'
plans:
- name: checkmails Plans Pricing
  plan_count: 6
  slug: checkmails-eu-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 4
  name: checkmails Rate Limits
  slug: checkmails-eu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: checkmails API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: checkmails-eu-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.38
  coverage:
    artifact_dirs: 31
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 63.3
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/checkmails-eu/checkmails-eu-2026-12-08T195857.png
security:
- kind: authentication
  name: checkmails Authentication
  slug: checkmails-eu-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: checkmails Domain Security
  slug: checkmails-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: checkmails-eu
tags:
- Company
- Email Verification
- SMTP
- GDPR
- Data Quality
- European Union
- MCP
- Odoo
website: https://checkmails.eu/
---
