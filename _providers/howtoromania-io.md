---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium — 8 tools free with no key, a daily free allowance on every free key, prepaid credits above it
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: HowToRomania Agentic Access
  operation_count: 24
  slug: howtoromania-io-agentic-access
  summary_line: 24 operations · 4 acting
api_count: 4
apis:
- baseURL: https://api.howtoromania.io
  baseurl_source: declared
  description: The Billing API from HowToRomania, covering billing operations on the HowToRomania REST API at api.howtoromania.io.
  name: HowToRomania Billing API
  slug: howtoromania-io-billing-api
- baseURL: https://api.howtoromania.io
  baseurl_source: declared
  conformant_ops: 0
  description: The BNR rates (free) API from HowToRomania, covering bnr rates (free) operations on the HowToRomania REST API at api.howtoromania.io.
  name: HowToRomania BNR rates (free) API
  slug: howtoromania-io-bnr-rates-free-api
- baseURL: https://api.howtoromania.io
  baseurl_source: declared
  description: The Companies API from HowToRomania, covering companies operations on the HowToRomania REST API at api.howtoromania.io.
  name: HowToRomania Companies API
  slug: howtoromania-io-companies-api
- baseURL: https://api.howtoromania.io
  baseurl_source: declared
  description: The Courts API from HowToRomania, covering courts operations on the HowToRomania REST API at api.howtoromania.io.
  name: HowToRomania Courts API
  slug: howtoromania-io-courts-api
- baseURL: https://api.howtoromania.io
  baseurl_source: declared
  description: The e-Factura API from HowToRomania, covering e-factura operations on the HowToRomania REST API at api.howtoromania.io.
  name: HowToRomania E Factura API
  slug: howtoromania-io-e-factura-api
- baseURL: https://api.howtoromania.io
  baseurl_source: declared
  description: The Keys API from HowToRomania, covering keys operations on the HowToRomania REST API at api.howtoromania.io.
  name: HowToRomania Keys API
  slug: howtoromania-io-keys-api
- baseURL: https://api.howtoromania.io
  baseurl_source: declared
  description: The Legislation API from HowToRomania, covering legislation operations on the HowToRomania REST API at api.howtoromania.io.
  name: HowToRomania Legislation API
  slug: howtoromania-io-legislation-api
- baseURL: https://api.howtoromania.io
  baseurl_source: declared
  description: The Me API from HowToRomania, covering me operations on the HowToRomania REST API at api.howtoromania.io.
  name: HowToRomania Me API
  slug: howtoromania-io-me-api
- baseURL: https://api.howtoromania.io
  baseurl_source: declared
  conformant_ops: 0
  description: The Pricing API from HowToRomania, covering pricing operations on the HowToRomania REST API at api.howtoromania.io.
  name: HowToRomania Pricing API
  slug: howtoromania-io-pricing-api
- baseURL: https://api.howtoromania.io
  baseurl_source: declared
  description: The Validation API from HowToRomania, covering validation operations on the HowToRomania REST API at api.howtoromania.io.
  name: HowToRomania Validation API
  slug: howtoromania-io-validation-api
- baseURL: https://api.howtoromania.io
  baseurl_source: declared
  description: 'The free Base data API from HowToRomania: Romanian public holidays and SIRUTA place lookup (search, by code, and reverse lookup by coordinates).'
  name: HowToRomania Base data (free) API
  slug: howtoromania-io-base-data-free-api
artifact_total: 20
common:
- group: start
  title: ''
  type: SignUp
  url: https://api.howtoromania.io/signup
- group: other
  href: https://artifacts.apis.io/howtoromania-io/capabilities/howtoromania-io-capability-edges.yml
  title: HowToRomania Business Capability Map
  type: X-CapabilityMap
  url: capabilities/howtoromania-io-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/howtoromania-io/integrations/howtoromania-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/howtoromania-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/howtoromania-io/agentic-access/howtoromania-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/howtoromania-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/howtoromania-io/rate-limits/howtoromania-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/howtoromania-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/howtoromania-io/rules/howtoromania-io-rules.yml
  title: ''
  type: Spectral
  url: rules/howtoromania-io-rules.yml
- group: design
  href: https://artifacts.apis.io/howtoromania-io/json-ld/howtoromania-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/howtoromania-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/howtoromania-io/vocabulary/howtoromania-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/howtoromania-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/howtoromania-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/howtoromania-io/data-model/howtoromania-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/howtoromania-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/howtoromania-io/authentication/howtoromania-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/howtoromania-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/howtoromania-io/errors/howtoromania-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/howtoromania-io-problem-types.yml
- group: other
  href: https://artifacts.apis.io/howtoromania-io/overlays/howtoromania-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/howtoromania-io-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/howtoromania-io/mcp/howtoromania-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/howtoromania-io-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/howtoromania-io/plans/howtoromania-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/howtoromania-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/howtoromania-io/conformance/howtoromania-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/howtoromania-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/howtoromania-io/llms/howtoromania-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/howtoromania-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/howtoromania-io/mcp/howtoromania-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/howtoromania-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/howtoromania-io/well-known/howtoromania-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/howtoromania-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/howtoromania-io/hosts/howtoromania-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/howtoromania-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/howtoromania-io/vendors/howtoromania-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/howtoromania-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/howtoromania-io/security/howtoromania-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/howtoromania-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://howtoromania.io/
- group: docs
  title: ''
  type: Documentation
  url: https://api.howtoromania.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.howtoromania.io/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://api.howtoromania.io/v1/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://howtoromania.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://howtoromania.io/privacy
- group: commercial
  href: https://artifacts.apis.io/howtoromania-io/terms/howtoromania-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/howtoromania-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/howtoromania-io/privacy/howtoromania-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/howtoromania-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/howtoromania-io/eligibility/howtoromania-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/howtoromania-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/howtoromania-io/ai-preferences/howtoromania-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/howtoromania-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/howtoromania-io/data-license/howtoromania-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/howtoromania-io-data-license.yml
- group: docs
  title: ''
  type: OpenAPISource
  url: https://api.howtoromania.io/openapi.json
created: '2026-10-30'
description: HowToRomania provides a comprehensive Romanian public registry data API, offering access to company information, court cases, e‑Factura processing, and legislation. It serves AI agents and developers with REST and MCP endpoints, delivering structured JSON data for corporate due‑diligence, legal compliance, and financial analysis across Romania. The service includes detailed company lookup by CUI/VAT, financial statements, representatives, risk reports, court case histories, and e‑Factura validation, generation, parsing, and PDF handling, all with transparent credit pricing.
image: https://howtoromania.io/og-image.png
jsonld:
- class_count: 2
  name: Howtoromania Io Context
  property_count: 3
  slug: howtoromania-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.howtoromania.io.
  name: HowToRomania MCP Server
  slug: howtoromania-io-mcp-yml
modified: '2026-12-23'
name: HowToRomania
nav: Providers
network: true
overview: 'HowToRomania publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Billing API, BNR rates (free) API, Companies API, and 8 more. Tagged areas include Company, Data, Finance, Legal, and Artificial Intelligence.


  The HowToRomania catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HowToRomania''s developer surface includes signup flow, authentication, documentation, API reference, pricing, and 29 more developer resources.'
plans:
- name: HowToRomania Plans Pricing
  plan_count: 5
  slug: howtoromania-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 3
  name: HowToRomania Rate Limits
  slug: howtoromania-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: HowToRomania API Rules
  rule_count: 67
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 5
  slug: howtoromania-io-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.91
  coverage:
    artifact_dirs: 35
    catalog_earned: 74.8
    catalog_earned_first_party: 24.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.2
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 62.4
    developer_ergonomics: 34.2
    discoverability: 80.0
    operational_transparency: 28.6
  previous_composite: 50.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/howtoromania-io/howtoromania-io-2026-11-03T133502.png
security:
- kind: authentication
  name: HowToRomania Authentication
  slug: howtoromania-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: HowToRomania Domain Security
  slug: howtoromania-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: company-info
  slug: howtoromania-io-company-info
  url: https://artifacts.apis.io/howtoromania-io/skills/howtoromania-io-company-info.md
slug: howtoromania-io
tags:
- Company
- Data
- Finance
- Legal
- Artificial Intelligence
website: https://howtoromania.io/
---
