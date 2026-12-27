---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: ONOMARK Agentic Access
  operation_count: 10
  slug: onomark-com-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 1
apis:
- baseURL: https://nqnqpbusjrsartwjfznu.supabase.co/functions/v1/onomark-gateway
  baseurl_source: declared
  description: Combined checks in a single call
  name: ONOMARK Bundles API
  slug: onomark-com-bundles-api
- baseURL: https://nqnqpbusjrsartwjfznu.supabase.co/functions/v1/onomark-gateway
  baseurl_source: declared
  description: UK company register lookups (50 credits)
  name: ONOMARK Companies API
  slug: onomark-com-companies-api
- baseURL: https://nqnqpbusjrsartwjfznu.supabase.co/functions/v1/onomark-gateway
  baseurl_source: declared
  description: Peru debarment-list checks (20 credits)
  name: ONOMARK Compliance API
  slug: onomark-com-compliance-api
- baseURL: https://nqnqpbusjrsartwjfznu.supabase.co/functions/v1/onomark-gateway
  baseurl_source: declared
  description: Colombian public tenders (20 credits)
  name: ONOMARK Procurement API
  slug: onomark-com-procurement-api
- baseURL: https://nqnqpbusjrsartwjfznu.supabase.co/functions/v1/onomark-gateway
  baseurl_source: declared
  description: Trademark answers for the United States and Canada
  name: ONOMARK Trademarks API
  slug: onomark-com-trademarks-api
- baseURL: https://nqnqpbusjrsartwjfznu.supabase.co/functions/v1/onomark-gateway
  baseurl_source: declared
  description: European VAT, IBAN and email validations (1 credit each)
  name: ONOMARK Validation API
  slug: onomark-com-validation-api
artifact_total: 25
common:
- group: build
  href: https://artifacts.apis.io/onomark-com/integrations/onomark-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/onomark-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/onomark-com/agentic-access/onomark-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/onomark-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/onomark-com/rate-limits/onomark-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/onomark-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/onomark-com/plans/onomark-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onomark-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/onomark-com/rules/onomark-com-rules.yml
  title: ''
  type: Spectral
  url: rules/onomark-com-rules.yml
- group: design
  href: https://artifacts.apis.io/onomark-com/json-ld/onomark-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/onomark-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/onomark-com/vocabulary/onomark-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/onomark-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/onomark-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/onomark-com/data-model/onomark-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/onomark-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/onomark-com/conventions/onomark-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/onomark-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/onomark-com/sandbox/onomark-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/onomark-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/onomark-com/authentication/onomark-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onomark-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/onomark-com/lifecycle/onomark-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/onomark-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/onomark-com/lifecycle/onomark-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/onomark-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/onomark-com/errors/onomark-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/onomark-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/onomark-com/errors/onomark-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/onomark-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/onomark-com/conformance/onomark-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onomark-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/onomark-com/llms/onomark-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onomark-com-llms.txt
- group: build
  href: https://artifacts.apis.io/onomark-com/mcp/onomark-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/onomark-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/onomark-com/mcp/onomark-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/onomark-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/onomark-com/well-known/onomark-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onomark-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/onomark-com/hosts/onomark-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/onomark-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/onomark-com/vendors/onomark-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/onomark-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/onomark-com/packages/onomark-com-packages.yml
  title: ''
  type: SDKs
  url: packages/onomark-com-packages.yml
- group: build
  href: https://artifacts.apis.io/onomark-com/packages/onomark-com-packages.yml
  title: ''
  type: Packages
  url: packages/onomark-com-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://onomark.com/developers/use-cases/customer-onboarding-checks/
- group: docs
  title: ''
  type: APIReference
  url: https://onomark.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/onomark-com/security/onomark-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onomark-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onomark.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://onomark.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://onomark.com/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://onomark.com/developers/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://onomark.com/developers/panel/
- group: start
  title: ''
  type: Login
  url: https://onomark.com/account/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onomark.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onomark.com/terms/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/infobeingeniis-cpu
created: '2026-12-24'
description: ONOMARK, operated by BE INGENIIS, publishes trademark name-check and European business-validation APIs. Trademark queries return a verdict, matches and a plain-language explanation of each similar mark; coverage runs live against the United States and European Union registers and against ONOMARK's own databases for Canada, Singapore, Brazil, Chile, Colombia, Peru and Ecuador. The validation side handles EU VAT numbers through VIES (with the consultation number for the caller's records), IBAN account numbers and email addresses, and exposes a combined SME check for customer and supplier onboarding. A single API key draws from a prepaid credit balance; a free trial credit grant is available without a card. Consumer-facing trademark checks, an Amazon brand pre-check and a name generator are published on the same site.
image: https://onomark.com/assets/img/lockup-sobre-oscuro.png
json_schemas:
- name: LogoCheckResult
  property_count: 12
  slug: onomark-com-logo-check-result
- name: PeSanctionsResult
  property_count: 6
  slug: onomark-com-pe-sanctions-result
- name: TrademarkResult
  property_count: 10
  slug: onomark-com-trademark-result
- name: UkLookupResult
  property_count: 8
  slug: onomark-com-uk-lookup-result
- name: VatRequest
  property_count: 4
  slug: onomark-com-vat-request
- name: VatResult
  property_count: 7
  slug: onomark-com-vat-result
jsonld:
- class_count: 17
  name: Onomark Com Context
  property_count: 107
  slug: onomark-com-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 6 tools listed.
  name: ONOMARK MCP Server
  slug: onomark
modified: '2026-12-24'
name: ONOMARK
nav: Providers
network: true
overview: 'ONOMARK publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Bundles API, Companies API, Compliance API, and 3 more. Tagged areas include Trademarks, Brand Protection, VAT Validation, IBAN Validation, and Email Verification.


  The ONOMARK catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ONOMARK''s developer surface includes sandbox, authentication, getting-started guide, API reference, documentation, pricing, signup flow, and 30 more developer resources.'
plans:
- name: ONOMARK Plans Pricing
  plan_count: 4
  slug: onomark-com-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: ONOMARK Rate Limits
  slug: onomark-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: ONOMARK API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: onomark-com-rules
score:
  band: strong
  composite: 62.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.54
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 83.3
    developer_ergonomics: 64.5
    discoverability: 81.7
    operational_transparency: 31.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ONOMARK Authentication
  slug: onomark-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ONOMARK Domain Security
  slug: onomark-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: customer-onboarding-checks
  slug: onomark-com-customer-onboarding-checks
  url: https://artifacts.apis.io/onomark-com/skills/onomark-com-customer-onboarding-checks.md
- name: supplier-sanctions-screening
  slug: onomark-com-supplier-sanctions-screening
  url: https://artifacts.apis.io/onomark-com/skills/onomark-com-supplier-sanctions-screening.md
- name: trademark-check-before-launch
  slug: onomark-com-trademark-check-before-launch
  url: https://artifacts.apis.io/onomark-com/skills/onomark-com-trademark-check-before-launch.md
- name: uk-companies-house-lookup
  slug: onomark-com-uk-companies-house-lookup
  url: https://artifacts.apis.io/onomark-com/skills/onomark-com-uk-companies-house-lookup.md
- name: vat-validation-at-checkout
  slug: onomark-com-vat-validation-at-checkout
  url: https://artifacts.apis.io/onomark-com/skills/onomark-com-vat-validation-at-checkout.md
slug: onomark-com
tags:
- Trademarks
- Brand Protection
- VAT Validation
- IBAN Validation
- Email Verification
- Name Check
- VIES
- Europe
website: https://onomark.com/
---
