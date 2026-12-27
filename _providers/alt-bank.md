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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Alt Bank Agentic Access
  operation_count: 1
  slug: alt-bank-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 2
apis:
- description: Real-time consumer credit underwriting / risk-assessment API. Partners POST an underwriting request for a credit-card applicant and receive a Guard Score, risk band and credit-limit decision. The call
  name: GUARD API
  slug: guard-api
- description: Credit-card module integration API (private, partner B2B) for issuing and managing alt.bank white-label credit cards.
  name: CC Integration API
  slug: cc-integration-api
- description: Identity verification / KYC SDK and API for onboarding and verifying applicants as part of the alt.bank credit and card flows.
  name: SDK KYC API
  slug: sdk-kyc-api
- baseURL: https://guard.altbank.ai
  baseurl_source: declared
  description: Credit underwriting and risk scoring for partner card issuance.
  name: Alt Bank Underwriting API
  slug: alt-bank-underwriting-api
artifact_total: 16
asyncapis:
- description: ''
  name: Alt Bank Guard Webhooks
  slug: alt-bank-guard-webhooks
collections:
- collection_type: open
  name: alt.bank GUARD Underwriting API
  slug: open-alt-bank-underwriting-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.novutech.com.br
- group: agent
  href: https://artifacts.apis.io/alt-bank/agentic-access/alt-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alt-bank-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/alt-bank/rules/alt-bank-rules.yml
  title: ''
  type: Spectral
  url: rules/alt-bank-rules.yml
- group: design
  href: https://artifacts.apis.io/alt-bank/json-ld/alt-bank-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alt-bank-context.jsonld
- group: design
  href: https://artifacts.apis.io/alt-bank/vocabulary/alt-bank-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alt-bank-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/alt-bank/data-model/alt-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alt-bank-data-model.yml
- group: design
  href: https://artifacts.apis.io/alt-bank/errors/alt-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alt-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alt-bank/conformance/alt-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alt-bank-conformance.yml
- group: other
  href: https://artifacts.apis.io/alt-bank/hosts/alt-bank-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alt-bank-hosts.yml
- group: other
  href: https://artifacts.apis.io/alt-bank/vendors/alt-bank-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alt-bank-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.novutech.com.br/privacidade.html
- group: other
  href: https://artifacts.apis.io/alt-bank/capabilities/alt-bank-capability-edges.yml
  title: Alt Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/alt-bank-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/alt-bank/security/alt-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alt-bank-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.altbank.ai
- group: docs
  title: ''
  type: Documentation
  url: https://developers.altbank.ai/docs/guard-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.altbank.ai/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.altbank.ai/docs/guard
- group: operate
  title: ''
  type: Support
  url: https://altbank.ai/en/contact-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alt-bank
- group: auth
  href: https://artifacts.apis.io/alt-bank/authentication/alt-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alt-bank-authentication.yml
- group: design
  href: https://artifacts.apis.io/alt-bank/conventions/alt-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alt-bank-conventions.yml
- group: start
  href: https://artifacts.apis.io/alt-bank/sandbox/alt-bank-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/alt-bank-sandbox.yml
- group: design
  href: https://artifacts.apis.io/alt-bank/asyncapi/alt-bank-guard-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/alt-bank-guard-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/alt-bank/mcp/alt-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/alt-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/alt-bank/well-known/alt-bank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alt-bank-well-known.yml
- group: agent
  href: https://artifacts.apis.io/alt-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
coverage:
  checked: '2026-12-16'
  detail: Developer docs at https://developers.altbank.ai/docs/getting-started return HTML with no accessible OpenAPI spec.
  evidence:
  - status: 200
    url: https://developers.altbank.ai/docs/getting-started
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Alt Bank, operating under the brand NovüTech, is a Brazilian fintech that provides a fully integrated, turnkey credit‑card and consumer‑credit platform for partners. It enables businesses to launch prepaid and postpaid cards without becoming a financial institution, offering white‑label credit cards, Visa BIN sponsorship, KYC, anti‑fraud, dispute management and Pix/Boleto payment processing. Its flagship product, GUARD, is a machine‑learning underwriting engine that delivers real‑time credit scores, risk bands and credit‑limit decisions via a documented HTTPS API secured with per‑partner tokens and IP allow‑listing. Backed by Anthemis, Union Square Ventures, Repeat Ventures and SquareOne Capital, Alt Bank aims to promote financial inclusion for under‑banked consumers in Brazil.
image: https://altbank.ai/wp-content/uploads/2020/08/cropped-alt.bank-logo-square-300x300.png
json_schemas:
- name: UnderwritingAck
  property_count: 0
  slug: alt-bank-underwriting-ack
- name: UnderwritingRequestDTO
  property_count: 4
  slug: alt-bank-underwriting-request-dto
- name: UnderwritingRequest
  property_count: 1
  slug: alt-bank-underwriting-request
jsonld:
- class_count: 1
  name: Alt Bank Context
  property_count: 1
  slug: alt-bank-context
layout: provider
modified: '2026-08-08'
name: Alt Bank
nav: Providers
network: true
overview: 'Alt Bank publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Underwriting API, and 3 more. Tagged areas include Company, Fintech, Banking, Credit, and Underwriting.


  The Alt Bank catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Alt Bank''s developer surface includes documentation, getting-started guide, API reference, support, authentication, sandbox, and 20 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Alt Bank API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: alt-bank-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 19.5
      score: 12.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.15
  coverage:
    artifact_dirs: 29
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 70.0
    developer_ergonomics: 13.4
    discoverability: 64.3
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 30.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/alt-bank/alt-bank-2026-07-25T195815.png
security:
- kind: authentication
  name: Alt Bank Authentication
  slug: alt-bank-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Alt Bank Domain Security
  slug: alt-bank-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 2
skills:
- name: submit-a-guard-credit-card-underwriting
  slug: alt-bank-submit-underwriting
  url: https://artifacts.apis.io/alt-bank/skills/alt-bank-submit-underwriting.md
- name: underwriting
  slug: alt-bank-underwriting
  url: https://artifacts.apis.io/alt-bank/skills/alt-bank-underwriting.md
slug: alt-bank
tags:
- Company
- Fintech
- Banking
- Credit
- Underwriting
- Credit Cards
- Payments
- KYC
- Risk Management
- Brazil
- Financial Inclusion
- Banking as a Service
website: https://www.novutech.com.br
---
