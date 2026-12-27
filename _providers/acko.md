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
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Acko Agentic Access
  operation_count: 3
  slug: acko-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 3
apis:
- baseURL: https://apisetu.gov.in/acko/v3
  baseurl_source: declared
  description: The APIs API from Acko — 3 operation(s) for apis.
  name: Acko APIs API
  phrasing_intents:
  - id: cripc
    intent: Verify a car insurance policy
    question: How do I verify a car insurance policy with a transaction ID?
  - id: hlipc
    intent: Verify a health insurance policy
    question: How do I verify a health insurance policy with a transaction ID?
  - id: twipc
    intent: Verify a two-wheeler insurance policy
    question: How do I verify a two-wheeler insurance policy with a transaction ID?
  phrasing_ops: 3
  slug: acko-apis-api
- baseURL: http://demand-internet.internal.live.acko.com
  baseurl_source: declared
  description: Authentication is managed through OAuth 2.0, ensuring secure access to our APIs. Partners must obtain an access token by providing their client credentials. The token must be included in the Authoriza
  name: Acko Authentication API
  slug: acko-authentication-api
- baseURL: http://demand-internet.internal.live.acko.com
  baseurl_source: declared
  description: The Claim Creation API enables First Notice of Loss (FNOL) submission to initiate the claims process. The endpoint requires policy identifier, incident details, claimant information, and supporting do
  name: Acko Create Claims API
  slug: acko-create-claims-api
- baseURL: http://demand-internet.internal.live.acko.com
  baseurl_source: declared
  description: 'The Credit Life Issuance API enables policy generation during loan disbursal by capturing customer, loan, insured, and nominee details. The endpoint validates mandatory declarations and premium data, '
  name: Acko Credit Life API
  slug: acko-credit-life-api
- baseURL: http://demand-internet.internal.live.acko.com
  baseurl_source: declared
  description: The Credit Life Proposal API enables the creation and management of credit life insurance proposals for loans that require underwriting approval. The endpoint handles proposal submission, bulk process
  name: Acko Credit Life Proposal API
  slug: acko-credit-life-proposal-api
- baseURL: http://demand-internet.internal.live.acko.com
  baseurl_source: declared
  description: 'The Cyber Protection Issuance API provides coverage for digital assets and online transactions. It requires user details, device information, and transaction parameters to calculate premiums based on '
  name: Acko Cyber Protection API
  slug: acko-cyber-protection-api
- baseURL: http://demand-internet.internal.live.acko.com
  baseurl_source: declared
  description: The Electronic Device Issuance API allows partners to issue policies for electronic devices such as smartphones, laptops, and tablets. It requires device specifications, user details, and coverage opt
  name: Acko Electronics API
  slug: acko-electronics-api
- baseURL: http://demand-internet.internal.live.acko.com
  baseurl_source: declared
  description: The Financial Endorsement API handles all policy modifications that affect premium calculations. Use these endpoints when implementing sum-insured adjustments, adding coverage options, or extending po
  name: Acko Financial API
  slug: acko-financial-api
- baseURL: http://demand-internet.internal.live.acko.com
  baseurl_source: declared
  description: The Fire Issuance API enables the creation and issuance of fire insurance policies by accepting detailed order information, insured property details, selected coverage plans, user and nominee data, an
  name: Acko Fire API
  slug: acko-fire-api
- baseURL: http://demand-internet.internal.live.acko.com
  baseurl_source: declared
  description: The Claim Retrieval API provides comprehensive access to claim information by claim or policy identifier. Response data includes detailed status history, payout information, assessor notes, and pendin
  name: Acko Get Claims API
  slug: acko-get-claims-api
- baseURL: http://demand-internet.internal.live.acko.com
  baseurl_source: declared
  description: The Gig Worker Insurance APIs enable on-demand coverage for task-based or shift-based workforce. These endpoints accept job identifiers, task duration parameters, and worker profiles to provide tailor
  name: Acko GIG API
  slug: acko-gig-api
- baseURL: http://demand-internet.internal.live.acko.com
  baseurl_source: declared
  description: Our Health Insurance APIs facilitate Group Mediclaim (GMC) implementation with streamlined onboarding processes. Features include census data upload, configurable sum-insured grids, and optional rider
  name: Acko Health API
  slug: acko-health-api
- baseURL: http://demand-internet.internal.live.acko.com
  baseurl_source: declared
  description: 'The Home Insurance APIs provide protection for both structure and contents. Integration requires property details including geo-coordinates, built-up area, construction type, and coverage start date. '
  name: Acko House API
  slug: acko-house-api
- baseURL: http://demand-internet.internal.live.acko.com
  baseurl_source: declared
  description: The Credit Insurance APIs offer protection solutions specifically designed for lending products. These endpoints support loan-life coverage, EMI protection, and income-loss insurance. Integration requ
  name: Acko Loan Shield API
  slug: acko-loan-shield-api
- baseURL: http://demand-internet.internal.live.acko.com
  baseurl_source: declared
  description: Our Non-Financial Endorsement API processes data-only changes such as contact information or address updates that don't impact premium amounts. These modifications are processed instantly and don't re
  name: Acko Non Financial API
  slug: acko-non-financial-api
- baseURL: http://demand-internet.internal.live.acko.com
  baseurl_source: declared
  description: The Policy Retrieval API provides access to policy details by policy id and policy number. It returns comprehensive policy information including coverage limits, premium schedules, and endorsement his
  name: Acko Policy Retrieval API
  slug: acko-policy-retrieval-api
- baseURL: http://demand-internet.internal.live.acko.com
  baseurl_source: declared
  description: The Trip Insurance APIs are designed for on-demand travel coverage. These endpoints allow partners to issue policies for single trips, multi-city itineraries, or annual travel plans. Integration requi
  name: Acko Trip API
  slug: acko-trip-api
artifact_total: 58
collections:
- collection_type: open
  name: Acko General Insurance Limited APIs API
  slug: open-acko-apis-api
common:
- group: design
  href: https://artifacts.apis.io/acko/rules/acko-rules.yml
  title: ''
  type: Spectral
  url: rules/acko-rules.yml
- group: design
  href: https://artifacts.apis.io/acko/json-ld/acko-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/acko-context.jsonld
- group: design
  href: https://artifacts.apis.io/acko/vocabulary/acko-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/acko-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/acko/conventions/acko-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/acko-conventions.yml
- group: other
  href: https://artifacts.apis.io/acko/hosts/acko-hosts.yml
  title: ''
  type: Hosts
  url: hosts/acko-hosts.yml
- group: build
  href: https://artifacts.apis.io/acko/integrations/acko-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/acko-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/acko/vendors/acko-vendors.yml
  title: ''
  type: Vendors
  url: vendors/acko-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.acko.com/life-insurance/glossary/trust/
- group: other
  href: https://artifacts.apis.io/acko/capabilities/acko-capability-edges.yml
  title: Acko Business Capability Map
  type: CapabilityMap
  url: capabilities/acko-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/acko/overlays/acko-apisetu-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/acko-apisetu-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/acko/agentic-access/acko-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/acko-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/acko/authentication/acko-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acko-authentication.yml
- group: auth
  href: https://artifacts.apis.io/acko/authentication/acko-authentication.yml
  title: ''
  type: API Keys
  url: authentication/acko-authentication.yml
- group: design
  href: https://artifacts.apis.io/acko/conventions/acko-conventions.yml
  title: ''
  type: Conventions
  url: conventions/acko-conventions.yml
- group: design
  href: https://artifacts.apis.io/acko/errors/acko-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/acko-problem-types.yml
- group: design
  href: https://artifacts.apis.io/acko/conformance/acko-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acko-conformance.yml
- group: design
  href: https://artifacts.apis.io/acko/data-model/acko-data-model.yml
  title: ''
  type: DataModel
  url: data-model/acko-data-model.yml
- group: design
  href: https://artifacts.apis.io/acko/lifecycle/acko-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/acko-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/acko/mcp/acko-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/acko-mcp.yml
- group: agent
  href: https://artifacts.apis.io/acko/llms/acko-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acko-llms.txt
- group: agent
  href: https://artifacts.apis.io/acko/well-known/acko-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/acko-well-known.yml
- group: agent
  href: https://artifacts.apis.io/acko/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/acko/security/acko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acko-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.acko.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.acko.com/enterprise/documentation/enterprise.html
- group: docs
  title: ''
  type: APIReference
  url: https://www.acko.com/enterprise/documentation/enterprise.html
- group: company
  title: ''
  type: Blog
  url: https://www.acko.com/articles/
- group: operate
  title: ''
  type: Support
  url: https://www.acko.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.acko.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acko.com/privacy-policy/
- group: company
  title: ''
  type: About
  url: https://www.acko.com/about-us/
- group: commercial
  href: https://artifacts.apis.io/acko/terms/acko-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/acko-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/acko/privacy/acko-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acko-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/acko/eligibility/acko-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/acko-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/acko/data-license/acko-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/acko-data-license.yml
coverage:
  checked: '2026-12-12'
  detail: Enterprise documentation page is a static HTML list without any published machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.acko.com/enterprise/documentation/enterprise.html
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Acko (ACKO Technology & Services Private Limited) is an Indian digital-first general insurance company founded in 2016 and headquartered in Bengaluru, Karnataka. Acko sells car, bike, health, term life and travel insurance entirely online, along with group health and personal-accident cover and embedded insurance for partners. It is a portfolio company of Accel. Acko exposes insurance policy certificates to citizens through India's government API Setu / DigiLocker platform (car, health and two-wheeler certificate fetch), and operates a separate enterprise/partner issuance API covering token generation, Loan-Shield, Trip, GIG, Health, House, Credit Life, Fire, Cyber and Electronics products plus policy and claims management.
image: https://www.acko.com/favicon.ico
json_schemas:
- name: CentralAuthResponse
  property_count: 6
  slug: acko-central-auth-response
- name: ConsentArtifactSchema
  property_count: 2
  slug: acko-consent-artifact-schema
- name: CreateClaimRequest
  property_count: 10
  slug: acko-create-claim-request
- name: CreditLifePolicyRequestDTO
  property_count: 16
  slug: acko-credit-life-policy-request-dto
- name: CreditLifePolicyResponseDTO
  property_count: 15
  slug: acko-credit-life-policy-response-dto
- name: EndorsementDependentUpdationDTO
  property_count: 51
  slug: acko-endorsement-dependent-updation-dto
- name: EndorsementGIGSessionCreationDTO
  property_count: 51
  slug: acko-endorsement-gigsession-creation-dto
- name: EndorsementNomineeUpdationDTO
  property_count: 44
  slug: acko-endorsement-nominee-updation-dto
- name: EndorsementResponse
  property_count: 15
  slug: acko-endorsement-response
- name: ExternalCreateClaimResponse
  property_count: 3
  slug: acko-external-create-claim-response
- name: HealthPolicyRequestDTO
  property_count: 16
  slug: acko-health-policy-request-dto
- name: HousePolicyRequestDTO
  property_count: 16
  slug: acko-house-policy-request-dto
- name: IssuanceResponse
  property_count: 5
  slug: acko-issuance-response
- name: JarvisClaimsResponse
  property_count: 2
  slug: acko-jarvis-claims-response
- name: LifeEndorsementRequestDTO
  property_count: 44
  slug: acko-life-endorsement-request-dto
- name: LifePolicyRequestDTO
  property_count: 16
  slug: acko-life-policy-request-dto
- name: LoanPolicyRequestDTO
  property_count: 16
  slug: acko-loan-policy-request-dto
- name: LoanPolicyResponseDTO
  property_count: 16
  slug: acko-loan-policy-response-dto
- name: PartnershipCancellationRequestDTO
  property_count: 8
  slug: acko-partnership-cancellation-request-dto
- name: PartnershipCreditLifePolicyRequest
  property_count: 3
  slug: acko-partnership-credit-life-policy-request
- name: PartnershipEndorsementRequestDTO
  property_count: 9
  slug: acko-partnership-endorsement-request-dto
- name: PartnershipLoanPolicyRequest
  property_count: 3
  slug: acko-partnership-loan-policy-request
- name: PartnershipOneCyberProtectionPolicyIssuanceRequestDTO
  property_count: 3
  slug: acko-partnership-one-cyber-protection-policy-issuance-request-dto
- name: PartnershipOneElectronicsRequestDTOPolicyMetaDataInsured
  property_count: 1
  slug: acko-partnership-one-electronics-request-dtopolicy-meta-data-insured
- name: PartnershipOneFireIssuancePolicyRequestDTO
  property_count: 3
  slug: acko-partnership-one-fire-issuance-policy-request-dto
- name: PartnershipOneGIGPolicyRequestDTO
  property_count: 3
  slug: acko-partnership-one-gigpolicy-request-dto
- name: PartnershipOneHealthPolicyRequestDTO
  property_count: 3
  slug: acko-partnership-one-health-policy-request-dto
- name: PartnershipOneTripPolicyRequest
  property_count: 3
  slug: acko-partnership-one-trip-policy-request
- name: PartnershipSessionExtensionRequestDTO
  property_count: 7
  slug: acko-partnership-session-extension-request-dto
- name: SwaggerPolicyResponseDTO
  property_count: 25
  slug: acko-swagger-policy-response-dto
- name: UpdateProposalStatusRequest
  property_count: 6
  slug: acko-update-proposal-status-request
- name: UpdateProposalStatusResponse
  property_count: 5
  slug: acko-update-proposal-status-response
jsonld:
- class_count: 120
  name: Acko Context
  property_count: 416
  slug: acko-context
layout: provider
modified: '2026-07-18'
name: Acko
nav: Providers
network: true
overview: 'Acko publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including APIs API, Authentication API, Create Claims API, and 14 more. Tagged areas include Company, Consumer, Insurance, Insurtech, and Financial Services.


  The Acko catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Acko''s developer surface includes authentication, documentation, API reference, engineering blog, support, and 30 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Acko API Rules
  rule_count: 57
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 19
  slug: acko-rules
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.76
      facet: regulatory
      mean: 16.6
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 43.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.93
  coverage:
    artifact_dirs: 37
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 68.5
    developer_ergonomics: 41.2
    discoverability: 78.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 47.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 94.1
      total: 17
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/acko/acko-2026-07-25T181503.png
security:
- kind: authentication
  name: Acko Authentication
  slug: acko-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Acko Domain Security
  slug: acko-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: fetch-an-acko-car-insurance-certificate
  slug: acko-fetch-car-insurance-certificate
  url: https://artifacts.apis.io/acko/skills/acko-fetch-car-insurance-certificate.md
- name: fetch-an-acko-health-insurance-certificate
  slug: acko-fetch-health-insurance-certificate
  url: https://artifacts.apis.io/acko/skills/acko-fetch-health-insurance-certificate.md
- name: fetch-an-acko-two-wheeler-insurance-certificate
  slug: acko-fetch-two-wheeler-insurance-certificate
  url: https://artifacts.apis.io/acko/skills/acko-fetch-two-wheeler-insurance-certificate.md
slug: acko
tags:
- Company
- Consumer
- Insurance
- Insurtech
- Financial Services
- Digital Insurance
- India
- Embedded Insurance
website: https://www.acko.com
---
