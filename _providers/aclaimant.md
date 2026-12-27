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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Callback API for TPAs, carriers, brokers and other Aclaimant partners working claims on behalf of an Aclaimant customer. Base URL https://api.aclaimant.com/partner, bearer-token authorization issued b
  name: Aclaimant Partner / Third-party API
  slug: aclaimant-partner-third-party-api
- baseURL: https://api.aclaimant.com/api
  baseurl_source: declared
  description: The answers API from Aclaimant — 15 operation(s) for answers.
  name: Aclaimant Answers API
  phrasing_intents:
  - id: getV1AnswersByCompanyIdentByExternalIdent
    intent: Get an answer bundle by external ID
    question: How do I fetch a customer's answer bundle from a given external ID?
  - id: patchV1EventsByExternalIdent
    intent: Update an event on an existing item
    question: How do I update an event that already exists on an item?
  - id: postV1Events
    intent: Create an event for an existing item
    question: How do I record an event on an item that already exists?
  - id: postV1AnswersPrototype
    intent: Preview the specification for a workflow
    question: What will the specification look like for a workflow given a particular input map?
  - id: patchV1ClaimsByPolicyExternalIdentByClaimNumber
    intent: Update a claim by policy external ID and claim number
    question: How do I update a claim when I know the policy's external ID and claim number?
  - id: postV2Answers
    intent: Create or update a response bundle (v2)
    question: How do I submit a completed answer bundle to a workflow?
  - id: postV1Answers
    intent: Create an answer bundle (v1)
    question: How do I create an answer bundle for a workflow through the v1 API?
  - id: patchV1Answers
    intent: Update an existing answer bundle
    question: How do I change the answers in an answer bundle that already exists?
  phrasing_ops: 16
  slug: aclaimant-answers-api
- baseURL: https://api.aclaimant.com/api
  baseurl_source: declared
  description: The bulk API from Aclaimant — 8 operation(s) for bulk.
  name: Aclaimant Bulk API
  phrasing_intents:
  - id: postV2BulkExposureSummations
    intent: Upsert many exposure summations
    question: How do I load a batch of exposure summations into a claimant?
  - id: getV1BulkStatusById
    intent: Check a bulk job's status
    question: Has my bulk exposure summation job finished?
  - id: postV2BulkPolicies
    intent: Upsert many policies
    question: How do I bulk upsert policy records?
  - id: postV2BulkExposures
    intent: Upsert many exposures to assets and locations
    question: How do I bulk upsert exposures for assets and locations?
  - id: postV2BulkPrograms
    intent: Upsert many policy programs
    question: How do I bulk upsert policy programs?
  - id: postV2BulkAnswers
    intent: Upsert many answers to workflows
    question: How do I bulk upsert answers to workflows?
  - id: postV1BulkAnswers
    intent: Create many answers to workflows
    question: How do I create a batch of answers to workflows in the older v1 endpoint?
  - id: postV1BulkAnswerUpdates
    intent: Update many answers to workflows
    question: How do I update a batch of answers to workflows?
  phrasing_ops: 8
  slug: aclaimant-bulk-api
- baseURL: https://api.aclaimant.com/api
  baseurl_source: declared
  description: The companies API from Aclaimant — 1 operation(s) for companies.
  name: Aclaimant Companies API
  phrasing_intents:
  - id: postV2Company
    intent: Create or update a company
    question: How do I create a company with a logo and authentication policy?
  phrasing_ops: 1
  slug: aclaimant-companies-api
- baseURL: https://api.aclaimant.com/api
  baseurl_source: declared
  description: The exposures API from Aclaimant — 2 operation(s) for exposures.
  name: Aclaimant Exposures API
  phrasing_intents:
  - id: postV2BulkExposureSummations
    intent: Upsert many exposure summations in bulk
    question: How do I load a batch of exposure summations into the platform?
  - id: postV2BulkExposures
    intent: Upsert many exposures to assets and locations
    question: How do I bulk upsert exposures for assets and locations?
  phrasing_ops: 2
  slug: aclaimant-exposures-api
- baseURL: https://api.aclaimant.com/api
  baseurl_source: declared
  description: The incidents API from Aclaimant — 1 operation(s) for incidents.
  name: Aclaimant Incidents API
  phrasing_intents:
  - id: postV1Incidents
    intent: Report a new incident
    question: How do I report a new incident through the API?
  phrasing_ops: 1
  slug: aclaimant-incidents-api
- baseURL: https://api.aclaimant.com/api
  baseurl_source: declared
  description: The policies API from Aclaimant — 2 operation(s) for policies.
  name: Aclaimant Policies API
  phrasing_intents:
  - id: postV2BulkPolicies
    intent: Upsert many policies in bulk
    question: How do I load a batch of policies into aclaimant at once?
  - id: postV2Policy
    intent: Create or update a policy
    question: How do I create a new policy for a company?
  phrasing_ops: 2
  slug: aclaimant-policies-api
- baseURL: https://api.aclaimant.com/api
  baseurl_source: declared
  description: The policy-programs API from Aclaimant — 2 operation(s) for policy-programs.
  name: Aclaimant Policy Programs API
  phrasing_intents:
  - id: postV2Program
    intent: Create or update a policy program
    question: How do I create a new policy program for a company?
  - id: postV2BulkPrograms
    intent: Upsert many policy programs in bulk
    question: How do I create or update many policy programs at once?
  phrasing_ops: 2
  slug: aclaimant-policy-programs-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/aclaimant/capabilities/aclaimant-capability-edges.yml
  title: Aclaimant Business Capability Map
  type: CapabilityMap
  url: capabilities/aclaimant-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/aclaimant/security/aclaimant-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aclaimant-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.aclaimant.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.aclaimant.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.aclaimant.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.aclaimant.com/api/index.html
- group: operate
  title: ''
  type: Support
  url: https://support.aclaimant.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.aclaimant.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.aclaimant.com/blog/rss.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aclaimant.com/plans-and-pricing
- group: start
  title: ''
  type: Login
  url: https://dashboard.aclaimant.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aclaimant.com/service-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aclaimant.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aclaimant
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aclaimant.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.aclaimant.com/
- group: auth
  title: ''
  type: Security
  url: https://www.aclaimant.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/aclaimant/conformance/aclaimant-conformance.yml
  title: ''
  type: Compliance
  url: conformance/aclaimant-conformance.yml
- group: auth
  href: https://artifacts.apis.io/aclaimant/authentication/aclaimant-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aclaimant-authentication.yml
- group: design
  href: https://artifacts.apis.io/aclaimant/conventions/aclaimant-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aclaimant-conventions.yml
- group: design
  href: https://artifacts.apis.io/aclaimant/conventions/aclaimant-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aclaimant-conventions.yml
- group: design
  href: https://artifacts.apis.io/aclaimant/conformance/aclaimant-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aclaimant-conformance.yml
- group: design
  href: https://artifacts.apis.io/aclaimant/errors/aclaimant-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aclaimant-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aclaimant/lifecycle/aclaimant-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aclaimant-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/aclaimant/changelog/aclaimant-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aclaimant-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.aclaimant.com/hc/en-us/sections/4406733144859-Product-Updates-Releases
- group: design
  href: https://artifacts.apis.io/aclaimant/data-model/aclaimant-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aclaimant-data-model.yml
- group: build
  href: https://artifacts.apis.io/aclaimant/packages/aclaimant-packages.yml
  title: ''
  type: Packages
  url: packages/aclaimant-packages.yml
- group: commercial
  href: https://artifacts.apis.io/aclaimant/plans/aclaimant-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aclaimant-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aclaimant/rate-limits/aclaimant-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aclaimant-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/aclaimant/sandbox/aclaimant-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/aclaimant-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/aclaimant/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/aclaimant/llms/aclaimant-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aclaimant-llms.txt
- group: other
  href: https://artifacts.apis.io/aclaimant/overlays/aclaimant-platform-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aclaimant-platform-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/aclaimant/security/aclaimant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aclaimant-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aclaimant/security/aclaimant-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aclaimant-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/aclaimant/terms/aclaimant-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aclaimant-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aclaimant/privacy/aclaimant-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aclaimant-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aclaimant/compliance/aclaimant-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aclaimant-compliance.yml
- group: other
  href: https://artifacts.apis.io/aclaimant/eligibility/aclaimant-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aclaimant-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aclaimant/data-license/aclaimant-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aclaimant-data-license.yml
created: '2026-09-06'
description: Aclaimant is a Chicago-based risk management information system (RMIS) used by policyholders, insurance brokers, carriers and third-party administrators to run incident reporting and first notice of loss (FNOL), claims management and analytics, safety and loss control, OSHA logs, policy management, and assets and exposures from one workflow platform. Its machine-readable surface is the Aclaimant Platform API — a Swagger 2.0 contract published at api.aclaimant.com/api with a live Swagger UI console — which lets integrators create and upsert answer bundles, incidents, claims, claim reports, events, files, companies, policies, policy programs, exposures and exposure summations, including bulk jobs with a status endpoint. A separate Partner / Third-party API at api.aclaimant.com/partner lets carriers, TPAs and brokers acknowledge claim receipt and post loss-run claim financial updates back into Aclaimant.
finops:
- has_sources: true
  method: derived
  name: Aclaimant Finops
  primary_unit: ''
  service_category: ''
  slug: aclaimant-finops
  template: true
image: https://www.aclaimant.com/hubfs/Aclaimant_February2020/Images/favicon.ico
layout: provider
modified: '2026-09-06'
name: Aclaimant
nav: Providers
network: true
overview: 'Aclaimant publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Answers API, Bulk API, Companies API, and 5 more. Tagged areas include Risk Management, Insurance, Claims Management, Incident Management, and Safety.


  The Aclaimant catalog on APIs.io includes 1 Spectral governance ruleset.


  Aclaimant''s developer surface includes documentation, API reference, support, engineering blog, pricing, authentication, changelog, and 34 more developer resources.'
plans:
- name: Aclaimant Plans Pricing
  plan_count: 3
  slug: aclaimant-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Aclaimant Rate Limits
  slug: aclaimant-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Aclaimant API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 3
  slug: aclaimant-rules
score:
  band: strong
  composite: 59.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 16.6
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 55.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.45
  coverage:
    artifact_dirs: 38
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 18.2
    contract_quality: 44.2
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 59.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/aclaimant/aclaimant-2026-10-11T092650.png
security:
- kind: authentication
  name: Aclaimant Authentication
  slug: aclaimant-authentication
  summary_line: apiKey/http-bearer · 2 schemes
- kind: domain-security
  name: Aclaimant Domain Security
  slug: aclaimant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Aclaimant Vulnerability Disclosure
  slug: aclaimant-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Aclaimant Trust Center
  slug: aclaimant-trust-center
  summary_line: SOC 2, GDPR, Penetration test report
skill_count: 3
skills:
- name: aclaimant-bulk-policy-load
  slug: aclaimant-bulk-policy-load
  url: https://artifacts.apis.io/aclaimant/skills/aclaimant-bulk-policy-load.md
- name: aclaimant-incident-to-claim
  slug: aclaimant-incident-to-claim
  url: https://artifacts.apis.io/aclaimant/skills/aclaimant-incident-to-claim.md
- name: aclaimant-partner-loss-run
  slug: aclaimant-partner-loss-run
  url: https://artifacts.apis.io/aclaimant/skills/aclaimant-partner-loss-run.md
slug: aclaimant
tags:
- Risk Management
- Insurance
- Claims Management
- Incident Management
- Safety
- RMIS
- Workers Compensation
- OSHA
- Enterprise Risk Management
- Insurtech
website: https://www.aclaimant.com/
---
