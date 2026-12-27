---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.5
  scored_at: '2026-12-26'
api_count: 12
apis:
- description: Server-side JSON API for the Learnosity platform. Endpoint families cover Item bank content (Items, Questions, Features, Activities, Tags, Pools, Templates, Workflows), learner sessions and responses,
  name: Learnosity Data API
  slug: data-api
- description: Client-side JavaScript API that renders and runs an assessment from an Activity in the Item bank, handling navigation, save and resume, response storage and submission.
  name: Learnosity Items API
  slug: items-api
- description: The assessment player layer used by Items API in assess rendering mode, drivable directly for bespoke player experiences.
  name: Learnosity Assess API
  slug: assess-api
- description: Renders individual Questions and Features inline without the surrounding assessment player - the lowest-level Learnosity rendering component.
  name: Learnosity Questions API
  slug: questions-api
- description: Full embeddable authoring environment for browsing, creating and editing Items, Questions, Features and Activities in the Item bank.
  name: Learnosity Author API
  slug: author-api
- description: The single-Question editing widget, embeddable on its own inside a custom authoring UI.
  name: Learnosity Question Editor API
  slug: question-editor-api
- description: Renders prebuilt learner and aggregate reports - individual reports, live progress and learner-centric reports - into the host application.
  name: Learnosity Reports API
  slug: reports-api
- description: Real-time client-side event channel used for live progress monitoring across in-flight assessment sessions.
  name: Learnosity Events API
  slug: events-api
- description: Adds annotation and markup capability - highlighting, notes - over assessment content.
  name: Learnosity Annotations API
  slug: annotations-api
- description: Embeddable manual grading UI for scoring learner responses.
  name: Learnosity Grading API
  slug: grading-api
- description: AI-assisted authoring component for generating and improving assessment content inside the host product.
  name: Learnosity Author Aide API
  slug: author-aide-api
- description: Embeddable AI scoring and feedback surface for open-response work, exposed through feedbackSession and feedbackSessionUI configuration.
  name: Learnosity Feedback Aide
  slug: feedback-aide
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/learnosity/mcp/learnosity-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/learnosity-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/learnosity/plans/learnosity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/learnosity-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://learnosity.com/feed/
- group: start
  title: ''
  type: Portal
  url: https://help.learnosity.com/hc/en-us
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.learnosity.com/hc/en-us
- group: docs
  title: ''
  type: Documentation
  url: https://help.learnosity.com/hc/en-us/categories/16266193425053-Developer-Documentation
- group: docs
  title: ''
  type: APIReference
  url: https://help.learnosity.com/hc/en-us/categories/16266193425053-Developer-Documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://help.learnosity.com/hc/en-us/articles/360000758637-Getting-Started-With-the-Data-API
- group: operate
  title: ''
  type: Support
  url: https://learnosity.com/platform/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.learnosity.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://learnosity.com/edtech-blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://learnosity.com/edtech-blog/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Learnosity
- group: commercial
  title: ''
  type: Pricing
  url: https://learnosity.com/licenses/
- group: start
  title: ''
  type: SignUp
  url: https://learnosity.com/contact-sales/
- group: start
  title: ''
  type: Login
  url: https://console.learnosity.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://learnosity.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://learnosity.com/privacy-policy/
- group: company
  title: ''
  type: Website
  url: https://learnosity.com/
- group: company
  title: ''
  type: Partners
  url: https://learnosity.com/company/partners/
- group: start
  title: ''
  type: Demos
  url: https://demos.learnosity.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.learnosity.com
- group: operate
  title: ''
  type: Deprecation
  url: https://help.learnosity.com/hc/en-us/articles/360001268538-Release-Cadence-and-Version-Lifecycle
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.learnosity.com/hc/en-us/articles/19629981258653-Developer-Release-Logs
- group: operate
  href: https://artifacts.apis.io/learnosity/changelog/learnosity-changelog.yml
  title: Learnosity changelog artifact
  type: ChangeLog
  url: changelog/learnosity-changelog.yml
- group: design
  href: https://artifacts.apis.io/learnosity/lifecycle/learnosity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/learnosity-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/learnosity/authentication/learnosity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/learnosity-authentication.yml
- group: design
  href: https://artifacts.apis.io/learnosity/conventions/learnosity-conventions.yml
  title: ''
  type: Conventions
  url: conventions/learnosity-conventions.yml
- group: design
  href: https://artifacts.apis.io/learnosity/errors/learnosity-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/learnosity-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/learnosity/rate-limits/learnosity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/learnosity-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/learnosity/packages/learnosity-packages.yml
  title: ''
  type: Packages
  url: packages/learnosity-packages.yml
- group: build
  href: https://artifacts.apis.io/learnosity/packages/learnosity-packages.yml
  title: ''
  type: SDKs
  url: packages/learnosity-packages.yml
- group: start
  href: https://artifacts.apis.io/learnosity/sandbox/learnosity-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/learnosity-sandbox.yml
- group: design
  href: https://artifacts.apis.io/learnosity/components/learnosity-components.yml
  title: ''
  type: Components
  url: components/learnosity-components.yml
- group: design
  href: https://artifacts.apis.io/learnosity/data-model/learnosity-data-model.yml
  title: ''
  type: DataModel
  url: data-model/learnosity-data-model.yml
- group: design
  href: https://artifacts.apis.io/learnosity/conformance/learnosity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/learnosity-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://learnosity.com/platform/security/
- group: auth
  href: https://artifacts.apis.io/learnosity/security/learnosity-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/learnosity-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://learnosity.com/product-security-policy/
- group: auth
  href: https://artifacts.apis.io/learnosity/security/learnosity-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/learnosity-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/learnosity/security/learnosity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/learnosity-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/learnosity/well-known/learnosity-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/learnosity-well-known.yml
- group: agent
  href: https://artifacts.apis.io/learnosity/llms/learnosity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/learnosity-llms.txt
- group: agent
  href: https://artifacts.apis.io/learnosity/mcp/learnosity-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/learnosity-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/learnosity/terms/learnosity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/learnosity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/learnosity/privacy/learnosity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/learnosity-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/learnosity/deprecation/learnosity-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/learnosity-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/learnosity/compliance/learnosity-compliance.yml
  title: ''
  type: Attestations
  url: compliance/learnosity-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/learnosity/learnosity-antigravity-plugin-mcp
created: '2026-07-17'
description: 'Learnosity is an Irish-founded assessment infrastructure company whose APIs are embedded into other companies'' learning products rather than sold as a finished platform. The surface is split in two: a family of versioned client-side JavaScript APIs - Items, Assess, Questions, Question Editor, Author, Author Aide, Annotations, Events, Reports, Grading, Rubric Editor and Feedback Aide - that render assessment, authoring, grading and reporting experiences inside a host application, and a server-side Data API for Item bank content, learner sessions, responses, scoring, jobs, reports and consumer administration. Learnosity is explicitly not a REST API: every Data API call is an HTTP POST whose operation is chosen by an `action` parameter, and every request across every API carries an HMAC-SHA256 signed `security` object generated server-side by one of six official SDKs. Versions ship on a dated Long Term Support train (vYYYY.X.LTS) pinned in the URL, with regional endpoints in
  Virginia, Dublin, Sydney, California and Oregon.'
finops:
- has_sources: true
  method: derived
  name: Learnosity Finops
  primary_unit: ''
  service_category: ''
  slug: learnosity-finops
  template: true
image: https://learnosity.com/images/learnosity_logo.svg
layout: provider
modified: '2026-10-06'
name: Learnosity
nav: Providers
network: true
overview: 'Learnosity is listed with 12 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Assessment, EdTech, Learning, and Analytics.


  Learnosity''s developer surface includes developer portal, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 42 more developer resources.'
plans:
- name: Learnosity Plans Pricing
  plan_count: 3
  slug: learnosity-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 15
  name: Learnosity Rate Limits
  slug: learnosity-rate-limits
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.36
      facet: regulatory
      mean: 18.4
      score: 34.1
      weight: 0.15
    base: 55.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.96
  coverage:
    artifact_dirs: 30
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 7.8
    developer_ergonomics: 76.0
    discoverability: 80.0
    operational_transparency: 83.3
  previous_composite: 58.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/learnosity/learnosity-2026-07-25T224755.png
security:
- kind: authentication
  name: Learnosity Authentication
  slug: learnosity-authentication
  summary_line: custom-hmac-signature · 1 scheme
- kind: domain-security
  name: Learnosity Domain Security
  slug: learnosity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Learnosity Vulnerability Disclosure
  slug: learnosity-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Learnosity Trust Center
  slug: learnosity-trust-center
  summary_line: ISO 27001, CSA STAR, EU-U.S. Data Privacy Framework (incl. UK Extension and Swiss-U.S. DPF)
slug: learnosity
tags:
- Education
- Assessment
- EdTech
- Learning
- Analytics
- Content Authoring
- Artificial Intelligence
- Accessibility
- Company
website: https://learnosity.com/
---
