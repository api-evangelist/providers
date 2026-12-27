---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Guidewire Agentic Access
  operation_count: 15
  slug: guidewire-agentic-access
  summary_line: 15 operations · 5 acting
api_count: 2
apis:
- description: The Guidewire BillingCenter API provides REST endpoints for payment orchestration, invoice generation, payment plans, disbursements, and collections management for insurance billing operations.
  name: Guidewire BillingCenter API
  slug: guidewire-billingcenter-api
- baseURL: https://{applicationURL}/rest
  baseurl_source: declared
  description: The Guidewire Integration Gateway provides a managed API layer for connecting Guidewire Cloud applications to third-party systems, enabling event-driven integrations and REST API extensions for the Gu
  name: Guidewire Integration Gateway API
  slug: guidewire-integration-gateway-api
- baseURL: https://{applicationURL}/rest
  baseurl_source: declared
  description: Customer account management
  name: Guidewire Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: Find customer accounts
    question: How do I find a customer account by name?
  - id: getAccount
    intent: Get a customer account
    question: What contacts and policies are on a customer account?
  phrasing_ops: 2
  slug: guidewire-accounts-api
- baseURL: https://{applicationURL}/rest
  baseurl_source: declared
  description: Claims lifecycle management
  name: Guidewire Claims API
  phrasing_intents:
  - id: listClaims
    intent: List claims
    question: Which claims are still open?
  - id: getClaim
    intent: Get a claim's details
    question: What coverages and reserves are on a claim?
  phrasing_ops: 2
  slug: guidewire-claims-api
- baseURL: https://{applicationURL}/rest
  baseurl_source: declared
  description: Claim exposure management
  name: Guidewire Exposures API
  phrasing_intents:
  - id: listExposures
    intent: List exposures on a claim
    question: Which coverage lines are being investigated on a claim?
  phrasing_ops: 1
  slug: guidewire-exposures-api
- baseURL: https://{applicationURL}/rest
  baseurl_source: declared
  description: First Notice of Loss intake
  name: Guidewire FNOL API
  phrasing_intents:
  - id: createFnol
    intent: Submit a first notice of loss
    question: How do I start a claim after a loss happens?
  phrasing_ops: 1
  slug: guidewire-fnol-api
- baseURL: https://{applicationURL}/rest
  baseurl_source: declared
  description: Claim payment and reserves
  name: Guidewire Payments API
  phrasing_intents:
  - id: listClaimPayments
    intent: List payments made on a claim
    question: Has my claim been paid yet?
  - id: createClaimPayment
    intent: Pay an exposure on a claim
    question: How do I pay an insured for a claim exposure?
  phrasing_ops: 2
  slug: guidewire-payments-api
- baseURL: https://{applicationURL}/rest
  baseurl_source: declared
  description: Policy lifecycle management
  name: Guidewire Policies API
  phrasing_intents:
  - id: listPolicies
    intent: List policies
    question: Which policies do I have access to?
  - id: getPolicy
    intent: Get a policy's details
    question: What coverages, limits and deductibles does a policy have?
  - id: listPolicyTransactions
    intent: List a policy's transactions
    question: What endorsements, renewals or cancellations have happened on a policy?
  - id: issuePolicy
    intent: Issue a policy from a submission
    question: How do I turn an approved submission into a policy?
  phrasing_ops: 4
  slug: guidewire-policies-api
- baseURL: https://{applicationURL}/rest
  baseurl_source: declared
  description: Policy quoting and rating
  name: Guidewire Quotes API
  phrasing_intents:
  - id: createSubmission
    intent: Start a new policy quote request
    question: How do I request a quote for a new policy from a customer account?
  - id: getSubmission
    intent: Get a policy submission's status and quote
    question: What underwriting decisions and quoted premium does a submission have?
  - id: quoteSubmission
    intent: Request a rated quote for a submission
    question: How do I get a rated premium for a policy submission?
  phrasing_ops: 3
  slug: guidewire-quotes-api
artifact_total: 33
asyncapis:
- description: Guidewire Integration Gateway AsyncAPI specification for event-driven integrations. The gateway publishes webhook events when key policy, claim, and billing lifecycle events occur in Guidewire Cloud a
  name: Guidewire Integration Gateway Events
  slug: guidewire-integration-gateway-asyncapi
collections:
- collection_type: open
  name: Guidewire ClaimCenter Accounts API
  slug: open-guidewire-accounts-api
- collection_type: open
  name: Guidewire ClaimCenter API
  slug: open-guidewire-claimcenter
- collection_type: open
  name: Guidewire ClaimCenter Accounts Claims API
  slug: open-guidewire-claims-api
- collection_type: open
  name: Guidewire ClaimCenter Accounts Exposures API
  slug: open-guidewire-exposures-api
- collection_type: open
  name: Guidewire ClaimCenter Accounts FNOL API
  slug: open-guidewire-fnol-api
- collection_type: open
  name: Guidewire ClaimCenter Accounts Payments API
  slug: open-guidewire-payments-api
- collection_type: open
  name: Guidewire ClaimCenter Accounts Policies API
  slug: open-guidewire-policies-api
- collection_type: open
  name: Guidewire PolicyCenter API
  slug: open-guidewire-policycenter
- collection_type: open
  name: Guidewire ClaimCenter Accounts Quotes API
  slug: open-guidewire-quotes-api
common:
- group: other
  href: https://artifacts.apis.io/guidewire/capabilities/guidewire-capability-edges.yml
  title: Guidewire Business Capability Map
  type: CapabilityMap
  url: capabilities/guidewire-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/guidewire/scopes/guidewire-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/guidewire-scopes.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.guidewire.com/sign-in
- group: other
  title: ''
  type: Marketplace
  url: https://marketplace.guidewire.com/
- group: agent
  href: https://artifacts.apis.io/guidewire/agentic-access/guidewire-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/guidewire-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/guidewire/security/guidewire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guidewire-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/guidewire/authentication/guidewire-authentication.yml
  title: ''
  type: Authentication
  url: authentication/guidewire-authentication.yml
- group: design
  href: https://artifacts.apis.io/guidewire/conventions/guidewire-conventions.yml
  title: ''
  type: Conventions
  url: conventions/guidewire-conventions.yml
- group: design
  href: https://artifacts.apis.io/guidewire/conventions/guidewire-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/guidewire-conventions.yml
- group: design
  href: https://artifacts.apis.io/guidewire/lifecycle/guidewire-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/guidewire-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/guidewire/changelog/guidewire-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/guidewire-changelog.yml
- group: design
  href: https://artifacts.apis.io/guidewire/conformance/guidewire-conformance.yml
  title: ''
  type: Conformance
  url: conformance/guidewire-conformance.yml
- group: auth
  href: https://artifacts.apis.io/guidewire/conformance/guidewire-conformance.yml
  title: ''
  type: Compliance
  url: conformance/guidewire-conformance.yml
- group: auth
  href: https://artifacts.apis.io/guidewire/security/guidewire-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/guidewire-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/guidewire/security/guidewire-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/guidewire-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/guidewire/security/guidewire-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/guidewire-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/guidewire/errors/guidewire-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/guidewire-error-codes.yml
- group: build
  href: https://artifacts.apis.io/guidewire/packages/guidewire-packages.yml
  title: ''
  type: Packages
  url: packages/guidewire-packages.yml
- group: agent
  href: https://artifacts.apis.io/guidewire/well-known/guidewire-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/guidewire-well-known.yml
- group: operate
  href: https://artifacts.apis.io/guidewire/rate-limits/guidewire-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/guidewire-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/guidewire/plans/guidewire-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/guidewire-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/guidewire/finops/guidewire-finops.yml
  title: ''
  type: FinOps
  url: finops/guidewire-finops.yml
- group: agent
  href: https://artifacts.apis.io/guidewire/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: Portal
  url: https://www.guidewire.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.guidewire.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.guidewire.com/developers
- group: operate
  title: ''
  type: StatusPage
  url: https://status.guidewire.com/
- group: operate
  title: ''
  type: Support
  url: https://community.guidewire.com/
- group: company
  title: ''
  type: Blog
  url: https://www.guidewire.com/resources/blog
- group: company
  title: ''
  type: Website
  url: https://www.guidewire.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.guidewire.com/cloud/cc/202607/apiref/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.guidewire.com/developers/apis
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.guidewire.com/legal-notices
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.guidewire.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.guidewire.com/sign-in
- group: build
  title: ''
  type: Developer Tools
  url: https://marketplace.guidewire.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/guidewire-oss
- group: docs
  href: https://artifacts.apis.io/guidewire/openapi/_original/guidewire-policycenter-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/guidewire-policycenter-openapi.yml
- group: docs
  href: https://artifacts.apis.io/guidewire/openapi/_original/guidewire-claimcenter-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/guidewire-claimcenter-openapi.yml
- group: docs
  href: https://artifacts.apis.io/guidewire/json-schema/guidewire-policy-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/guidewire-policy-schema.json
- group: design
  href: https://artifacts.apis.io/guidewire/json-ld/guidewire-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/guidewire-context.jsonld
- group: docs
  href: https://artifacts.apis.io/guidewire/asyncapi/guidewire-integration-gateway-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/guidewire-integration-gateway-asyncapi.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/guidewire-software
- group: agent
  href: https://artifacts.apis.io/guidewire/llms/guidewire-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/guidewire-llms.txt
- group: commercial
  href: https://artifacts.apis.io/guidewire/terms/guidewire-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/guidewire-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/guidewire/privacy/guidewire-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/guidewire-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/guidewire/compliance/guidewire-compliance.yml
  title: ''
  type: Attestations
  url: compliance/guidewire-compliance.yml
- group: other
  href: https://artifacts.apis.io/guidewire/eligibility/guidewire-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/guidewire-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/guidewire/data-license/guidewire-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/guidewire-data-license.yml
created: '2026-05-01'
description: Guidewire provides the insurance industry's leading platform including PolicyCenter, ClaimCenter, and BillingCenter. REST APIs enable policy lifecycle management, claims processing, payment orchestration, and underwriting workflows for P&C insurance carriers on the Guidewire Cloud platform.
finops:
- has_sources: true
  method: derived
  name: Guidewire Finops
  primary_unit: ''
  service_category: ''
  slug: guidewire-finops
  template: true
image: screenshots/guidewire-2026-06-20T182433.png
json_schemas:
- name: Guidewire Policy
  property_count: 14
  slug: guidewire-policy
jsonld:
- class_count: 11
  name: Guidewire Context
  property_count: 17
  slug: guidewire-context
layout: provider
modified: '2026-09-12'
name: Guidewire
nav: Providers
network: true
overview: 'Guidewire publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Integration Gateway API, Accounts API, Claims API, and 6 more. Tagged areas include Insurance, Policy, Claims, Billing, and Property and Casualty.


  The Guidewire catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Guidewire''s developer surface includes signup flow, authentication, changelog, developer portal, documentation, getting-started guide, support, and 42 more developer resources.'
plans:
- name: Guidewire Plans Pricing
  plan_count: 1
  slug: guidewire-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: Guidewire Rate Limits
  slug: guidewire-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Guidewire — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: guidewire-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Guidewire — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: guidewire-jsonschema-spectral-rules
score:
  band: strong
  composite: 63.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.85
      facet: regulatory
      mean: 16.6
      score: 42.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.34
  coverage:
    artifact_dirs: 40
    catalog_earned: 68.5
    catalog_earned_first_party: 16.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 65.8
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 63.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 42.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/guidewire/guidewire-2026-06-20T182433.png
security:
- kind: authentication
  name: Guidewire Authentication
  slug: guidewire-authentication
  summary_line: http-basic/bearer-jwt · 2 schemes
- kind: domain-security
  name: Guidewire Domain Security
  slug: guidewire-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Guidewire Vulnerability Disclosure
  slug: guidewire-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Guidewire Trust Center
  slug: guidewire-trust-center
  summary_line: SOC 1 Type 2, SOC 2 Type 2, ISO/IEC 27001, ISO/IEC 27701, PCI DSS
skill_count: 2
skills:
- name: guidewire-fnol-claim-intake
  slug: guidewire-fnol-claim-intake
  url: https://artifacts.apis.io/guidewire/skills/guidewire-fnol-claim-intake.md
- name: guidewire-safe-writes
  slug: guidewire-safe-writes
  url: https://artifacts.apis.io/guidewire/skills/guidewire-safe-writes.md
slug: guidewire
tags:
- Insurance
- Policy
- Claims
- Billing
- Property and Casualty
website: https://www.guidewire.com/
---
