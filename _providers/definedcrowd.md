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
  - '{''url'': ''https://www.definedcrowd.com/'', ''status'': 302, ''note'': ''declared website redirects to https://defined.ai/ — a different registrable domain (definedcrowd.com -> defined.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
  score: 26.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Defined.ai (DefinedCrowd) Agentic Access
  operation_count: 29
  slug: definedcrowd-agentic-access
  summary_line: 29 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.production-na01.definedcrowd.com
  baseurl_source: declared
  description: The result file is created after the project is completed and is referred to as deliverables. The file contains contributor metadata for completed input units.
  name: Defined.ai (DefinedCrowd) Deliverables API
  slug: definedcrowd-deliverables-api
- baseURL: https://api.production-na01.definedcrowd.com
  baseurl_source: declared
  description: Each input unit is a single component of work done by the contributors. There are several types of units – audio, text, and image. In a given project, all units should have the same structure. The inp
  name: Defined.ai (DefinedCrowd) Input Units API
  slug: definedcrowd-input-units-api
- baseURL: https://api.production-na01.definedcrowd.com
  baseurl_source: declared
  description: Jobs are how your data (input units) connects the project with our contributors. Each job has data, instructions, and customizable parameters, which then convert inputs to outputs. Parameters are cust
  name: Defined.ai (DefinedCrowd) Jobs API
  slug: definedcrowd-jobs-api
- baseURL: https://api.production-na01.definedcrowd.com
  baseurl_source: declared
  description: Aggregate ratings on the "intelligibility" and "naturalness" of utterances.
  name: Defined.ai (DefinedCrowd) Mean Opinion Score API
  slug: definedcrowd-mean-opinion-score-api
- baseURL: https://api.production-na01.definedcrowd.com
  baseurl_source: declared
  description: Informally, projects can be viewed as configurable packages that process sets of Input Units. The project’s template determines how the Input Units are processed. Projects can be retrieved and managed
  name: Defined.ai (DefinedCrowd) Project Management API
  slug: definedcrowd-project-management-api
- baseURL: https://api.production-na01.definedcrowd.com
  baseurl_source: declared
  description: Confirm audio meets pronunciation standards.
  name: Defined.ai (DefinedCrowd) Pronunciation Validation API
  slug: definedcrowd-pronunciation-validation-api
- baseURL: https://api.production-na01.definedcrowd.com
  baseurl_source: declared
  description: Subscribe to automatic notifications for specific email addresses. Email notifications are sent for events that happen during the life cycle of the project. <small> By using this service, the user ful
  name: Defined.ai (DefinedCrowd) Subscriptions API
  slug: definedcrowd-subscriptions-api
- baseURL: https://api.production-na01.definedcrowd.com
  baseurl_source: declared
  description: 'Several of the Workflow Templates offer the ability to set a language / country code. These configurations instruct Defined.ai to use our human intelligence Contributors that speak and / or reside in '
  name: Defined.ai (DefinedCrowd) Supported Languages API
  slug: definedcrowd-supported-languages-api
artifact_total: 22
collections:
- collection_type: open
  name: Defined.ai Deliverables API
  slug: open-definedcrowd-deliverables-api
- collection_type: open
  name: Defined.ai Deliverables Input Units API
  slug: open-definedcrowd-input-units-api
- collection_type: open
  name: Defined.ai Deliverables Jobs API
  slug: open-definedcrowd-jobs-api
- collection_type: open
  name: Defined.ai Deliverables Mean Opinion Score API
  slug: open-definedcrowd-mean-opinion-score-api
- collection_type: open
  name: Defined.ai Deliverables Project Management API
  slug: open-definedcrowd-project-management-api
- collection_type: open
  name: Defined.ai Deliverables Pronunciation Validation API
  slug: open-definedcrowd-pronunciation-validation-api
- collection_type: open
  name: Defined.ai Deliverables Subscriptions API
  slug: open-definedcrowd-subscriptions-api
- collection_type: open
  name: Defined.ai Deliverables Supported Languages API
  slug: open-definedcrowd-supported-languages-api
common:
- group: auth
  href: https://artifacts.apis.io/definedcrowd/security/definedcrowd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/definedcrowd-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/definedcrowd/agentic-access/definedcrowd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/definedcrowd-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/definedcrowd/authentication/definedcrowd-authentication.yml
  title: ''
  type: Authentication
  url: authentication/definedcrowd-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.definedcrowd.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.definedcrowd.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.definedcrowd.com/
- group: company
  title: ''
  type: Blog
  url: https://defined.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://defined.ai/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://defined.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://defined.ai/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://enterprise.definedcrowd.com
- group: agent
  title: ''
  type: LLMsTxt
  url: https://defined.ai/llms.txt
- group: design
  href: https://artifacts.apis.io/definedcrowd/errors/definedcrowd-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/definedcrowd-problem-types.yml
- group: design
  href: https://artifacts.apis.io/definedcrowd/conventions/definedcrowd-conventions.yml
  title: ''
  type: Conventions
  url: conventions/definedcrowd-conventions.yml
- group: design
  href: https://artifacts.apis.io/definedcrowd/data-model/definedcrowd-data-model.yml
  title: ''
  type: DataModel
  url: data-model/definedcrowd-data-model.yml
- group: agent
  href: https://artifacts.apis.io/definedcrowd/mcp/definedcrowd-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/definedcrowd-mcp.yml
- group: other
  href: https://artifacts.apis.io/definedcrowd/overlays/definedcrowd-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/definedcrowd-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/definedcrowd/conformance/definedcrowd-conformance.yml
  title: ''
  type: Conformance
  url: conformance/definedcrowd-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://defined.ai/about-us
- group: design
  href: https://artifacts.apis.io/definedcrowd/lifecycle/definedcrowd-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/definedcrowd-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/definedcrowd/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/definedcrowd/terms/definedcrowd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/definedcrowd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/definedcrowd/privacy/definedcrowd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/definedcrowd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/definedcrowd/compliance/definedcrowd-compliance.yml
  title: ''
  type: Attestations
  url: compliance/definedcrowd-compliance.yml
- group: other
  href: https://artifacts.apis.io/definedcrowd/eligibility/definedcrowd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/definedcrowd-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/definedcrowd/ai-preferences/definedcrowd-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/definedcrowd-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/definedcrowd/data-license/definedcrowd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/definedcrowd-data-license.yml
created: '2026-07-17'
description: Defined.ai (formerly DefinedCrowd) is an AI training data platform and marketplace founded in 2015 by Daniela Braga, headquartered in Seattle with offices in Lisbon, Porto, and Tokyo. It provides ready-to-use datasets across speech, text, image, video, and multimodal, plus custom data collection, annotation, machine translation, conversational AI, LLM fine-tuning, and data and model evaluation services sourced from a global community of 1.6M+ vetted contributors across 150+ markets and 500+ languages, dialects, and locales. The Defined.ai Public API (v2.0) lets enterprise customers manage projects programmatically — create Mean Opinion Score and Pronunciation Validation projects, upload input units, configure supported languages, track project status and errors, manage jobs, retrieve deliverables, and subscribe to notifications. Data provenance and compliance are backed by ISO 27001, ISO 27701, ISO 42001, GDPR, and HIPAA.
image: https://defined.ai/favicon.ico
layout: provider
modified: '2026-07-18'
name: Defined.ai (DefinedCrowd)
nav: Providers
network: true
overview: 'Defined.ai (DefinedCrowd) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Deliverables API, Input Units API, Jobs API, and 5 more. Tagged areas include Company, AI Training Data, Data Marketplace, Machine Learning, and Data Annotation.


  The Defined.ai (DefinedCrowd) catalog on APIs.io includes 1 Spectral governance ruleset.


  Defined.ai (DefinedCrowd)''s developer surface includes authentication, documentation, engineering blog, support, signup flow, and 22 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Defined.ai (DefinedCrowd) API Rules
  rule_count: 58
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 6
  slug: definedcrowd-rules
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.18
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 55.6
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 43.2
  provenance:
    agentic_access: derived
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
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/definedcrowd/definedcrowd-2026-07-25T211622.png
security:
- kind: authentication
  name: Defined.ai (DefinedCrowd) Authentication
  slug: definedcrowd-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Defined.ai (DefinedCrowd) Domain Security
  slug: definedcrowd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Retrieve deliverables and manage notifications
  slug: definedcrowd-deliverables-and-notifications
  url: https://artifacts.apis.io/definedcrowd/skills/definedcrowd-deliverables-and-notifications.md
- name: Run a Mean Opinion Score project
  slug: definedcrowd-mean-opinion-score-project
  url: https://artifacts.apis.io/definedcrowd/skills/definedcrowd-mean-opinion-score-project.md
slug: definedcrowd
tags:
- Company
- AI Training Data
- Data Marketplace
- Machine Learning
- Data Annotation
- Speech Data
- Natural Language Processing
- Crowdsourcing
- Artificial Intelligence
website: https://www.definedcrowd.com/
---
