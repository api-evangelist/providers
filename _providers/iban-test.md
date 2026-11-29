---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.1
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: ToadTec Agentic Access
  operation_count: 16
  slug: iban-test-agentic-access
  summary_line: 16 operations · 2 acting
api_count: 1
apis:
- description: IBAN Validation API provides endpoints to validate IBAN numbers, retrieve bank details, and generate test IBANs.
  name: IBAN Validation API
  slug: iban-validation-api
- baseURL: https://www.iban-test.eu/api/
  baseurl_source: declared
  description: The Bank Account API from ToadTec — 1 operation(s) for bank account.
  name: ToadTec Bank Account API
  slug: iban-test-bank-account-api
- baseURL: https://www.iban-test.eu/api/
  baseurl_source: declared
  description: The Bic API from ToadTec — 1 operation(s) for bic.
  name: ToadTec Bic API
  slug: iban-test-bic-api
- baseURL: https://www.iban-test.eu/api/
  baseurl_source: declared
  description: Generate IBANs from bank account data.
  name: ToadTec Generation API
  slug: iban-test-generation-api
- baseURL: https://www.iban-test.eu/api/
  baseurl_source: declared
  description: The Iban API from ToadTec — 6 operation(s) for iban.
  name: ToadTec Iban API
  slug: iban-test-iban-api
- baseURL: https://www.iban-test.eu/api/
  baseurl_source: declared
  description: Validate IBANs, BICs and bank account data.
  name: ToadTec Validation API
  slug: iban-test-validation-api
artifact_total: 20
common:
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
- group: company
  title: ''
  type: Website
  url: https://iban-test.eu/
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
  url: https://www.iban-test.eu/Registration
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
coverage:
  checked: '2026-10-18'
  detail: The provider's documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract could be found after probing common spec locations.
  evidence:
  - status: 404
    url: https://iban-test.eu/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-17'
description: ToadTec provides a free IBAN validation service and API, allowing developers to verify IBAN formats, check digits, and retrieve bank details for over 115 formats across 40 countries. The platform offers both online checking and API access with 10 free requests daily, plus paid plans for higher volume. Features include IBAN generation, bank directory lookup, and integration guides for various programming environments.
image: https://www.iban-test.eu/media/cache/ibanTest/6a325c12ebe869_11416744-iban-test-social-sharing-en.png
json_schemas:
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
- description: Remote MCP server at www.iban-test.eu.
  name: ToadTec MCP Server
  slug: iban-test-hosted-mcp-yml
modified: '2026-10-17'
name: ToadTec
nav: Providers
network: true
overview: 'ToadTec publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Bank Account API, Bic API, Generation API, and 3 more. Tagged areas include Company, Finance, Payments, Validation, and IBAN.


  The ToadTec catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ToadTec''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 20 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: ToadTec API Rules
  rule_count: 44
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 3
  slug: iban-test-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 19.5
      score: 17.0
      weight: 0.15
    base: 38.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.01
  coverage:
    artifact_dirs: 26
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.1
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 37.0
    developer_ergonomics: 49.4
    discoverability: 68.3
    operational_transparency: 0.0
  previous_composite: 35.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 33.3
      derived: 4
      marker_coverage: 66.7
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/iban-test/iban-test-2026-11-03T133603.png
security:
- kind: authentication
  name: ToadTec Authentication
  slug: iban-test-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ToadTec Domain Security
  slug: iban-test-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: iban-test-generate-and-validate-iban
  slug: iban-test-generate-and-validate-iban
- name: iban-test-iban-validate-workflow
  slug: iban-test-iban-validate-workflow
slug: iban-test
tags:
- Company
- Finance
- Payments
- Validation
- IBAN
website: https://iban-test.eu/
---
