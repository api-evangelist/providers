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
  - '{''url'': ''https://lang.ai'', ''status'': 301, ''note'': ''declared website redirects to https://capacity.com/lang/?company=lang.ai — a different registrable domain (lang.ai -> capacity.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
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
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Lang.ai Agentic Access
  operation_count: 5
  slug: langai-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 2
apis:
- baseURL: https://company.lang.ai/api/v1
  baseurl_source: declared
  description: Analyze and save documents against a project.
  name: Lang.ai Documents API
  phrasing_intents:
  - id: analyzeDocument
    intent: Classify text without saving it
    question: How do I get a classification for a document without saving it?
  - id: saveDocument
    intent: Save and classify a document
    question: How do I save a document into a project and get its classification back?
  phrasing_ops: 2
  slug: langai-documents-api
- baseURL: https://company.lang.ai/api/v1
  baseurl_source: declared
  description: Create and inspect classification projects and their tags.
  name: Lang.ai Projects API
  phrasing_intents:
  - id: createProject
    intent: Create a project from a dataset
    question: How do I upload a dataset as a new project?
  - id: listProjects
    intent: List my projects
    question: Which projects have I created?
  - id: getProjectTags
    intent: List tags on a project
    question: What tags are set on a project?
  phrasing_ops: 3
  slug: langai-projects-api
artifact_total: 15
collections:
- collection_type: open
  name: Lang.ai Documents API
  slug: open-langai-documents-api
- collection_type: open
  name: Lang.ai Documents Projects API
  slug: open-langai-projects-api
common:
- group: agent
  href: https://artifacts.apis.io/langai/agentic-access/langai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/langai-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://lang.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.lang.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lang.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lang.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lang.ai/#workflow
- group: operate
  title: ''
  type: Support
  url: https://help.lang.ai/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.lang.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lang-ai
- group: company
  title: ''
  type: Blog
  url: https://capacity.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://capacity.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://capacity.com/lang/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://capacity.com/website-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://capacity.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.capacity.com/
- group: auth
  title: ''
  type: Compliance
  url: https://capacity.com/security/
- group: auth
  href: https://artifacts.apis.io/langai/authentication/langai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/langai-authentication.yml
- group: design
  href: https://artifacts.apis.io/langai/conventions/langai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/langai-conventions.yml
- group: design
  href: https://artifacts.apis.io/langai/conventions/langai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/langai-conventions.yml
- group: design
  href: https://artifacts.apis.io/langai/errors/langai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/langai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/langai/lifecycle/langai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/langai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/langai/conformance/langai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/langai-conformance.yml
- group: design
  href: https://artifacts.apis.io/langai/data-model/langai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/langai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/langai/mcp/langai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/langai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/langai/llms/langai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/langai-llms.txt
- group: agent
  href: https://artifacts.apis.io/langai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/langai/overlays/langai-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/langai-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/langai/security/langai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/langai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/langai/security/langai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/langai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/langai/security/langai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/langai-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/langai/changelog/langai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/langai-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://roadmap.lang.ai/changelog
- group: operate
  title: ''
  type: Roadmap
  url: https://roadmap.lang.ai/
- group: commercial
  href: https://artifacts.apis.io/langai/plans/langai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/langai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/langai/rate-limits/langai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/langai-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/langai/examples/langai-request-examples.yml
  title: ''
  type: Examples
  url: examples/langai-request-examples.yml
- group: build
  href: https://artifacts.apis.io/langai/packages/langai-packages.yml
  title: ''
  type: Packages
  url: packages/langai-packages.yml
created: '2026-07-17'
description: 'Lang.ai is a conversation-intelligence platform that turns unstructured customer interactions — support tickets, chatbot messages, emails and calls — into structured intents, features and tags. Its unsupervised algorithm ingests a dataset of customer text, automatically extracts the intents and features it finds, and lets teams group those into tags that form a custom classifier for any language, industry or business case. A small REST API then applies that classifier in real time: create a project from a CSV dataset, list projects and their tags, analyze a document to get back its matched tags and intents, and save documents with arbitrary metadata for dashboard reporting. Lang.ai was founded in Spain, backed by 500 Global, and is now part of Capacity, whose AI support-automation platform absorbed Lang.ai''s conversation intelligence.'
finops:
- has_sources: true
  method: derived
  name: Lang.ai Finops
  primary_unit: ''
  service_category: ''
  slug: langai-finops
  template: true
image: https://docs.lang.ai/images/logo-lang.svg
layout: provider
modified: '2026-08-14'
name: Lang.ai
nav: Providers
network: true
overview: 'Lang.ai is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Documents API and Projects API. Tagged areas include Company, Artificial Intelligence, Machine Learning, Natural Language Processing, and Conversation Intelligence.


  The Lang.ai catalog on APIs.io includes 1 Spectral governance ruleset.


  Lang.ai''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 30 more developer resources.'
plans:
- name: Lang.ai Plans Pricing
  plan_count: 3
  slug: langai-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Lang.ai Rate Limits
  slug: langai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Lang.ai API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 2
  slug: langai-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.4
  coverage:
    artifact_dirs: 34
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 21.3
    developer_ergonomics: 51.7
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 48.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/langai/langai-2026-07-25T224513.png
security:
- kind: authentication
  name: Lang.ai Authentication
  slug: langai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lang.ai Domain Security
  slug: langai-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: vulnerability-disclosure
  name: Lang.ai Vulnerability Disclosure
  slug: langai-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Lang.ai Trust Center
  slug: langai-trust-center
  summary_line: SOC 2 Type II, HIPAA, GDPR
skill_count: 2
skills:
- name: Build a Lang.ai classifier from a dataset
  slug: langai-build-classifier
  url: https://artifacts.apis.io/langai/skills/langai-build-classifier.md
- name: Classify and store customer interactions
  slug: langai-classify-and-store
  url: https://artifacts.apis.io/langai/skills/langai-classify-and-store.md
slug: langai
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Natural Language Processing
- Conversation Intelligence
- Customer Service
- Text Classification
- Analytics
- Customer Experience
website: https://lang.ai
---
