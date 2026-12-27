---
access_model:
  confidence: high
  label: Paid (free tier) · Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: true
  source:
  - https://ibanforge.com/pricing
  - https://api.ibanforge.com/v1/demo
  - https://api.ibanforge.com/mcp
  - https://api.ibanforge.com/v1/credits/bundles
  - https://api.ibanforge.com/.well-known/rate-limits.yml
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: IBANforge Agentic Access
  operation_count: 42
  slug: ibanforge-agentic-access
  summary_line: 42 operations · 17 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.ibanforge.com
  baseurl_source: declared
  description: API key management — mint a key with or without an email address, claim it, rotate it, check its usage
  name: IBANforge API Keys API
  phrasing_intents:
  - id: generateApiKey
    intent: Generate a free API key
    question: Can I get an API key with no email and no card?
  - id: openDeviceGrant
    intent: Start a device authorization request for a key
    question: How can an agent get an API key approved by a human without handling their email?
  - id: collectDeviceGrantKey
    intent: Collect the key after device approval
    question: How often should an agent poll for the key after asking a human to approve it?
  - id: lookupDeviceGrant
    intent: Look up a pending device request by its code
    question: What does a pending device request show before I approve it?
  - id: approveDeviceGrant
    intent: Approve a device request and issue the key
    question: Can I approve an agent's key request and raise it to 200 requests a month by verifying my mailbox?
  - id: denyDeviceGrant
    intent: Refuse a device key request
    question: What should I do with a device approval request that is not mine?
  - id: getApiKeyUsage
    intent: Check this month's usage of an API key
    question: How many requests do I have left on my API key this month?
  - id: getApiKeyReport
    intent: Read the activity report of the presented key
    question: Which endpoints has my API key called, and what failed?
  phrasing_ops: 13
  slug: ibanforge-api-keys-api
- baseURL: https://api.ibanforge.com
  baseurl_source: declared
  description: BIC/SWIFT reference lookup with source provenance where available. Access with a reusable API key or x402; finding an institution does not confirm an account or its holder.
  name: IBANforge BIC API
  phrasing_intents:
  - id: lookupBIC
    intent: Look up a bank by BIC/SWIFT code
    question: Which bank does a given SWIFT code belong to?
  phrasing_ops: 1
  slug: ibanforge-bic-api
- baseURL: https://api.ibanforge.com
  baseurl_source: declared
  description: 'Bank-level screening and reference checks: IBAN validation, sanctions, SEPA and VoP register information, and risk indicators. Access with a reusable API key or x402. These results are not account-hol'
  name: IBANforge Compliance API
  phrasing_intents:
  - id: complianceCheck
    intent: Run a pre-payment compliance check on an IBAN
    question: Is the bank behind this IBAN on an OFAC, EU or UN sanctions list?
  phrasing_ops: 1
  slug: ibanforge-compliance-api
- baseURL: https://api.ibanforge.com
  baseurl_source: declared
  conformant_ops: 1
  description: Prepaid credit bundles for reusable API keys, with card checkout and USDC (x402) purchase options. Keep the same key for top-ups; batch validation debits one credit per IBAN. See each operation for it
  name: IBANforge Credits API
  phrasing_intents:
  - id: getCreditBalance
    intent: Check the prepaid credit balance of a key
    question: How many prepaid credits are left on my key?
  - id: listCreditBundles
    intent: List prepaid credit bundles and prices
    question: What prepaid credit bundles are available and what do they cost?
  - id: buyCreditBundle
    intent: Buy a prepaid credit bundle with USDC
    question: Can I pay with USDC on Base to add credits to the key I already have?
  phrasing_ops: 3
  slug: ibanforge-credits-api
- baseURL: https://api.ibanforge.com
  baseurl_source: declared
  conformant_ops: 6
  description: Free endpoints — no payment required
  name: IBANforge Free API
  phrasing_intents:
  - id: formatCheckIBAN
    intent: Check an IBAN's format and checksum for free
    question: Is there a free way to check an IBAN's mod-97 checksum and length?
  - id: checkSwissQrBill
    intent: Check a Swiss QR-bill payload
    question: Does my Swiss QR-bill still use a combined (type K) address?
  - id: checkPostalAddress
    intent: Check a postal address against ISO 20022 rules
    question: Is my structured postal address ready for the November 2026 ISO 20022 deadline?
  - id: validatePaymentReference
    intent: Validate a structured payment reference
    question: Is this RF creditor reference checksum correct?
  - id: validatePaymentReferencePost
    intent: Validate a payment reference sent as JSON
    question: Can I send a payment reference in a JSON body instead of the query string?
  - id: listIBANStructures
    intent: List all supported IBAN countries
    question: Which countries use IBANs, and how long is each one?
  - id: getIBANStructure
    intent: Get the IBAN format template for a country
    question: Where does the bank code sit inside a country's IBAN?
  - id: submitFeedback
    intent: Report wrong data or claim an x402 refund
    question: How do I report a wrong or stale BIC answer?
  phrasing_ops: 12
  slug: ibanforge-free-api
- baseURL: https://api.ibanforge.com
  baseurl_source: declared
  description: IBAN validation and bank references. A limited keyless trial is available on POST /v1/iban/validate only; reusable API keys or x402 provide the access documented for each operation. Validation does no
  name: IBANforge IBAN API
  phrasing_intents:
  - id: validateIBAN
    intent: Validate a single IBAN
    question: Is this IBAN valid, and which bank and BIC does it map to?
  - id: batchValidateIBAN
    intent: Validate up to 100 IBANs at once
    question: Can I validate a whole list of IBANs in one request?
  phrasing_ops: 2
  slug: ibanforge-iban-api
- baseURL: https://api.ibanforge.com
  baseurl_source: declared
  description: Model Context Protocol endpoint for AI agents (Streamable HTTP)
  name: IBANforge MCP API
  phrasing_intents:
  - id: mcpStreamableHttp
    intent: Call IBANforge tools over MCP
    question: Can an AI agent validate IBANs through an MCP server?
  phrasing_ops: 1
  slug: ibanforge-mcp-api
- baseURL: https://api.ibanforge.com
  baseurl_source: declared
  description: Swiss BC-Nummer / IID clearing reference lookup, including QR-IID allocation and institution-level payment-service participation. Access with a reusable API key or x402; no account or account-holder v
  name: IBANforge Swiss Clearing API
  phrasing_intents:
  - id: lookupChClearing
    intent: Look up a Swiss bank by clearing number
    question: Which Swiss bank has a given BC-Nummer?
  phrasing_ops: 1
  slug: ibanforge-swiss-clearing-api
- baseURL: https://api.ibanforge.com
  baseurl_source: declared
  description: 'The account page, https://ibanforge.com/account, for a person in a browser: a 6-digit code mailed to the address of the keys, then a read-only session cookie that shows every key of that address. Rota'
  name: IBANforge Account API
  phrasing_intents:
  - id: requestAccountSignInCode
    intent: Email a sign-in code for the account page
    question: How do I sign in to the IBANforge account page without a password?
  - id: openAccountSession
    intent: Exchange a sign-in code for an account session
    question: What happens after I enter the 6-digit code I received by email?
  - id: getAccountOverview
    intent: List every active key of the signed-in address
    question: Which API keys are attached to the email I signed in with?
  - id: getAccountKeyReport
    intent: Read the activity report of one account key
    question: Can I see the traffic and errors of one of my keys from the account page, by its prefix?
  - id: closeAccountSession
    intent: Sign out of the account page
    question: How do I log out of the IBANforge account page?
  phrasing_ops: 5
  slug: ibanforge-account-api
artifact_total: 45
collections:
- collection_type: open
  name: Ibanforge API Keys API
  slug: open-ibanforge-api-keys-api
- collection_type: open
  name: Ibanforge BIC API
  slug: open-ibanforge-bic-api
- collection_type: open
  name: Ibanforge Compliance API
  slug: open-ibanforge-compliance-api
- collection_type: open
  name: Ibanforge Credits API
  slug: open-ibanforge-credits-api
- collection_type: open
  name: Ibanforge Free API
  slug: open-ibanforge-free-api
- collection_type: open
  name: Ibanforge IBAN API
  slug: open-ibanforge-iban-api
- collection_type: open
  name: Ibanforge MCP API
  slug: open-ibanforge-mcp-api
- collection_type: open
  name: Ibanforge Swiss Clearing API
  slug: open-ibanforge-swiss-clearing-api
common:
- group: commercial
  href: https://artifacts.apis.io/ibanforge/finops/ibanforge-finops.yml
  title: ''
  type: FinOps
  url: finops/ibanforge-finops.yml
- group: auth
  href: https://artifacts.apis.io/ibanforge/security/ibanforge-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ibanforge-trust-center.yml
- group: design
  href: https://artifacts.apis.io/ibanforge/rules/ibanforge-ibanforge-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ibanforge-ibanforge-spectral-rules.yml
- group: build
  href: https://artifacts.apis.io/ibanforge/integrations/ibanforge-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ibanforge-integration-edges.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://ibanforge.com/trust
- group: other
  href: https://artifacts.apis.io/ibanforge/overlays/ibanforge-account-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ibanforge-account-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/ibanforge/well-known/ibanforge-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ibanforge-security.txt
- group: auth
  href: https://artifacts.apis.io/ibanforge/well-known/ibanforge-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ibanforge-api-security.txt
- group: agent
  href: https://artifacts.apis.io/ibanforge/well-known/ibanforge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ibanforge-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ibanforge/agentic-access/ibanforge-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ibanforge-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ibanforge/rate-limits/ibanforge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ibanforge-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ibanforge/plans/ibanforge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ibanforge-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ibanforge/rules/ibanforge-rules.yml
  title: ''
  type: Spectral
  url: rules/ibanforge-rules.yml
- group: design
  href: https://artifacts.apis.io/ibanforge/json-ld/ibanforge-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ibanforge-context.jsonld
- group: design
  href: https://artifacts.apis.io/ibanforge/vocabulary/ibanforge-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ibanforge-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ibanforge/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ibanforge/data-model/ibanforge-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ibanforge-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ibanforge/changelog/ibanforge-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ibanforge-changelog.yml
- group: design
  href: https://artifacts.apis.io/ibanforge/conventions/ibanforge-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ibanforge-conventions.yml
- group: design
  href: https://artifacts.apis.io/ibanforge/conventions/ibanforge-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ibanforge-conventions.yml
- group: start
  href: https://artifacts.apis.io/ibanforge/sandbox/ibanforge-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ibanforge-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/ibanforge/security/ibanforge-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ibanforge-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://github.com/cammac-creator/ibanforge/blob/main/CHANGELOG.md
- group: design
  href: https://artifacts.apis.io/ibanforge/lifecycle/ibanforge-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ibanforge-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ibanforge/errors/ibanforge-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ibanforge-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ibanforge/conformance/ibanforge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ibanforge-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ibanforge/llms/ibanforge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ibanforge-llms.txt
- group: build
  href: https://artifacts.apis.io/ibanforge/mcp/ibanforge-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ibanforge-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/ibanforge/hosts/ibanforge-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ibanforge-hosts.yml
- group: build
  href: https://artifacts.apis.io/ibanforge/packages/ibanforge-packages.yml
  title: ''
  type: Packages
  url: packages/ibanforge-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://ibanforge.com/playground
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@ibanforge/sdk
- group: auth
  href: https://artifacts.apis.io/ibanforge/authentication/ibanforge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ibanforge-authentication.yml
- group: other
  href: https://artifacts.apis.io/ibanforge/capabilities/ibanforge-capability-edges.yml
  title: IBANforge Business Capability Map
  type: CapabilityMap
  url: capabilities/ibanforge-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/ibanforge/security/ibanforge-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ibanforge-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ibanforge/security/ibanforge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ibanforge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ibanforge.com
- group: docs
  title: ''
  type: Documentation
  url: https://ibanforge.com/docs
- group: agent
  href: https://artifacts.apis.io/ibanforge/mcp/ibanforge-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ibanforge-mcp.yml
- group: other
  href: https://artifacts.apis.io/ibanforge/a2a/ibanforge-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ibanforge-a2a.yml
- group: other
  href: https://artifacts.apis.io/ibanforge/well-known/ibanforge-well-known.yml
  title: ''
  type: APICatalog
  url: well-known/ibanforge-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ibanforge/llms/ibanforge-llms.txt
  title: ''
  type: LlmsText
  url: llms/ibanforge-llms.txt
- group: auth
  title: ''
  type: SecurityTxt
  url: https://api.ibanforge.com/.well-known/security.txt
- group: operate
  title: ''
  type: StatusPage
  url: https://ibanforge.com/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ibanforge.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ibanforge.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://ibanforge.com/pricing
- group: commercial
  title: Plans (machine-readable)
  type: Pricing
  url: https://api.ibanforge.com/plans.yml
- group: other
  title: ''
  type: x402
  url: https://api.ibanforge.com/.well-known/x402
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Blog
  url: https://ibanforge.com/blog
- group: operate
  title: ''
  type: Support
  url: mailto:support@ibanforge.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://ibanforge.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cammac-creator/ibanforge
- group: build
  title: ''
  type: Postman
  url: https://ibanforge.com/ibanforge-postman.json
- group: docs
  title: ''
  type: APIReference
  url: https://ibanforge.com/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://ibanforge.com/docs/onboarding
- group: start
  title: ''
  type: Login
  url: https://ibanforge.com/account
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://ibanforge.com/legal/sla
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/cammac-creator/ibanforge/blob/ae22f27867ae94f251a5531f50a86c969e987500/.spectral.yaml
- group: commercial
  href: https://artifacts.apis.io/ibanforge/terms/ibanforge-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ibanforge-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ibanforge/privacy/ibanforge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ibanforge-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/ibanforge/deprecation/ibanforge-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/ibanforge-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/ibanforge/eligibility/ibanforge-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ibanforge-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ibanforge/data-license/ibanforge-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ibanforge-data-license.yml
created: '2026-05-28'
description: Pre-payout IBAN screening for developers and AI agents from an operator established in Switzerland — IBAN validation across every IBAN country, issuing-bank and BIC identification against national bank registers, Swiss clearing including QR-IID, bank-level sanctions screening, SEPA and Verification of Payee reachability, Swiss QR-bill and payment-reference checks, and risk scoring. It serves reference data about banks and holds no accounts. The API runs on Railway in the EU (Amsterdam) and the website on Infomaniak in Switzerland; access is keyless trial, free key, credit packs, Pro subscription or per-call x402 in USDC on Base.
finops:
- has_sources: true
  method: derived
  name: IBANforge Finops
  primary_unit: credit
  service_category: ''
  slug: ibanforge-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ibanforge.png
json_schemas:
- name: AccountOverview
  property_count: 7
  slug: ibanforge-account-overview
- name: BicComplianceResponse
  property_count: 10
  slug: ibanforge-bic-compliance-response
- name: BICLookupResult
  property_count: 26
  slug: ibanforge-biclookup-result
- name: ChClearingResult
  property_count: 14
  slug: ibanforge-ch-clearing-result
- name: ComplianceResult
  property_count: 6
  slug: ibanforge-compliance-result
- name: HealthResponse
  property_count: 8
  slug: ibanforge-health-response
- name: IBANFormatResult
  property_count: 9
  slug: ibanforge-ibanformat-result
- name: IBANValidationResult
  property_count: 26
  slug: ibanforge-ibanvalidation-result
- name: PaymentReferenceResult
  property_count: 10
  slug: ibanforge-payment-reference-result
- name: StatsOverview
  property_count: 7
  slug: ibanforge-stats-overview
jsonld:
- class_count: 13
  name: Ibanforge Context
  property_count: 104
  slug: ibanforge-context
layout: provider
mcp_servers:
- description: 'IBANforge operates an official remote MCP server over Streamable HTTP at https://api.ibanforge.com/mcp, plus a stdio server published to npm as `ibanforge-mcp`. The server card states: "No key at all:'
  name: IBANforge MCP Server
  slug: ibanforge
modified: '2026-12-05'
name: IBANforge
nav: Providers
network: true
overview: 'IBANforge publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including API Keys API, BIC API, Compliance API, and 6 more. Tagged areas include Finance, Compliance, MCP, A2A, and IBAN Validation.


  The IBANforge catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  IBANforge''s developer surface includes changelog, sandbox, authentication, documentation, pricing, engineering blog, support, and 58 more developer resources.'
plans:
- name: IBANforge Plans Pricing
  plan_count: 6
  slug: ibanforge-plans-pricing
- name: IBANforge Price Estimates
  plan_count: 0
  slug: ibanforge-price-estimates
random_paper: 21
rate_limits:
- limit_count: 6
  name: IBANforge Rate Limits
  slug: ibanforge-rate-limits
rules:
- authorship: provider
  effective_rule_count: 44
  extends:
  - spectral:oas
  name: IBANforge — ibanforge rules
  rule_count: 3
  severity_counts:
    error: 9
    hint: 0
    info: 0
    warn: 0
  slug: ibanforge-ibanforge-spectral-rules
- authorship: unmarked
  effective_rule_count: 44
  extends:
  - spectral:oas
  name: IBANforge — provider spectral rules
  rule_count: 3
  severity_counts:
    error: 9
    hint: 0
    info: 0
    warn: 0
  slug: ibanforge-provider-spectral
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: IBANforge API Rules
  rule_count: 67
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 5
  slug: ibanforge-rules
score:
  band: exemplar
  composite: 78.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 15.1
      score: 38.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 75.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.53
  coverage:
    artifact_dirs: 47
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 35.6
    contract_quality: 79.8
    developer_ergonomics: 66.9
    discoverability: 91.7
    operational_transparency: 88.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 78.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 88.9
      total: 9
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
    score: 38.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ibanforge/ibanforge-2026-06-20T183111.png
security:
- kind: authentication
  name: IBANforge Authentication
  slug: ibanforge-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: IBANforge Domain Security
  slug: ibanforge-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: IBANforge Vulnerability Disclosure
  slug: ibanforge-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: IBANforge Trust Center
  slug: ibanforge-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: clean-iban-list
  slug: ibanforge-clean-iban-list
  url: https://artifacts.apis.io/ibanforge/skills/ibanforge-clean-iban-list.md
- name: get-a-free-key
  slug: ibanforge-get-a-free-key
  url: https://artifacts.apis.io/ibanforge/skills/ibanforge-get-a-free-key.md
- name: resolve-bank
  slug: ibanforge-resolve-bank
  url: https://artifacts.apis.io/ibanforge/skills/ibanforge-resolve-bank.md
- name: screen-iban-before-payout
  slug: ibanforge-screen-iban-before-payout
  url: https://artifacts.apis.io/ibanforge/skills/ibanforge-screen-iban-before-payout.md
slug: ibanforge
tags:
- Finance
- Compliance
- MCP
- A2A
- IBAN Validation
- BIC
- SEPA
- Sanctions Screening
- Verification of Payee
- Swiss QR-bill
- x402
- Switzerland
website: https://ibanforge.com
---
