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
    cli: false
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: verified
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
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Go1 Agentic Access
  operation_count: 20
  slug: go1-agentic-access
  summary_line: 20 operations · 10 acting
api_count: 1
apis:
- baseURL: https://gateway.go1.com
  baseurl_source: declared
  description: The Enrollments API from Go1 — 3 operation(s) for enrollments.
  name: Go1 Enrollments API
  phrasing_intents:
  - id: enrolmentLoadController_getSlimEnrollment
    intent: Get one enrollment
    question: What is the status and result of a specific enrollment?
  - id: enrolmentLoadController_patchSlimEnrollment
    intent: Update an enrollment
    question: How do I mark an enrollment as completed with a score?
  - id: enrolmentDeleteController_delete
    intent: Delete an enrollment
    question: How do I remove an enrollment for a learner?
  - id: enrolmentSearchController_get
    intent: List enrollments
    question: Which learners have been assigned a course with a due date?
  - id: enrolmentCreateController_postV3
    intent: Enroll a learner in a learning object
    question: How do I assign a course to a learner with a due date?
  - id: download_enrollment_controller
    intent: Download a learner's completion certificate
    question: How do I get a PDF certificate for a learner who completed a course?
  phrasing_ops: 6
  slug: go1-enrollments-api
- baseURL: https://gateway.go1.com
  baseurl_source: declared
  description: The Learning objects API from Go1 — 5 operation(s) for learning objects.
  name: Go1 Learning objects API
  phrasing_intents:
  - id: getRetiringContentAlternatives
    intent: List learning objects that replace a retiring one
    question: What should I recommend to learners when a course is retiring?
  - id: learning-objects-v3-get
    intent: Get a learning object's details
    question: How do I look up a learning object by its legacy lo_id?
  - id: learning-objects-v3-delete
    intent: Delete a learning object
    question: Can I delete a learning object I uploaded?
  - id: learning-objects-v3-search
    intent: Search learning objects
    question: How do I find courses on a given topic in a specific language?
  - id: learning-objects-v3-create
    intent: Create a learning object
    question: How do I add a new course to the library?
  - id: learning-objects-v3-update
    intent: Update a learning object
    question: How do I change the lifecycle of an existing learning object?
  - id: learning-objects-download-scorm-package
    intent: Download a learning object as a SCORM package
    question: How do I download a SCORM package of a learning object?
  phrasing_ops: 7
  slug: go1-learning-objects-api
- baseURL: https://gateway.go1.com
  baseurl_source: declared
  description: The Portals API from Go1 — 2 operation(s) for portals.
  name: Go1 Portals API
  phrasing_intents:
  - id: createPortal
    intent: Create a customer portal
    question: How do I create a new customer portal with its own admin user?
  - id: getPortals
    intent: List customer portals
    question: Which customer portals exist in my account?
  - id: getPortal
    intent: Retrieve a portal
    question: What are the details of one customer portal?
  - id: patchPortal
    intent: Update a portal
    question: How do I change a portal's logo or company size?
  phrasing_ops: 4
  slug: go1-portals-api
- baseURL: https://gateway.go1.com
  baseurl_source: declared
  description: The Webhooks API from Go1 — 2 operation(s) for webhooks.
  name: Go1 Webhooks API
  phrasing_intents:
  - id: WebhookController_getPortalWebhookConfiguration
    intent: List webhooks
    question: Which webhooks are configured for my portal?
  - id: WebhookController_createPortalWebhookConfiguration
    intent: Create a webhook
    question: How do I get portal events pushed to my own endpoint?
  - id: WebhookController_updatePortalWebhookConfiguration
    intent: Update a webhook
    question: How do I pause a webhook without deleting it?
  phrasing_ops: 3
  slug: go1-webhooks-api
arazzos:
- description: Search the Go1 learning library, enroll a learner, and confirm the enrollment.
  name: Go1 — discover content and enroll a learner
  slug: go1-discover-and-enroll
- description: Create a customer portal and register a webhook subscription for Go1 events.
  name: Go1 — provision a portal and subscribe to events
  slug: go1-provision-portal-and-webhook
artifact_total: 22
asyncapis:
- description: ''
  name: Go1 Webhooks
  slug: go1-webhooks
collections:
- collection_type: open
  name: Go1 Enrollments API
  slug: open-go1-enrollments-api
- collection_type: open
  name: Go1 Enrollments Learning objects API
  slug: open-go1-learning-objects-api
- collection_type: open
  name: Go1 Enrollments Portals API
  slug: open-go1-portals-api
- collection_type: open
  name: Go1 Enrollments Webhooks API
  slug: open-go1-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/go1/finops/go1-finops.yml
  title: ''
  type: FinOps
  url: finops/go1-finops.yml
- group: operate
  href: https://artifacts.apis.io/go1/rate-limits/go1-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/go1-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/go1/rules/go1-rules.yml
  title: ''
  type: Spectral
  url: rules/go1-rules.yml
- group: design
  href: https://artifacts.apis.io/go1/vocabulary/go1-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/go1-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/go1/changelog/go1-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/go1-changelog.yml
- group: other
  href: https://artifacts.apis.io/go1/hosts/go1-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/go1-hosts.yml
- group: build
  href: https://artifacts.apis.io/go1/integrations/go1-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/go1-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/go1/vendors/go1-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/go1-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.go1.com/solutions/category/leadership
- group: commercial
  href: https://artifacts.apis.io/go1/plans/go1-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/go1-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/go1/capabilities/go1-capability-edges.yml
  title: Go1 Business Capability Map
  type: X-CapabilityMap
  url: capabilities/go1-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/go1/security/go1-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/go1-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/go1/agentic-access/go1-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/go1-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/go1/scopes/go1-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/go1-scopes.yml
- group: auth
  href: https://artifacts.apis.io/go1/authentication/go1-authentication.yml
  title: ''
  type: Authentication
  url: authentication/go1-authentication.yml
- group: build
  href: https://artifacts.apis.io/go1/packages/go1-packages.yml
  title: ''
  type: Packages
  url: packages/go1-packages.yml
- group: build
  href: https://artifacts.apis.io/go1/packages/go1-packages.yml
  title: ''
  type: SDKs
  url: packages/go1-packages.yml
- group: design
  href: https://artifacts.apis.io/go1/components/go1-components.yml
  title: ''
  type: Components
  url: components/go1-components.yml
- group: agent
  href: https://artifacts.apis.io/go1/well-known/go1-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/go1-well-known.yml
- group: agent
  href: https://artifacts.apis.io/go1/mcp/go1-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/go1-mcp.yml
- group: agent
  href: https://artifacts.apis.io/go1/llms/go1-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/go1-llms.txt
- group: other
  href: https://artifacts.apis.io/go1/overlays/go1-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/go1-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/go1/conformance/go1-conformance.yml
  title: ''
  type: Conformance
  url: conformance/go1-conformance.yml
- group: design
  href: https://artifacts.apis.io/go1/errors/go1-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/go1-problem-types.yml
- group: design
  href: https://artifacts.apis.io/go1/conventions/go1-conventions.yml
  title: ''
  type: Conventions
  url: conventions/go1-conventions.yml
- group: design
  href: https://artifacts.apis.io/go1/data-model/go1-data-model.yml
  title: ''
  type: DataModel
  url: data-model/go1-data-model.yml
- group: design
  href: https://artifacts.apis.io/go1/lifecycle/go1-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/go1-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.go1.com
- group: auth
  href: https://artifacts.apis.io/go1/security/go1-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/go1-trust-center.yml
- group: design
  href: https://artifacts.apis.io/go1/asyncapi/go1-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/go1-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/go1/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/go1/arazzo/go1-discover-and-enroll.yml
  title: Go1 — discover content and enroll a learner
  type: Arazzo
  url: arazzo/go1-discover-and-enroll.yml
- group: design
  href: https://artifacts.apis.io/go1/arazzo/go1-provision-portal-and-webhook.yml
  title: Go1 — provision a portal and subscribe to events
  type: Arazzo
  url: arazzo/go1-provision-portal-and-webhook.yml
- group: company
  title: ''
  type: Website
  url: https://www.go1.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.go1.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.go1.com/docs/overview/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.go1.com/api/rest/2025-01-01/overview/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.go1.com/docs/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://help.go1.com/en
- group: company
  title: ''
  type: Blog
  url: https://www.go1.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/go1com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.go1.com/plans
- group: start
  title: ''
  type: SignUp
  url: https://www.go1.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.go1.com/terms/customer-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.go1.com/terms/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/go1/terms/go1-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/go1-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/go1/privacy/go1-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/go1-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/go1/compliance/go1-compliance.yml
  title: ''
  type: Attestations
  url: compliance/go1-compliance.yml
- group: other
  href: https://artifacts.apis.io/go1/eligibility/go1-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/go1-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/go1/ai-preferences/go1-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/go1-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/go1/data-license/go1-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/go1-data-license.yml
coverage:
  checked: '2026-12-19'
  detail: No OpenAPI or other machine-readable contract found on the API host despite documentation pages.
  evidence:
  - status: 404
    url: https://gateway.go1.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Go1 is an AI-powered corporate learning and development (L&D) platform that consolidates employee training into a single subscription. Its content library aggregates courses from 250+ providers across 40+ languages, layered with curation, skill-based learning paths, reporting and the Morgan by Go1 learning agent, and connects to existing HR and business systems through 75+ integrations. The Go1 developer platform exposes a date-versioned REST API (gateway.go1.com, Api-Version header) for discovering learning objects, managing enrollments, provisioning customer portals and subscribing to events via webhooks, secured with OAuth 2.0, plus JavaScript/React embedding SDKs and a webhook-verifier library. Go1 is backed by SoftBank Vision Fund and Y Combinator.
finops:
- has_sources: true
  method: derived
  name: Go1 Finops
  primary_unit: ''
  service_category: ''
  slug: go1-finops
  template: true
image: https://www.go1.com/opengraph-image.png
layout: provider
modified: '2026-07-19'
name: Go1
nav: Providers
network: true
overview: 'Go1 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Enrollments API, Learning objects API, Portals API, and 1 more. Tagged areas include Company, EdTech, Learning, E-Learning, and Corporate Training.


  The Go1 catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Go1''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 44 more developer resources.'
plans:
- name: Go1 Plans Pricing
  plan_count: 3
  slug: go1-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: Go1 Rate Limits
  slug: go1-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Go1 API Rules
  rule_count: 59
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 7
  slug: go1-rules
scopes:
- name: Go1 Scopes
  scope_count: 8
  slug: go1-scopes
  summary_line: 8 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 18.4
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.49
  coverage:
    artifact_dirs: 48
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 22.0
    contract_quality: 62.4
    developer_ergonomics: 69.1
    discoverability: 75.0
    operational_transparency: 59.5
  previous_composite: 66.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/go1/go1-2026-07-25T220000.png
security:
- kind: authentication
  name: Go1 Authentication
  slug: go1-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Go1 Domain Security
  slug: go1-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Go1 Trust Center
  slug: go1-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: discover-go1-content-and-enroll-a-learner
  slug: go1-discover-and-enroll
  url: https://artifacts.apis.io/go1/skills/go1-discover-and-enroll.md
- name: provision-a-go1-portal-and-subscribe-to-events
  slug: go1-provision-portal-and-webhook
  url: https://artifacts.apis.io/go1/skills/go1-provision-portal-and-webhook.md
slug: go1
tags:
- Company
- EdTech
- Learning
- E-Learning
- Corporate Training
- Content
- LMS
- Education
- Webhook
website: https://www.go1.com/
---
