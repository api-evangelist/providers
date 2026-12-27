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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: ACORD Agentic Access
  operation_count: 10
  slug: acord-agentic-access
  summary_line: 10 operations · 5 acting
api_count: 6
apis:
- description: ACORD XML Standards define data exchange formats for property & casualty, life, annuity, and reinsurance using SOAP/XML protocols. APIs enable claims inquiry, policy administration, and regulatory rep
  name: ACORD XML Standards API
  slug: acord-xml-standards-api
- description: ACORD Global Reinsurance & Large Commercial Data Standards define XML data exchange formats for reinsurance and large commercial lines. APIs support facultative and treaty reinsurance transactions, pl
  name: ACORD Reinsurance & Large Commercial Data Standards API
  slug: acord-reinsurance-standards-api
- baseURL: https://api.insurer-internal.example.com/ngds
  baseurl_source: spec
  description: Claims inquiry, submission, and management
  name: ACORD Claims API
  phrasing_intents:
  - id: listClaims
    intent: List claims
    question: Which claims have been filed on a given policy?
  - id: submitClaim
    intent: Submit a first notice of loss
    question: How do I file a first notice of loss for a claim?
  - id: getClaim
    intent: Get a claim's details
    question: What loss information, reserves and payments are on a claim?
  phrasing_ops: 3
  slug: acord-claims-api
- baseURL: https://api.insurer-internal.example.com/ngds
  baseurl_source: spec
  description: Insured party and contact management
  name: ACORD Party API
  phrasing_intents:
  - id: listParties
    intent: List insureds, claimants and agents
    question: Who are the insureds and claimants registered in the system?
  - id: createParty
    intent: Register a new insured or claimant
    question: How do I register a new insured person or claimant?
  phrasing_ops: 2
  slug: acord-party-api
- baseURL: https://api.insurer-internal.example.com/ngds
  baseurl_source: spec
  description: Policy administration and management
  name: ACORD Policy API
  phrasing_intents:
  - id: listPolicies
    intent: List insurance policies
    question: Which policies are in force for a given insured party?
  - id: createPolicy
    intent: Submit a new insurance policy
    question: How do I submit a new policy for underwriting?
  - id: getPolicy
    intent: Get an insurance policy and its coverages
    question: What coverages are included in a policy?
  - id: updatePolicy
    intent: Endorse or amend an existing policy
    question: How do I change the expiration date of a policy I already issued?
  phrasing_ops: 4
  slug: acord-policy-api
- baseURL: https://api.insurer-internal.example.com/ngds
  baseurl_source: spec
  description: Underwriting and risk assessment
  name: ACORD Underwriting API
  phrasing_intents:
  - id: submitUnderwritingSubmission
    intent: Submit an insurance application for underwriting
    question: How do I submit an insurance application for underwriting review?
  phrasing_ops: 1
  slug: acord-underwriting-api
artifact_total: 87
collections:
- collection_type: open
  name: ACORD Next-Generation Digital Standards (NGDS) Claims API
  slug: open-acord-claims-api
- collection_type: open
  name: ACORD Next-Generation Digital Standards (NGDS) API
  slug: open-acord-ngds
- collection_type: open
  name: ACORD Next-Generation Digital Standards (NGDS) Claims Party API
  slug: open-acord-party-api
- collection_type: open
  name: ACORD Next-Generation Digital Standards (NGDS) Claims Policy API
  slug: open-acord-policy-api
- collection_type: open
  name: ACORD Next-Generation Digital Standards (NGDS) Claims Underwriting API
  slug: open-acord-underwriting-api
common:
- group: design
  href: https://artifacts.apis.io/acord/rules/acord-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/acord-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/acord/rules/acord-rules.yml
  title: ''
  type: Spectral
  url: rules/acord-rules.yml
- group: design
  href: https://artifacts.apis.io/acord/rules/acord-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/acord-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/acord/json-ld/acord-ngds-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/acord-ngds-context.jsonld
- group: design
  href: https://artifacts.apis.io/acord/json-ld/acord-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/acord-context.jsonld
- group: design
  href: https://artifacts.apis.io/acord/vocabulary/acord-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/acord-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/acord/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/acord/data-model/acord-data-model.yml
  title: ''
  type: DataModel
  url: data-model/acord-data-model.yml
- group: design
  href: https://artifacts.apis.io/acord/errors/acord-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/acord-problem-types.yml
- group: other
  href: https://artifacts.apis.io/acord/hosts/acord-hosts.yml
  title: ''
  type: Hosts
  url: hosts/acord-hosts.yml
- group: commercial
  href: https://artifacts.apis.io/acord/finops/acord-finops.yml
  title: ''
  type: FinOps
  url: finops/acord-finops.yml
- group: other
  href: https://artifacts.apis.io/acord/capabilities/acord-capability-edges.yml
  title: ACORD Business Capability Map
  type: CapabilityMap
  url: capabilities/acord-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/acord/agentic-access/acord-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/acord-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/acord/security/acord-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acord-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/acord/authentication/acord-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acord-authentication.yml
- group: auth
  href: https://artifacts.apis.io/acord/scopes/acord-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/acord-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/acord
- group: company
  title: ''
  type: Website
  url: https://www.acord.org
- group: start
  title: ''
  type: Portal
  url: https://www.acord.org/standards-architecture/acord-data-standards
- group: docs
  title: ''
  type: Documentation
  url: https://www.acord.org/standards-architecture/acord-data-standards
- group: start
  title: ''
  type: GettingStarted
  url: https://www.acord.org/standards-architecture/acord-data-standards/next-generation-digital-standards
- group: docs
  title: ''
  type: Documentation
  url: https://www.acord.org/standards-architecture/reference-architecture
- group: operate
  title: ''
  type: Support
  url: https://www.acord.org/standards-architecture/get-involved/standards-project-advisory-groups
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/acord/refs/heads/main/json-schema/acord-policy-schema.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/acord/refs/heads/main/json-schema/acord-claim-schema.json
- group: design
  title: ACORD llms.txt (API Evangelist generated; ACORD serves no /llms.txt)
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/acord/refs/heads/main/json-ld/acord-context.jsonld
- group: design
  href: https://artifacts.apis.io/acord/conformance/acord-conformance.yml
  title: ACORD standards + cross-cutting conformance
  type: Conformance
  url: conformance/acord-conformance.yml
- group: auth
  href: https://artifacts.apis.io/acord/conformance/acord-conformance.yml
  title: SOC 2 (AICPA badge published by ACORD Solutions Group)
  type: Compliance
  url: conformance/acord-conformance.yml
- group: design
  href: https://artifacts.apis.io/acord/lifecycle/acord-lifecycle.yml
  title: ACORD standards release lifecycle
  type: Lifecycle
  url: lifecycle/acord-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/acord/lifecycle/acord-lifecycle.yml
  title: NGDS Master Deprecation List + Standards Enhancement process
  type: Deprecation
  url: lifecycle/acord-lifecycle.yml
- group: operate
  title: ACORD Solutions Group status (Atlassian Statuspage, public JSON API)
  type: StatusPage
  url: https://status.acordsolutions.com/
- group: operate
  href: https://artifacts.apis.io/acord/changelog/acord-changelog.yml
  title: ACORD standards release + enhancement-report history
  type: ChangeLog
  url: changelog/acord-changelog.yml
- group: design
  href: https://artifacts.apis.io/acord/conventions/acord-conventions.yml
  title: Client packages (measured zero first-party)
  type: Conventions
  url: conventions/acord-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/acord/plans/acord-plans-pricing.yml
  title: ACORD membership-gated standards access
  type: Plans
  url: plans/acord-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/acord/rate-limits/acord-rate-limits.yml
  title: Rate limits (none published)
  type: RateLimits
  url: rate-limits/acord-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.acord.org/membership-participation/programs-offerings
- group: start
  title: ''
  type: Login
  url: https://www.acord.org/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.acord.org/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acord.org/privacy-policy
- group: operate
  title: ''
  type: HelpCenter
  url: https://acord.atlassian.net/servicedesk/customer/portal/35
- group: company
  title: ''
  type: Blog
  url: https://www.acord.org/ACORD-about/acord-news
- group: commercial
  href: https://artifacts.apis.io/acord/terms/acord-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/acord-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/acord/privacy/acord-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acord-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/acord/eligibility/acord-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/acord-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/acord/ai-preferences/acord-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/acord-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/acord/data-license/acord-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/acord-data-license.yml
coverage:
  checked: '2026-12-12'
  detail: No machine-readable contract discovered despite probing API hosts.
  evidence:
  - status: 0
    url: https://api.acord.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-04-19'
description: 'ACORD is the global standards-setting body for the insurance industry, publishing the data standards that insurers, reinsurers, brokers, MGAs and software vendors use to exchange policy, claims, party, underwriting, accounting and settlement data: ACORD XML and AL3 for property & casualty, Life & Annuity XML and DTCC EDI, the Global Reinsurance & Large Commercial (GRLC) standards behind EBOT, ECOT, GPM and CRP, and the JSON/YAML Next-Generation Digital Standards (NGDS) aimed at REST APIs and microservices. ACORD operates no public API of its own; standards and schemas are delivered to members under licence, and its commercial subsidiary ACORD Solutions Group runs the ADEPT data exchange platform under separate agreement.'
examples:
- key_count: 18
  name: ACORD Claim Example
  slug: acord-claim-example
- key_count: 13
  name: ACORD Policy Example
  slug: acord-policy-example
- key_count: 6
  name: Ngds Address Example
  slug: ngds-address-example
- key_count: 2
  name: Ngds Claim List Example
  slug: ngds-claim-list-example
- key_count: 6
  name: Ngds Claim Request Example
  slug: ngds-claim-request-example
- key_count: 2
  name: Ngds Contact Example
  slug: ngds-contact-example
- key_count: 6
  name: Ngds Coverage Example
  slug: ngds-coverage-example
- key_count: 5
  name: Ngds Coverage Request Example
  slug: ngds-coverage-request-example
- key_count: 8
  name: Ngds Party Example
  slug: ngds-party-example
- key_count: 2
  name: Ngds Party List Example
  slug: ngds-party-list-example
- key_count: 7
  name: Ngds Party Request Example
  slug: ngds-party-request-example
- key_count: 2
  name: Ngds Policy List Example
  slug: ngds-policy-list-example
- key_count: 7
  name: Ngds Policy Request Example
  slug: ngds-policy-request-example
- key_count: 4
  name: Ngds Policy Update Example
  slug: ngds-policy-update-example
- key_count: 5
  name: Ngds Underwriting Submission Example
  slug: ngds-underwriting-submission-example
- key_count: 4
  name: Ngds Underwriting Submission Response Example
  slug: ngds-underwriting-submission-response-example
features:
- description: ACORD XML standards for property & casualty, life, annuity, and reinsurance SOAP/XML data exchange.
  name: XML Data Standards
- description: JSON/YAML-based NGDS for RESTful APIs, microservices, and IoT insurance data exchange.
  name: Next-Generation Digital Standards
- description: Global reinsurance and large commercial data standards for facultative and treaty transactions.
  name: Reinsurance Standards
- description: Electronic data standards for life insurance and annuity products covering underwriting and policy management.
  name: Life and Annuity Standards
- description: ACORD reference architecture providing structural frameworks for insurance technology implementations.
  name: Reference Architecture
finops:
- has_sources: true
  method: derived
  name: ACORD Finops
  primary_unit: ''
  service_category: ''
  slug: acord-finops
  template: true
image: /assets/icons/acord.png
integrations:
- description: Integration with policy administration systems (PAS) and claims management systems (CMS).
  name: Insurance Core Systems
- description: Integration with reinsurance management platforms supporting ACORD AL3 and RIBO formats.
  name: Reinsurance Platforms
- description: Modern insurtech API platforms consuming ACORD NGDS JSON standards.
  name: Insurtech Solutions
- description: Integration with state and national insurance regulatory reporting systems.
  name: Regulatory Systems
json_schemas:
- name: ACORD Claim
  property_count: 18
  slug: acord-claim
- name: ACORD Policy
  property_count: 13
  slug: acord-policy
- name: Address
  property_count: 6
  slug: ngds-address
- name: ClaimList
  property_count: 2
  slug: ngds-claim-list
- name: ClaimRequest
  property_count: 6
  slug: ngds-claim-request
- name: Contact
  property_count: 2
  slug: ngds-contact
- name: CoverageRequest
  property_count: 5
  slug: ngds-coverage-request
- name: Coverage
  property_count: 6
  slug: ngds-coverage
- name: PartyList
  property_count: 2
  slug: ngds-party-list
- name: PartyRequest
  property_count: 7
  slug: ngds-party-request
- name: Party
  property_count: 8
  slug: ngds-party
- name: PolicyList
  property_count: 2
  slug: ngds-policy-list
- name: PolicyRequest
  property_count: 7
  slug: ngds-policy-request
- name: PolicyUpdate
  property_count: 4
  slug: ngds-policy-update
- name: UnderwritingSubmissionResponse
  property_count: 4
  slug: ngds-underwriting-submission-response
- name: UnderwritingSubmission
  property_count: 5
  slug: ngds-underwriting-submission
json_structures:
- name: ACORD Claim Structure
  property_count: 18
  slug: acord-claim-structure
- name: ACORD Policy Structure
  property_count: 13
  slug: acord-policy-structure
- name: Ngds Address Structure
  property_count: 6
  slug: ngds-address-structure
- name: Ngds Claim List Structure
  property_count: 2
  slug: ngds-claim-list-structure
- name: Ngds Claim Request Structure
  property_count: 6
  slug: ngds-claim-request-structure
- name: Ngds Contact Structure
  property_count: 2
  slug: ngds-contact-structure
- name: Ngds Coverage Request Structure
  property_count: 5
  slug: ngds-coverage-request-structure
- name: Ngds Coverage Structure
  property_count: 6
  slug: ngds-coverage-structure
- name: Ngds Party List Structure
  property_count: 2
  slug: ngds-party-list-structure
- name: Ngds Party Request Structure
  property_count: 7
  slug: ngds-party-request-structure
- name: Ngds Party Structure
  property_count: 8
  slug: ngds-party-structure
- name: Ngds Policy List Structure
  property_count: 2
  slug: ngds-policy-list-structure
- name: Ngds Policy Request Structure
  property_count: 7
  slug: ngds-policy-request-structure
- name: Ngds Policy Update Structure
  property_count: 4
  slug: ngds-policy-update-structure
- name: Ngds Underwriting Submission Response Structure
  property_count: 4
  slug: ngds-underwriting-submission-response-structure
- name: Ngds Underwriting Submission Structure
  property_count: 5
  slug: ngds-underwriting-submission-structure
jsonld:
- class_count: 0
  name: Acord Context
  property_count: 5
  slug: acord-context
- class_count: 19
  name: Acord Ngds Context
  property_count: 55
  slug: acord-ngds-context
layout: provider
modified: '2026-08-30'
name: ACORD
nav: Providers
network: true
overview: 'ACORD is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Claims API, Party API, Policy API, and 3 more. Tagged areas include Claims, Data Standards, Insurance, Policy, and Property and Casualty.


  The ACORD catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  ACORD''s developer surface includes authentication, developer portal, documentation, getting-started guide, support, changelog, pricing, and 39 more developer resources.'
plans:
- name: ACORD Plans Pricing
  plan_count: 1
  slug: acord-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: ACORD Rate Limits
  slug: acord-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: ACORD — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: acord-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: ACORD API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: acord-rules
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: ACORD API Rules
  rule_count: 39
  severity_counts:
    error: 13
    hint: 0
    info: 3
    warn: 23
  slug: acord-spectral-rules
scopes:
- name: ACORD Scopes
  scope_count: 4
  slug: acord-scopes
  summary_line: 4 scopes · clientCredentials
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.91
      facet: regulatory
      mean: 16.6
      score: 36.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.02
  coverage:
    artifact_dirs: 47
    catalog_earned: 67.5
    catalog_earned_first_party: 8.0
    catalog_gap: 47.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 31.9
    developer_ergonomics: 57.6
    discoverability: 69.6
    operational_transparency: 35.7
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 36.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/acord/acord-2026-08-17T121359.png
security:
- kind: authentication
  name: ACORD Authentication
  slug: acord-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: ACORD Domain Security
  slug: acord-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: acord-party-manage
  slug: acord-party-manage
  url: https://artifacts.apis.io/acord/skills/acord-party-manage.md
- name: acord-submit-and-get-claim
  slug: acord-submit-and-get-claim
  url: https://artifacts.apis.io/acord/skills/acord-submit-and-get-claim.md
slug: acord
tags:
- Claims
- Data Standards
- Insurance
- Policy
- Property and Casualty
- Reinsurance
- Standards
- Underwriting
- XML
use_cases:
- description: Standardized ACORD XML or NGDS JSON claims transaction exchange between carriers, adjusters, and reinsurers.
  name: Claims Data Exchange
- description: Automated policy issuance, endorsement, and renewal using ACORD NGDS microservices architecture.
  name: Policy Administration
- description: Straight-through processing of insurance applications using ACORD standardized data elements.
  name: Underwriting Automation
- description: Facultative and treaty reinsurance data exchange using ACORD Global Reinsurance Data Standards.
  name: Reinsurance Settlement
- description: Compliance reporting using ACORD-standardized data formats for regulatory submissions.
  name: Regulatory Reporting
website: https://www.acord.org
---
