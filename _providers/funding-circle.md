---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 29.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.fundingcircle.co.uk/v1
  baseurl_source: declared
  description: Retrieve credit decisions
  name: Funding Circle Decisions API
  slug: funding-circle-decisions-api
- baseURL: https://api.fundingcircle.co.uk/v1
  baseurl_source: declared
  description: Upload supporting documents
  name: Funding Circle Documents API
  slug: funding-circle-documents-api
- baseURL: https://api.fundingcircle.co.uk/v1
  baseurl_source: declared
  description: Create and manage business loan applications
  name: Funding Circle Loan Applications API
  slug: funding-circle-loan-applications-api
artifact_total: 11
asyncapis:
- description: ''
  name: Funding Circle Webhooks
  slug: funding-circle-webhooks
collections:
- collection_type: open
  name: Funding Circle Introducer Decisions API
  slug: open-funding-circle-decisions-api
- collection_type: open
  name: Funding Circle Introducer Decisions Documents API
  slug: open-funding-circle-documents-api
- collection_type: open
  name: Funding Circle Introducer Decisions Loan Applications API
  slug: open-funding-circle-loan-applications-api
common:
- group: company
  title: ''
  type: Website
  url: http://www.fundingcircle.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.fundingcircle.com/uk/partners/developer/api-doc/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fundingcircle.com/uk/partners/developer/api-doc/
- group: docs
  title: ''
  type: APIReference
  url: https://www.fundingcircle.com/uk/partners/developer/api-doc/
- group: operate
  title: ''
  type: Support
  url: https://www.fundingcircle.com/uk/support/
- group: start
  title: ''
  type: Login
  url: https://www.fundingcircle.com/uk/auth/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fundingcircle.com/uk/legal/platform-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fundingcircle.com/uk/legal/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FundingCircle
- group: auth
  href: https://artifacts.apis.io/funding-circle/authentication/funding-circle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/funding-circle-authentication.yml
- group: design
  href: https://artifacts.apis.io/funding-circle/errors/funding-circle-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/funding-circle-problem-types.yml
- group: design
  href: https://artifacts.apis.io/funding-circle/conventions/funding-circle-conventions.yml
  title: ''
  type: Conventions
  url: conventions/funding-circle-conventions.yml
- group: start
  href: https://artifacts.apis.io/funding-circle/sandbox/funding-circle-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/funding-circle-sandbox.yml
- group: design
  href: https://artifacts.apis.io/funding-circle/lifecycle/funding-circle-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/funding-circle-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/funding-circle/asyncapi/funding-circle-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/funding-circle-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/funding-circle/mcp/funding-circle-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/funding-circle-mcp.yml
- group: design
  href: https://artifacts.apis.io/funding-circle/conformance/funding-circle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/funding-circle-conformance.yml
- group: design
  href: https://artifacts.apis.io/funding-circle/data-model/funding-circle-data-model.yml
  title: ''
  type: DataModel
  url: data-model/funding-circle-data-model.yml
- group: agent
  href: https://artifacts.apis.io/funding-circle/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/funding-circle/llms/funding-circle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/funding-circle-llms.txt
- group: other
  href: https://artifacts.apis.io/funding-circle/overlays/funding-circle-introducer-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/funding-circle-introducer-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/funding-circle/security/funding-circle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/funding-circle-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/funding-circle/terms/funding-circle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/funding-circle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/funding-circle/privacy/funding-circle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/funding-circle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/funding-circle/eligibility/funding-circle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/funding-circle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/funding-circle/ai-preferences/funding-circle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/funding-circle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/funding-circle/data-license/funding-circle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/funding-circle-data-license.yml
created: '2026-07-17'
description: 'Funding Circle is a UK small-business lending marketplace providing term business loans, the FlexiPay revolving line of credit, a cashback business credit card, government-backed Growth Guarantee Scheme loans, and asset finance. For partners and brokers it publishes the Funding Circle Introducer API, which lets platforms submit and manage business loan applications programmatically: create term or FlexiPay applications, poll application status, retrieve credit decisions, and upload supporting documents. The API uses OAuth 2.0 client-credentials authentication, RFC 7807 problem-detail errors, callback-URL webhooks, and a sandbox environment with documented test values.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/funding-circle.png
layout: provider
modified: '2026-07-19'
name: Funding Circle
nav: Providers
network: true
overview: 'Funding Circle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Decisions API, Documents API, and Loan Applications API. Tagged areas include Company, Consumer, Lending, Small Business, and Fintech.


  The Funding Circle catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Funding Circle''s developer surface includes documentation, API reference, support, authentication, sandbox, and 22 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Funding Circle API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: funding-circle-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.3
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 22.1
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 34.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/funding-circle/funding-circle-2026-08-17T123438.png
security:
- kind: authentication
  name: Funding Circle Authentication
  slug: funding-circle-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Funding Circle Domain Security
  slug: funding-circle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Submit and track a Funding Circle loan application
  slug: funding-circle-submit-loan-application
  url: https://artifacts.apis.io/funding-circle/skills/funding-circle-submit-loan-application.md
slug: funding-circle
tags:
- Company
- Consumer
- Lending
- Small Business
- Fintech
- Loans
- Financial Services
- Payments
website: http://www.fundingcircle.com
---
