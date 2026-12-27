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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The institution-facing integration surface behind vle.kortext.com — 1EdTech LTI 1.1 launch and LTI 1.3 Deep Linking endpoints that place Kortext content and KeyLinks reading lists inside Blackboard, M
  name: Kortext VLE / LTI Integration API
  slug: kortext-vle-lti-integration-api
- description: The authenticated application API behind app.kortext.com serving the Kortext study reader and companion apps — identity, content, upload, cover, features, assessments, events and the genai and study-t
  name: Kortext Platform API
  slug: kortext-platform-api
- baseURL: https://api-demo.labs.kortext.com
  baseurl_source: declared
  description: The Chat API from Kortext — 31 operation(s) for chat.
  name: Kortext Chat API
  slug: kortext-chat-api
- baseURL: https://api-demo.labs.kortext.com
  baseurl_source: declared
  description: The Content API from Kortext — 20 operation(s) for content.
  name: Kortext Content API
  slug: kortext-content-api
- baseURL: https://api-demo.labs.kortext.com
  baseurl_source: declared
  description: The Health Checks API from Kortext — 2 operation(s) for health checks.
  name: Kortext Health Checks API
  slug: kortext-health-checks-api
- baseURL: https://api-demo.labs.kortext.com
  baseurl_source: declared
  description: The Labs API from Kortext — 1 operation(s) for labs.
  name: Kortext Labs API
  slug: kortext-labs-api
- baseURL: https://api-demo.labs.kortext.com
  baseurl_source: declared
  description: The Podcast API from Kortext — 3 operation(s) for podcast.
  name: Kortext Podcast API
  slug: kortext-podcast-api
- baseURL: https://api-demo.labs.kortext.com
  baseurl_source: declared
  description: The Quiz API from Kortext — 8 operation(s) for quiz.
  name: Kortext Quiz API
  slug: kortext-quiz-api
- baseURL: https://api-demo.labs.kortext.com
  baseurl_source: declared
  description: The Reading List API from Kortext — 1 operation(s) for reading list.
  name: Kortext Reading List API
  slug: kortext-reading-list-api
- baseURL: https://api-demo.labs.kortext.com
  baseurl_source: declared
  description: The Test API from Kortext — 2 operation(s) for test.
  name: Kortext Test API
  slug: kortext-test-api
artifact_total: 18
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://kortext.com/us/feed/
- group: other
  href: https://artifacts.apis.io/kortext/capabilities/kortext-capability-edges.yml
  title: Kortext Business Capability Map
  type: CapabilityMap
  url: capabilities/kortext-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/kortext/security/kortext-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kortext-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kortext.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-demo.labs.kortext.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api-demo.labs.kortext.com/redoc
- group: operate
  title: ''
  type: Support
  url: https://uk.support.kortext.com/s/
- group: company
  title: ''
  type: Blog
  url: https://kortext.com/us/news/
- group: start
  title: ''
  type: SignUp
  url: https://app.kortext.com/identity/signup
- group: start
  title: ''
  type: Login
  url: https://app.kortext.com/identity/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kortext.com/us/website-terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kortext.com/us/privacy-policy/
- group: other
  title: ''
  type: Store
  url: https://store.kortext.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-demo.labs.kortext.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://kortext.com/blog/platform-updates/how-we-integrate-with-your-workflow/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.na1.kortext.com/s/
- group: auth
  href: https://artifacts.apis.io/kortext/authentication/kortext-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kortext-authentication.yml
- group: design
  href: https://artifacts.apis.io/kortext/conventions/kortext-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kortext-conventions.yml
- group: design
  href: https://artifacts.apis.io/kortext/errors/kortext-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kortext-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kortext/data-model/kortext-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kortext-data-model.yml
- group: design
  href: https://artifacts.apis.io/kortext/lifecycle/kortext-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kortext-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kortext/conformance/kortext-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kortext-conformance.yml
- group: build
  href: https://artifacts.apis.io/kortext/packages/kortext-packages.yml
  title: ''
  type: Packages
  url: packages/kortext-packages.yml
- group: agent
  href: https://artifacts.apis.io/kortext/llms/kortext-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kortext-llms.txt
- group: other
  href: https://artifacts.apis.io/kortext/overlays/kortext-labs-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kortext-labs-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/kortext/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/kortext/plans/kortext-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kortext-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kortext/rate-limits/kortext-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kortext-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/kortext/changelog/kortext-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kortext-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://kortext.com/blog/platform-updates/
- group: other
  title: ''
  type: Accessibility
  url: https://kortext.com/us/accessibility-commitment-statement/
- group: other
  title: ''
  type: CookiePolicy
  url: https://kortext.com/us/cookie-policy/
- group: commercial
  href: https://artifacts.apis.io/kortext/terms/kortext-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kortext-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kortext/privacy/kortext-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kortext-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kortext/eligibility/kortext-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kortext-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kortext/ai-preferences/kortext-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kortext-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kortext/data-license/kortext-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kortext-data-license.yml
created: '2026-08-23'
description: Kortext is a UK-headquartered digital learning and student engagement company, founded in 2013 and led by CEO James Gray, that supplies etextbooks, course content, AI study tools and learning analytics to higher education institutions in the UK, US, Ireland, Australia and the Middle East. Its platform family covers content delivery and reading (Kortext study, read.kortext.com), the AI-assisted study layer (Kortext study+, Kortext IQ), teaching and reading-list tools (Kortext teach, KeyLinks), library acquisition workflows (Kortext acquire), engagement analytics (Kortext insights) and the unified Kortext fusion content and data layer. Publisher partners include Pearson, Wiley, McGraw Hill, Taylor & Francis, Oxford University Press and Palgrave, and in 2025 Follett Higher Education moved its North American ebook delivery onto Kortext. Institutional integration runs over 1EdTech LTI 1.1 and LTI 1.3 (including Deep Linking) into Blackboard, Moodle, Canvas and other VLEs, plus EDI
  and API integration with library management systems such as Ex Libris Alma. Kortext does not operate a public developer portal; its production APIs are authenticated and undocumented publicly, and the only openly published machine-readable contract is the OpenAPI 3.1 description of its AI "labs" study-tools API.
finops:
- has_sources: true
  method: derived
  name: Kortext Finops
  primary_unit: ''
  service_category: ''
  slug: kortext-finops
  template: true
image: https://kortext.com/us/wp-content/uploads/2024/07/Kortext-White-EST-logo-transparent-980x255.png
layout: provider
modified: '2026-10-06'
name: Kortext
nav: Providers
network: true
overview: 'Kortext publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Chat API, Content API, Health Checks API, and 7 more. Tagged areas include Education, EdTech, Higher Education, Digital Textbooks, and Learning Analytics.


  The Kortext catalog on APIs.io includes 1 Spectral governance ruleset.


  Kortext''s developer surface includes documentation, API reference, support, engineering blog, signup flow, getting-started guide, authentication, and 30 more developer resources.'
plans:
- name: Kortext Plans Pricing
  plan_count: 0
  slug: kortext-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Kortext Rate Limits
  slug: kortext-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Kortext API Rules
  rule_count: 48
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 10
  slug: kortext-rules
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 18.4
      score: 25.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.2
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 54.2
    developer_ergonomics: 57.6
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 46.2
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 25.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kortext/kortext-2026-09-02T150138.png
security:
- kind: authentication
  name: Kortext Authentication
  slug: kortext-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kortext Domain Security
  slug: kortext-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: kortext-quiz-a-textbook
  slug: kortext-quiz-a-textbook
  url: https://artifacts.apis.io/kortext/skills/kortext-quiz-a-textbook.md
- name: kortext-study-artifacts-from-content
  slug: kortext-study-artifacts-from-content
  url: https://artifacts.apis.io/kortext/skills/kortext-study-artifacts-from-content.md
slug: kortext
tags:
- Education
- EdTech
- Higher Education
- Digital Textbooks
- Learning Analytics
- Artificial Intelligence
- Content Delivery
- LTI
- Library
- Student Engagement
- Publishing
website: https://kortext.com/
---
