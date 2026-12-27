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
  score: 56.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: IBAN-Test Agentic Access
  operation_count: 16
  slug: iban-test-agentic-access
  summary_line: 16 operations · 2 acting
api_count: 1
apis:
- baseURL: https://www.iban-test.eu/api/
  baseurl_source: declared
  description: 'IBAN-Test API v2: validate IBANs, BICs and bank account data, retrieve bank details and SEPA SDD/SCT/SCT Inst participation, and generate IBANs. Authenticated with an API v2 token as a Bearer token.'
  name: IBAN Validation API
  slug: iban-validation-api
artifact_total: 20
common:
- group: operate
  href: https://artifacts.apis.io/iban-test/rate-limits/iban-test-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/iban-test-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/iban-test/plans/iban-test-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/iban-test-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/iban-test/conventions/iban-test-conventions.yml
  title: ''
  type: Conventions
  url: conventions/iban-test-conventions.yml
- group: design
  href: https://artifacts.apis.io/iban-test/errors/iban-test-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/iban-test-error-codes.yml
- group: design
  href: https://artifacts.apis.io/iban-test/errors/iban-test-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/iban-test-problem-types.yml
- group: build
  href: https://artifacts.apis.io/iban-test/mcp/iban-test-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/iban-test-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/iban-test/integrations/iban-test-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/iban-test-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.iban-test.eu/
- group: agent
  href: https://artifacts.apis.io/iban-test/agentic-access/iban-test-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/iban-test-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/iban-test/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/iban-test/mcp/iban-test-hosted-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/iban-test-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/iban-test/mcp/iban-test-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/iban-test-hosted-mcp.yml
- group: design
  href: https://artifacts.apis.io/iban-test/rules/iban-test-rules.yml
  title: ''
  type: Spectral
  url: rules/iban-test-rules.yml
- group: design
  href: https://artifacts.apis.io/iban-test/json-ld/iban-test-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/iban-test-context.jsonld
- group: design
  href: https://artifacts.apis.io/iban-test/vocabulary/iban-test-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/iban-test-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/iban-test/data-model/iban-test-data-model.yml
  title: ''
  type: DataModel
  url: data-model/iban-test-data-model.yml
- group: auth
  href: https://artifacts.apis.io/iban-test/authentication/iban-test-authentication.yml
  title: ''
  type: Authentication
  url: authentication/iban-test-authentication.yml
- group: design
  href: https://artifacts.apis.io/iban-test/conformance/iban-test-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iban-test-conformance.yml
- group: agent
  href: https://artifacts.apis.io/iban-test/well-known/iban-test-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/iban-test-well-known.yml
- group: other
  href: https://artifacts.apis.io/iban-test/hosts/iban-test-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iban-test-hosts.yml
- group: auth
  href: https://artifacts.apis.io/iban-test/security/iban-test-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iban-test-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.iban-test.eu/API-Documentation
- group: docs
  title: ''
  type: APIReference
  url: https://www.iban-test.eu/api/docs/IbanTest/html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.iban-test.eu/guides
- group: operate
  title: ''
  type: Support
  url: https://www.iban-test.eu/Contact
- group: company
  title: ''
  type: Blog
  url: https://www.iban-test.eu/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://www.iban-test.eu/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.iban-test.eu/Registration
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iban-test.eu/Terms-and-Conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iban-test.eu/Privacy-Policy
- group: commercial
  href: https://artifacts.apis.io/iban-test/terms/iban-test-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/iban-test-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/iban-test/privacy/iban-test-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/iban-test-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/iban-test/eligibility/iban-test-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/iban-test-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/iban-test/ai-preferences/iban-test-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/iban-test-ai-preferences.yml
- group: docs
  title: MCP Server
  type: Documentation
  url: https://www.iban-test.eu/MCP-IBAN-API
- group: other
  title: ''
  type: Imprint
  url: https://www.iban-test.eu/Imprint
created: '2026-10-17'
description: IBAN-Test (iban-test.eu), operated by ToadTec UG in Solingen, Germany, is an IBAN checker and validation API. The API v2 validates IBANs (by query, body or path), BICs and national bank account data, returns bank details and independent SEPA Direct Debit Core/B2B, Credit Transfer and Instant Credit Transfer participation results, and generates IBANs from bank account data. Requests authenticate with an API v2 token sent as a Bearer token; a free tier and paid plans are offered.
image: https://www.iban-test.eu/media/cache/ibanTest/6a325c12ebe869_11416744-iban-test-social-sharing-en.png
json_schemas:
- name: ApiResponse
  property_count: 4
  slug: iban-test-api-response
- name: GetApiV2IbanValidateResponse
  property_count: 4
  slug: iban-test-get-api-v2-iban-validate-response
- name: GetV2BankAccountValidateResponse
  property_count: 4
  slug: iban-test-get-v2-bank-account-validate-response
- name: GetV2BicValidateBicResponse
  property_count: 4
  slug: iban-test-get-v2-bic-validate-bic-response
- name: GetV2IbanGenerateResponse
  property_count: 4
  slug: iban-test-get-v2-iban-generate-response
- name: GetV2IbanValidateIbanResponse
  property_count: 4
  slug: iban-test-get-v2-iban-validate-iban-response
- name: GetV2IbanValidateResponse
  property_count: 4
  slug: iban-test-get-v2-iban-validate-response
jsonld:
- class_count: 10
  name: Iban Test Context
  property_count: 8
  slug: iban-test-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.iban-test.eu requiring an API key; 6 tools listed.
  name: IBAN-Test MCP Server
  slug: iban-test-mcp-server
modified: '2026-12-02'
name: IBAN-Test
nav: Providers
network: true
overview: 'IBAN-Test publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: IBAN Validation API. Tagged areas include Company, Finance, Payments, Validation, and IBAN.


  The IBAN-Test catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IBAN-Test''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: IBAN-Test Plans Pricing
  plan_count: 7
  slug: iban-test-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 4
  name: IBAN-Test Rate Limits
  slug: iban-test-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: IBAN-Test API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: iban-test-rules
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    base: 47.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.47
  coverage:
    artifact_dirs: 30
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 42.5
    developer_ergonomics: 48.3
    discoverability: 68.3
    operational_transparency: 28.6
  previous_composite: 47.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 42.9
      derived: 4
      marker_coverage: 57.1
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/iban-test/iban-test-2026-11-03T133603.png
security:
- kind: authentication
  name: IBAN-Test Authentication
  slug: iban-test-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: IBAN-Test Domain Security
  slug: iban-test-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: iban-test-generate-and-validate-iban
  slug: iban-test-generate-and-validate-iban
  url: https://artifacts.apis.io/iban-test/skills/iban-test-generate-and-validate-iban.md
- name: iban-test-generate-iban
  slug: iban-test-generate-iban
  url: https://artifacts.apis.io/iban-test/skills/iban-test-generate-iban.md
- name: iban-test-iban-validate-workflow
  slug: iban-test-iban-validate-workflow
  url: https://artifacts.apis.io/iban-test/skills/iban-test-iban-validate-workflow.md
- name: iban-test-validate-bank-details
  slug: iban-test-validate-bank-details
  url: https://artifacts.apis.io/iban-test/skills/iban-test-validate-bank-details.md
slug: iban-test
tags:
- Company
- Finance
- Payments
- Validation
- IBAN
website: https://www.iban-test.eu/
---
