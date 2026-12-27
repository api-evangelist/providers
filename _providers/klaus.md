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
  - '{''url'': ''https://www.klausapp.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.zendesk.com/service/quality-assurance/ — a different registrable domain (klausapp.com -> zendesk.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  score: 24.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://yoursubdomain.zendesk.com/qa
  baseurl_source: declared
  description: The PubImportApi API from Klaus — 3 operation(s) for pubimportapi.
  name: Klaus PubImportApi API
  phrasing_intents:
  - id: PubImportApi_DeleteImportedTicket
    intent: Delete imported tickets from pub import
    question: Can I remove tickets that were imported through pub import?
  - id: PubImportApi_ImportTickets
    intent: Import tickets into Zendesk via pub import
    question: How do I bulk import tickets into Zendesk using the pub import API?
  - id: PubImportApi_GetImportedTicket
    intent: Get an imported ticket
    question: What does pub import return for a single imported ticket?
  - id: PubImportApi_ImportUsers
    intent: Import users into Zendesk via pub import
    question: How do I import users into Zendesk with pub import?
  phrasing_ops: 4
  slug: klaus-pubimportapi-api
- baseURL: https://yoursubdomain.zendesk.com/qa
  baseurl_source: declared
  description: The PublicExportApi API from Klaus — 18 operation(s) for publicexportapi.
  name: Klaus PublicExportApi API
  phrasing_intents:
  - id: PublicExportApi_AutoQARatings
    intent: Export AutoQA ratings for a date range
    question: Can I export AutoQA ratings for a single agent?
  - id: PublicExportApi_AutoQAReviews
    intent: Export AutoQA review responses
    question: Can I pull the AutoQA review responses for a date range?
  - id: PublicExportApi_ConversationSearch
    intent: Search conversations for an end user
    question: Can I search conversations by end user email?
  - id: PublicExportApi_CSATByAccount
    intent: Export CSAT scores for a date range
    question: Can I export CSAT scores for a date range?
  - id: PublicExportApi_Quizzes
    intent: List all quizzes
    question: What quizzes are available to export?
  - id: PublicExportApi_QuizzesLeaderboard
    intent: Export the quiz leaderboard
    question: Can I export the leaderboard of quiz scores?
  - id: PublicExportApi_QuizOverview
    intent: Get the overview of a quiz
    question: Can I see the overview of a specific quiz?
  - id: PublicExportApi_QuizResponses
    intent: Export all responses to a quiz
    question: Can I export every response to a quiz?
  phrasing_ops: 18
  slug: klaus-publicexportapi-api
artifact_total: 18
collections:
- collection_type: open
  name: Public Export PubImportApi API
  slug: open-klaus-pubimportapi-api
- collection_type: open
  name: Public Export PubImportApi PublicExportApi API
  slug: open-klaus-publicexportapi-api
common:
- group: commercial
  href: https://artifacts.apis.io/klaus/plans/klaus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/klaus-plans-pricing.yml
- group: other
  title: Zendesk
  type: ParentCompany
  url: https://apis.io/providers/zendesk/
- group: other
  href: https://artifacts.apis.io/klaus/capabilities/klaus-capability-edges.yml
  title: Klaus Business Capability Map
  type: CapabilityMap
  url: capabilities/klaus-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/klaus/overlays/klaus-public-export-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/klaus-public-export-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.klausapp.com/
- group: other
  title: ''
  type: ProductPage
  url: https://www.zendesk.com/service/quality-assurance/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.zendesk.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.zendesk.com/hc/en-us/sections/6999625340058-Using-Zendesk-QA
- group: docs
  title: ''
  type: APIReference
  url: https://pub.klausapp.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.zendesk.com/hc/en-us/articles/10093676975898-Getting-started-with-Zendesk-QA-Admin-guide
- group: operate
  title: ''
  type: Support
  url: https://support.zendesk.com/hc/en-us/articles/4408843597850-Contacting-Zendesk-customer-support
- group: company
  title: ''
  type: Blog
  url: https://www.zendesk.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/klausapp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zendesk.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.zendesk.com/register/
- group: start
  title: ''
  type: Login
  url: https://www.zendesk.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zendesk.com/company/agreements-and-terms/zendesk-customer-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zendesk.com/company/agreements-and-terms/privacy-notice/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zendesk.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://support.zendesk.com/hc/en-us/articles/10049464191258-Announcing-the-removal-of-Klaus-surveys-and-the-Zendesk-QA-conversations-Insights-view
- group: auth
  title: ''
  type: Security
  url: https://www.zendesk.com/company/policies-and-guidelines/responsible-disclosure-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.zendesk.com/trust-center/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.zendesk.com/trust-center/
- group: auth
  href: https://artifacts.apis.io/klaus/security/klaus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/klaus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/klaus/security/klaus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klaus-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/klaus/authentication/klaus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/klaus-authentication.yml
- group: design
  href: https://artifacts.apis.io/klaus/conventions/klaus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/klaus-conventions.yml
- group: design
  href: https://artifacts.apis.io/klaus/conventions/klaus-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/klaus-conventions.yml
- group: operate
  href: https://artifacts.apis.io/klaus/rate-limits/klaus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/klaus-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/klaus/errors/klaus-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/klaus-problem-types.yml
- group: design
  href: https://artifacts.apis.io/klaus/lifecycle/klaus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/klaus-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/klaus/changelog/klaus-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/klaus-changelog.yml
- group: design
  href: https://artifacts.apis.io/klaus/conformance/klaus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/klaus-conformance.yml
- group: design
  href: https://artifacts.apis.io/klaus/data-model/klaus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/klaus-data-model.yml
- group: agent
  href: https://artifacts.apis.io/klaus/mcp/klaus-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/klaus-mcp.yml
- group: agent
  href: https://artifacts.apis.io/klaus/llms/klaus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klaus-llms.txt
- group: agent
  href: https://artifacts.apis.io/klaus/well-known/klaus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/klaus-well-known.yml
- group: agent
  href: https://artifacts.apis.io/klaus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Klaus is an AI-powered conversation review and quality assurance (QA) platform for customer support teams, founded in Tallinn, Estonia in 2019 and acquired by Zendesk in 2023, where it now ships as Zendesk QA. The product samples support conversations from connected help desks, scores them against configurable scorecards and rating categories, runs AutoQA checks, tracks disputes and calibration sessions, measures CSAT, and delivers coaching, quizzes and agent-performance dashboards. Klaus exposes two public REST APIs — a Public Import API for pushing conversations and users into QA from a custom help desk, and a Public Export API for pulling reviews, AutoQA ratings, CSAT, disputes, calibration sessions, scorecards, quizzes and users back out for external analysis. Both are documented as Swagger 2.0 specifications at pub.klausapp.com and authenticated with a bearer API token issued from a Zendesk QA custom integration.
finops:
- has_sources: true
  method: derived
  name: Klaus Finops
  primary_unit: agent
  service_category: ''
  slug: klaus-finops
  template: false
image: https://d1eipm3vz40hy0.cloudfront.net/images/logos/favicons/zendesk-image.png
layout: provider
modified: '2026-07-19'
name: Klaus
nav: Providers
network: true
overview: 'Klaus publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: PubImportApi API and PublicExportApi API. Tagged areas include Company, Quality Assurance, Customer Service, Customer Experience, and Conversation Analytics.


  The Klaus catalog on APIs.io includes 1 Spectral governance ruleset.


  Klaus'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: Klaus Plans Pricing
  plan_count: 11
  slug: klaus-plans-pricing
- name: Klaus Price Estimates
  plan_count: 0
  slug: klaus-price-estimates
random_paper: 24
rate_limits:
- limit_count: 4
  name: Klaus Rate Limits
  slug: klaus-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Klaus API Rules
  rule_count: 49
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 3
  slug: klaus-rules
score:
  band: strong
  composite: 59.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.39
      facet: regulatory
      mean: 15.1
      score: 31.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.37
  coverage:
    artifact_dirs: 30
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 50.4
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 71.4
  previous_composite: 59.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/klaus/klaus-2026-07-25T223939.png
security:
- kind: authentication
  name: Klaus Authentication
  slug: klaus-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Klaus Domain Security
  slug: klaus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Klaus Vulnerability Disclosure
  slug: klaus-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Klaus Trust Center
  slug: klaus-trust-center
  summary_line: SOC 2 Type II, ISO 27001:2022, ISO 27017:2015, ISO 27018:2019, ISO 27701:2019, ISO 42001, FedRAMP LI-SaaS, CSA STAR AI Levels 1 & 2, HIPAA (BAA available), HDS
skill_count: 5
skills:
- name: Export AutoQA ratings and CSAT from Zendesk QA
  slug: klaus-export-autoqa-and-csat
  url: https://artifacts.apis.io/klaus/skills/klaus-export-autoqa-and-csat.md
- name: Export Zendesk QA quiz results and leaderboards
  slug: klaus-export-quiz-results
  url: https://artifacts.apis.io/klaus/skills/klaus-export-quiz-results.md
- name: Export Zendesk QA reviews for external analysis
  slug: klaus-export-reviews
  url: https://artifacts.apis.io/klaus/skills/klaus-export-reviews.md
- name: Import conversations and users into Zendesk QA
  slug: klaus-import-conversations
  url: https://artifacts.apis.io/klaus/skills/klaus-import-conversations.md
- name: Investigate a customer's conversations and their review history
  slug: klaus-investigate-customer-conversations
  url: https://artifacts.apis.io/klaus/skills/klaus-investigate-customer-conversations.md
slug: klaus
tags:
- Company
- Quality Assurance
- Customer Service
- Customer Experience
- Conversation Analytics
- Contact Center
- Coaching
- Artificial Intelligence
- Software-as-a-Service
website: https://www.klausapp.com/
---
