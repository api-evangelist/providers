---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Origami Risk Agentic Access
  operation_count: 11
  slug: origami-risk-agentic-access
  summary_line: 11 operations · 5 acting
api_count: 4
apis:
- description: Quote-side policy lifecycle — create and patch proposals, add and remove policy lines, coverages, schedules and linked schedules, list insurance programs, carriers, policy lines and states, run or que
  name: Origami Risk Quotes and Proposals API
  slug: origami-risk-quotes-and-proposals-api
- description: Issue-side policy administration — accept, reject, undo-accept, undo-reject and undo-binding a bound proposal to issue a policy, then endorse, cancel, reinstate, change billing frequency and take paym
  name: Origami Risk Policies API
  slug: origami-risk-policies-api
- description: Billing account operations including making and reversing payments, plus an online policy payment surface integrated with the One Inc payment gateway covering payment submission, payment-method acknow
  name: Origami Risk Billing and Payments API
  slug: origami-risk-billing-accounts-api
- description: Real-time and queued platform actions triggered against any domain record — including creating a claim from an incident (the FNOL path), FirstReport, Reserve, Review, RootCause, EDIReport state report
  name: Origami Risk Actions API
  slug: origami-risk-actions-api
- description: Inbound webhook surface for the Origami Risk platform. An Origami "webhook handler" is a bespoke endpoint built inside Origami by the services team that an external system posts data into — list the c
  name: Origami Risk Webhooks API
  slug: origami-risk-webhooks-api
- description: Reporting surface for requesting a report run, retrieving report details and options, validating a report filter, and converting between the platform's view-filter string form and its JSON tree form.
  name: Origami Risk Reports API
  slug: origami-risk-reports-api
- baseURL: https://{environment}.origamirisk.com/OrigamiApi-v2
  baseurl_source: declared
  description: The Authentication API from Origami Risk — 4 operation(s) for authentication.
  name: Origami Risk Authentication API
  phrasing_intents:
  - id: get_new-endpoint
    intent: Check whether a token has expired
    question: Has my authentication token expired?
  - id: get_AuthenticationPing
    intent: Ping the authentication service
    question: Is the authentication service up?
  - id: post_new-endpoint-1
    intent: Authenticate with DELETEME endpoint
    question: How do I authenticate using the DELETEME endpoint?
  - id: post_new-endpoint-2
    intent: Authenticate to the main endpoint
    question: What is the main endpoint for authentication?
  phrasing_ops: 4
  slug: origami-risk-authentication-api
- baseURL: https://{environment}.origamirisk.com/OrigamiApi-v2
  baseurl_source: declared
  description: The HasTokenExpired API from Origami Risk — 1 operation(s) for hastokenexpired.
  name: Origami Risk Has Token Expired API
  phrasing_intents:
  - id: get_HasToken
    intent: Check whether the API token has expired
    question: Is my Origami Risk API token still valid?
  phrasing_ops: 1
  slug: origami-risk-hastokenexpired-api
- baseURL: https://{environment}.origamirisk.com/OrigamiApi-v2
  baseurl_source: declared
  description: The New Endpoint 1 API from Origami Risk — 1 operation(s) for new endpoint 1.
  name: Origami Risk New Endpoint 1 API
  phrasing_intents:
  - id: get_new-endpoint-1
    intent: Get new endpoint 1
    question: What does new endpoint 1 return?
  phrasing_ops: 1
  slug: origami-risk-new-endpoint-1-api
- baseURL: https://{environment}.origamirisk.com/OrigamiApi-v2
  baseurl_source: declared
  description: The New Endpoint API from Origami Risk — 1 operation(s) for new endpoint.
  name: Origami Risk New Endpoint API
  phrasing_intents:
  - id: get_new-endpoint
    intent: Get the new endpoint
    question: What does the new endpoint return?
  phrasing_ops: 1
  slug: origami-risk-new-endpoint-api
- baseURL: https://{environment}.origamirisk.com/OrigamiApi-v2
  baseurl_source: declared
  description: The Requests API from Origami Risk — 3 operation(s) for requests.
  name: Origami Risk Requests API
  phrasing_intents:
  - id: postRequestsSync
    intent: Submit rating requests synchronously
    question: How do I send several rating requests and wait for the results back right away?
  - id: postRequestsAsync
    intent: Submit rating requests asynchronously
    question: Can I submit rating requests and get a result later instead of waiting?
  - id: getRequestsByRequestId
    intent: Get a rating request
    question: What is the status of one rating request I submitted?
  - id: deleteRequestsByRequestId
    intent: Delete a rating request
    question: Can I cancel a rating request before it finishes?
  phrasing_ops: 4
  slug: origami-risk-requests-api
artifact_total: 35
asyncapis:
- description: ''
  name: Origami Risk Webhooks
  slug: origami-risk-webhooks
collections:
- collection_type: open
  name: Origami Risk Authentication
  slug: open-origami-risk-authentication
- collection_type: open
  name: Origami Risk Public API
  slug: open-origami-risk-public-api
- collection_type: open
  name: Rating API
  slug: open-origami-risk-rating-api
- collection_type: open
  name: Rating API
  slug: open-origami-risk-standard-rating-api
common:
- group: agent
  href: https://artifacts.apis.io/origami-risk/agentic-access/origami-risk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/origami-risk-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/origami-risk/finops/origami-risk-finops.yml
  title: ''
  type: FinOps
  url: finops/origami-risk-finops.yml
- group: design
  href: https://artifacts.apis.io/origami-risk/rules/origami-risk-rules.yml
  title: ''
  type: Spectral
  url: rules/origami-risk-rules.yml
- group: design
  href: https://artifacts.apis.io/origami-risk/json-ld/origami-risk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/origami-risk-context.jsonld
- group: design
  href: https://artifacts.apis.io/origami-risk/vocabulary/origami-risk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/origami-risk-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/origami-risk/lifecycle/origami-risk-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/origami-risk-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/origami-risk/hosts/origami-risk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/origami-risk-hosts.yml
- group: other
  href: https://artifacts.apis.io/origami-risk/vendors/origami-risk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/origami-risk-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.origamirisk.com/about/team/
- group: commercial
  href: https://artifacts.apis.io/origami-risk/plans/origami-risk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/origami-risk-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.origamirisk.com/feed/
- group: other
  href: https://artifacts.apis.io/origami-risk/overlays/origami-risk-authentication-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/origami-risk-authentication-overlay.yaml
- group: other
  href: https://artifacts.apis.io/origami-risk/overlays/origami-risk-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/origami-risk-public-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/origami-risk/overlays/origami-risk-standard-rating-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/origami-risk-standard-rating-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/origami-risk/overlays/origami-risk-rating-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/origami-risk-rating-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/origami-risk/skills/origami-risk-standard-rating-service.md
  title: ''
  type: AgentSkill
  url: skills/origami-risk-standard-rating-service.md
- group: auth
  href: https://artifacts.apis.io/origami-risk/security/origami-risk-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/origami-risk-trust-center.yml
- group: auth
  title: Origami Risk Trust Center (Vanta)
  type: Compliance
  url: https://trust.origamirisk.com/
- group: auth
  href: https://artifacts.apis.io/origami-risk/security/origami-risk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/origami-risk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/origami-risk/authentication/origami-risk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/origami-risk-authentication.yml
- group: design
  href: https://artifacts.apis.io/origami-risk/conventions/origami-risk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/origami-risk-conventions.yml
- group: design
  href: https://artifacts.apis.io/origami-risk/errors/origami-risk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/origami-risk-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/origami-risk/rate-limits/origami-risk-rate-limits.yml
  title: Published limits and the runtime limits endpoint
  type: RateLimits
  url: rate-limits/origami-risk-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/origami-risk/lifecycle/origami-risk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/origami-risk-lifecycle.yml
- group: operate
  title: Origami Risk system status (client authenticated)
  type: StatusPage
  url: https://status.origamirisk.com/
- group: operate
  title: Service Level Agreement — 99.9% availability
  type: SLA
  url: https://www.origamirisk.com/serviceterms/sla/
- group: operate
  href: https://artifacts.apis.io/origami-risk/changelog/origami-risk-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/origami-risk-changelog.yml
- group: operate
  title: Product Updates (seasonal release train)
  type: ChangeLog
  url: https://www.origamirisk.com/platform/product-updates/
- group: start
  href: https://artifacts.apis.io/origami-risk/sandbox/origami-risk-sandbox.yml
  title: Environment matrix (preprod / staging / live, US, Gov and EU)
  type: Sandbox
  url: sandbox/origami-risk-sandbox.yml
- group: design
  href: https://artifacts.apis.io/origami-risk/conformance/origami-risk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/origami-risk-conformance.yml
- group: design
  href: https://artifacts.apis.io/origami-risk/data-model/origami-risk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/origami-risk-data-model.yml
- group: design
  href: https://artifacts.apis.io/origami-risk/asyncapi/origami-risk-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/origami-risk-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/origami-risk/mcp/origami-risk-mcp.yml
  title: Candidate MCP tool list (no official server published)
  type: X-MCPServerCandidate
  url: mcp/origami-risk-mcp.yml
- group: agent
  href: https://artifacts.apis.io/origami-risk/skills/_index.yml
  title: Origami Risk agent skills
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.origamirisk.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.origamirisk.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.origamirisk.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.origamirisk.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.origamirisk.com/docs/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://developers.origamirisk.com/reference/authentication-methods
- group: operate
  title: ''
  type: RateLimits
  url: https://developers.origamirisk.com/reference/limits
- group: other
  title: ''
  type: ProductOverview
  url: https://www.origamirisk.com/platform/api-access/
- group: company
  title: ''
  type: Partners
  url: https://www.origamirisk.com/partners/
- group: start
  title: Developer portal login
  type: Login
  url: https://developers.origamirisk.com/login?redirect_uri=/
- group: operate
  title: Contact (support@origamirisk.com for P0/P1 incidents)
  type: Support
  url: https://www.origamirisk.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.origamirisk.com/resources/insights/
- group: commercial
  title: Origami AI Pricing Schedule (token consumption model)
  type: Pricing
  url: https://www.origamirisk.com/serviceterms/aipricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.origamirisk.com/origami-risk-website-terms-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.origamirisk.com/privacy-policy/
- group: build
  title: Origami Risk LLC on GitHub (no public repositories)
  type: GitHubOrganization
  url: https://github.com/origamirisk
- group: commercial
  href: https://artifacts.apis.io/origami-risk/terms/origami-risk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/origami-risk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/origami-risk/privacy/origami-risk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/origami-risk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/origami-risk/compliance/origami-risk-compliance.yml
  title: ''
  type: Attestations
  url: compliance/origami-risk-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/origami-risk/data-license/origami-risk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/origami-risk-data-license.yml
created: '2026-07-25'
description: Origami Risk is a Chicago-headquartered risk, safety and insurance SaaS company founded in 2009 that began as a single-version cloud RMIS (risk management information system) and grew into a core-systems platform for the United States property and casualty market. It sells policy administration, digital underwriting, rating, billing, premium audit, claims administration, compliance and EHS/GRC modules to carriers, MGAs, program administrators, third-party administrators, risk pools, brokers, healthcare systems and large self-insureds, across workers' compensation, medical professional liability, personal auto and homeowners lines. Unlike most US insurance organizations, Origami Risk sits in the software layer between carriers and distribution and therefore does publish a genuinely public, self-serve developer portal at developers.origamirisk.com — a ReadMe-hosted reference readable without login, covering quote and proposal creation, rating, bind, policy issue/endorse/cancel,
  billing and payments, claims-from-incident and first-report actions, files, reports, domain metadata and outbound webhooks. Four OpenAPI definitions are downloadable from the portal's spec registry, though three of the four are thin scaffolds and the bulk of the reference is hand-authored per-endpoint documentation rather than a complete machine-readable spec. Access to a live tenant is still commercial — the base URL is a per-customer https://{environment}.origamirisk.com host and authentication is token-based or HMAC against a provisioned account — and no ACORD, AL3, IVANS or NGDS conformance is claimed anywhere in the marketing site or the developer portal.
finops:
- has_sources: true
  method: derived
  name: Origami Risk Finops
  primary_unit: ''
  service_category: ''
  slug: origami-risk-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: AsyncRatingResponseDto
  property_count: 1
  slug: origami-risk-async-rating-response-dto
- name: StandardRatingRequestDto
  property_count: 5
  slug: origami-risk-standard-rating-request-dto
- name: StandardRatingRequestDto2
  property_count: 5
  slug: origami-risk-standard-rating-request-dto2
- name: SyncRatingResponseDto
  property_count: 3
  slug: origami-risk-sync-rating-response-dto
jsonld:
- class_count: 6
  name: Origami Risk Context
  property_count: 16
  slug: origami-risk-context
layout: provider
modified: '2026-10-06'
name: Origami Risk
nav: Providers
network: true
overview: 'Origami Risk publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Authentication API, Has Token Expired API, New Endpoint 1 API, and 8 more. Tagged areas include Insurance, United States, Property and Casualty, Policy Administration, and Claims.


  The Origami Risk catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Origami Risk''s developer surface includes authentication, changelog, sandbox, documentation, API reference, getting-started guide, support, and 47 more developer resources.'
plans:
- name: Origami Risk Plans Pricing
  plan_count: 0
  slug: origami-risk-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 5
  name: Origami Risk Rate Limits
  slug: origami-risk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Origami Risk API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: origami-risk-rules
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 16.6
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.54
  coverage:
    artifact_dirs: 45
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 61.9
    developer_ergonomics: 58.6
    discoverability: 73.2
    operational_transparency: 73.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 61.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 80.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/origami-risk/origami-risk-2026-08-07T190927.png
security:
- kind: authentication
  name: Origami Risk Authentication
  slug: origami-risk-authentication
  summary_line: apiKey/token-endpoint/hmac · 6 schemes
- kind: domain-security
  name: Origami Risk Domain Security
  slug: origami-risk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Origami Risk Trust Center
  slug: origami-risk-trust-center
  summary_line: HIPAA
skill_count: 6
skills:
- name: Read and write Origami Risk domain data safely
  slug: origami-risk-domain-data-access
  url: https://artifacts.apis.io/origami-risk/skills/origami-risk-domain-data-access.md
- name: example
  slug: origami-risk-example
  url: https://artifacts.apis.io/origami-risk/skills/origami-risk-example.md
- name: Create a claim from an incident (FNOL) on Origami Risk
  slug: origami-risk-fnol-claim-from-incident
  url: https://artifacts.apis.io/origami-risk/skills/origami-risk-fnol-claim-from-incident.md
- name: Issue and service a policy on Origami Risk
  slug: origami-risk-issue-and-service-policy
  url: https://artifacts.apis.io/origami-risk/skills/origami-risk-issue-and-service-policy.md
- name: Quote a risk and bind it into a policy on Origami Risk
  slug: origami-risk-quote-to-bind
  url: https://artifacts.apis.io/origami-risk/skills/origami-risk-quote-to-bind.md
- name: submit-a-rating-request-to-the-origami-risk-standard-rating-serv
  slug: origami-risk-standard-rating-service
  url: https://artifacts.apis.io/origami-risk/skills/origami-risk-standard-rating-service.md
slug: origami-risk
tags:
- Insurance
- United States
- Property and Casualty
- Policy Administration
- Claims
- Underwriting
- Core Systems
- Risk Management
- Workers Compensation
- Insurtech
- Billing
website: https://www.origamirisk.com/
---
