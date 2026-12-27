---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: verified
    operation_distinctiveness: mostly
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 1
  name: Truepic Agentic Access
  operation_count: 77
  slug: truepic-agentic-access
  summary_line: 77 operations · 48 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://vision-api.truepic.com/v3
  baseurl_source: declared
  description: The AI Item Types API from Truepic, for ai item types.
  name: Truepic AI Item Types API
  slug: truepic-ai-item-types-api
- baseURL: https://lens-api.truepic.com
  baseurl_source: declared
  description: The Captures API from Truepic, for captures.
  name: Truepic Captures API
  slug: truepic-captures-api
- baseURL: https://lens-api.truepic.com
  baseurl_source: declared
  description: The Enrollments API from Truepic, for enrollments.
  name: Truepic Enrollments API
  slug: truepic-enrollments-api
- baseURL: https://vision-api.truepic.com/v3
  baseurl_source: declared
  description: The General API from Truepic, for general.
  name: Truepic General API
  slug: truepic-general-api
- baseURL: https://vision-api.truepic.com/v3
  baseurl_source: declared
  description: The Inspection Types API from Truepic, for inspection types.
  name: Truepic Inspection Types API
  slug: truepic-inspection-types-api
- baseURL: https://vision-api.truepic.com/v3
  baseurl_source: declared
  description: The Inspections API from Truepic, for inspections.
  name: Truepic Inspections API
  slug: truepic-inspections-api
- baseURL: https://vision-api.truepic.com/v3
  baseurl_source: declared
  description: The Landing Pages API from Truepic, for landing pages.
  name: Truepic Landing Pages API
  slug: truepic-landing-pages-api
- baseURL: https://vision-api.truepic.com/v3
  baseurl_source: declared
  description: The Lists API from Truepic, for lists.
  name: Truepic Lists API
  slug: truepic-lists-api
- baseURL: https://vision-api.truepic.com/v3
  baseurl_source: declared
  description: The Message Template Sets API from Truepic, for message template sets.
  name: Truepic Message Template Sets API
  slug: truepic-message-template-sets-api
- baseURL: https://vision-api.truepic.com/v3
  baseurl_source: declared
  description: The Operations API from Truepic, for operations.
  name: Truepic Operations API
  slug: truepic-operations-api
- baseURL: https://vision-api.truepic.com/v3
  baseurl_source: declared
  description: The Teams API from Truepic, for teams.
  name: Truepic Teams API
  slug: truepic-teams-api
- baseURL: https://vision-api.truepic.com/v3
  baseurl_source: declared
  description: The Text API from Truepic, for text.
  name: Truepic Text API
  slug: truepic-text-api
- baseURL: https://vision-api.truepic.com/v3
  baseurl_source: declared
  description: The Users API from Truepic, for users.
  name: Truepic Users API
  slug: truepic-users-api
- baseURL: https://vision-api.truepic.com/v3
  baseurl_source: declared
  description: The Webhooks API from Truepic, for webhooks.
  name: Truepic Webhooks API
  slug: truepic-webhooks-api
- baseURL: https://vision-api.truepic.com/v3
  baseurl_source: declared
  description: The Website Forms API from Truepic, for website forms.
  name: Truepic Website Forms API
  slug: truepic-website-forms-api
- baseURL: https://vision-api.truepic.com/v3
  baseurl_source: declared
  description: The Open API API from Truepic, for open api.
  name: Truepic Open API
  slug: truepic-open-api-api
artifact_total: 33
asyncapis:
- description: ''
  name: Truepic Webhooks
  slug: truepic-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/truepic/agentic-access/truepic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/truepic-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/truepic/rate-limits/truepic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/truepic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/truepic/plans/truepic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/truepic-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/truepic/rules/truepic-rules.yml
  title: ''
  type: Spectral
  url: rules/truepic-rules.yml
- group: design
  href: https://artifacts.apis.io/truepic/json-ld/truepic-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/truepic-context.jsonld
- group: design
  href: https://artifacts.apis.io/truepic/vocabulary/truepic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/truepic-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/truepic/asyncapi/truepic-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/truepic-webhooks.yml
- group: design
  href: https://artifacts.apis.io/truepic/data-model/truepic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/truepic-data-model.yml
- group: design
  href: https://artifacts.apis.io/truepic/components/truepic-components.yml
  title: ''
  type: Components
  url: components/truepic-components.yml
- group: operate
  href: https://artifacts.apis.io/truepic/changelog/truepic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/truepic-changelog.yml
- group: design
  href: https://artifacts.apis.io/truepic/conventions/truepic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/truepic-conventions.yml
- group: start
  href: https://artifacts.apis.io/truepic/sandbox/truepic-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/truepic-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/truepic/authentication/truepic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/truepic-authentication.yml
- group: operate
  href: https://artifacts.apis.io/truepic/lifecycle/truepic-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/truepic-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/truepic/lifecycle/truepic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/truepic-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/truepic/errors/truepic-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/truepic-error-codes.yml
- group: design
  href: https://artifacts.apis.io/truepic/errors/truepic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/truepic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/truepic/conformance/truepic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/truepic-conformance.yml
- group: other
  href: https://artifacts.apis.io/truepic/overlays/truepic-lens-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/truepic-lens-api-v1-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/truepic/llms/truepic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truepic-llms.txt
- group: auth
  href: https://artifacts.apis.io/truepic/well-known/truepic-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/truepic-help-security.txt
- group: agent
  href: https://artifacts.apis.io/truepic/well-known/truepic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/truepic-well-known.yml
- group: other
  href: https://artifacts.apis.io/truepic/hosts/truepic-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/truepic-hosts.yml
- group: build
  href: https://artifacts.apis.io/truepic/integrations/truepic-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/truepic-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/truepic/vendors/truepic-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/truepic-vendors.yml
- group: build
  href: https://artifacts.apis.io/truepic/packages/truepic-packages.yml
  title: ''
  type: SDKs
  url: packages/truepic-packages.yml
- group: build
  href: https://artifacts.apis.io/truepic/packages/truepic-packages.yml
  title: ''
  type: Packages
  url: packages/truepic-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.truepic.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.truepic.com/company/newsroom
- group: auth
  href: https://artifacts.apis.io/truepic/security/truepic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truepic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.truepic.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://vision.truepic.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://vision.truepic.dev/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://vision.truepic.dev/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://vision.truepic.dev/docs/getting-started
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.truepic.com/
- group: company
  title: ''
  type: Blog
  url: https://www.truepic.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.truepic.com/pricing
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.truepic.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/truepic
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.truepic.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.truepic.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.truepic.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/truepic-inc/
- group: other
  title: ''
  type: X
  url: https://x.com/truepic
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@truepic-inc
created: '2026-12-24'
description: Truepic is a remote visual verification company that delivers authenticated photos and videos to deter fraud and streamline decision-making. Its Truepic Vision inspection platform lets insurers, lenders, warranty providers and other businesses collect trustworthy inspection media, run AI analysis, and check submissions against its Risk Network. Developers integrate through the Vision REST API (inspections, captures, lists, teams, webhooks) and the Lens API and Lens Web SDK, documented on a ReadMe developer portal.
image: https://cdn.prod.website-files.com/66a6857b8878ab74a9d53db2/6b00e93d0148156f53670dca_open-graph-default-image.jpg
json_schemas:
- name: CreateInspectionBody
  property_count: 22
  slug: truepic-create-inspection-body
- name: CreateInspectionTypeBody
  property_count: 0
  slug: truepic-create-inspection-type-body
- name: capture
  property_count: 23
  slug: truepic-def-1
- name: captureUploadSession
  property_count: 2
  slug: truepic-def-2
- name: SerializedUser
  property_count: 18
  slug: truepic-serialized-user
- name: UpdateInspectionBody
  property_count: 20
  slug: truepic-update-inspection-body
- name: UpdateInspectionTypeBody
  property_count: 15
  slug: truepic-update-inspection-type-body
- name: UpdateTeamRequestBody
  property_count: 19
  slug: truepic-update-team-request-body
jsonld:
- class_count: 120
  name: Truepic Context
  property_count: 380
  slug: truepic-context
layout: provider
modified: '2026-12-24'
name: Truepic
nav: Providers
network: true
overview: 'Truepic publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including AI Item Types API, Captures API, Enrollments API, and 13 more. Tagged areas include Company, Photo Authentication, Video Authentication, Virtual Inspections, and Fraud Prevention.


  The Truepic catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Truepic''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 39 more developer resources.'
plans:
- name: Truepic Plans Pricing
  plan_count: 3
  slug: truepic-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 2
  name: Truepic Rate Limits
  slug: truepic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Truepic API Rules
  rule_count: 51
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 14
  slug: truepic-rules
scopes:
- name: Truepic Scopes
  scope_count: 0
  slug: truepic-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: exemplar
  composite: 70.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.1
      facet: regulatory
      mean: 16.6
      score: 37.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.43
  coverage:
    artifact_dirs: 30
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 77.2
    developer_ergonomics: 69.8
    discoverability: 91.1
    operational_transparency: 76.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 87.5
      total: 16
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 37.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Truepic Authentication
  slug: truepic-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Truepic Domain Security
  slug: truepic-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: truepic
tags:
- Company
- Photo Authentication
- Video Authentication
- Virtual Inspections
- Fraud Prevention
- Content Provenance
- Insurance
- Lending
website: https://www.truepic.com/
---
