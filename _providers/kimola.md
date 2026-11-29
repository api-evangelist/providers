---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.4
  scored_at: '2026-11-28'
api_count: 2
apis:
- description: REST API for presets (pre-trained classification and entity-extraction models), research reports and their analyses, feedback feeds, query consumption, and subscription usage. Authenticated with an HT
  name: Kimola API
  slug: kimola-api
- description: Text-classification API that runs text against custom and pre-built models and returns matching tags with probabilities (batch up to 100 per request), with multi-language results via ISO 639-1 codes.
  name: Kimola Cognitive API
  slug: kimola-cognitive-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/kimola/plans/kimola-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kimola-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/kimola/security/kimola-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kimola-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kimola.com
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Kimola/api
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/Kimola/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kimola
- group: operate
  title: ''
  type: Support
  url: https://kimola.com/support
- group: company
  title: ''
  type: Blog
  url: https://kimola.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://kimola.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://kimola.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://kimola.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kimola.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kimola.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kimola.com/
- group: build
  href: https://artifacts.apis.io/kimola/packages/kimola-packages.yml
  title: ''
  type: Packages
  url: packages/kimola-packages.yml
- group: build
  href: https://artifacts.apis.io/kimola/packages/kimola-packages.yml
  title: ''
  type: SDKs
  url: packages/kimola-packages.yml
- group: auth
  href: https://artifacts.apis.io/kimola/authentication/kimola-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kimola-authentication.yml
- group: design
  href: https://artifacts.apis.io/kimola/errors/kimola-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/kimola-error-codes.yml
- group: design
  href: https://artifacts.apis.io/kimola/lifecycle/kimola-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kimola-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kimola/conventions/kimola-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kimola-conventions.yml
- group: design
  href: https://artifacts.apis.io/kimola/conformance/kimola-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kimola-conformance.yml
- group: design
  href: https://artifacts.apis.io/kimola/data-model/kimola-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kimola-data-model.yml
- group: build
  href: https://artifacts.apis.io/kimola/examples/kimola-cognitive-examples.yml
  title: ''
  type: Examples
  url: examples/kimola-cognitive-examples.yml
- group: agent
  href: https://artifacts.apis.io/kimola/mcp/kimola-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kimola-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kimola/llms/kimola-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kimola-llms.txt
- group: agent
  href: https://artifacts.apis.io/kimola/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/kimola/terms/kimola-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kimola-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kimola/privacy/kimola-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kimola-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kimola/eligibility/kimola-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kimola-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kimola/ai-preferences/kimola-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kimola-ai-preferences.yml
created: '2026-07-17'
description: Kimola is a market research automation platform that turns customer feedback into research insights. It tracks feedback from social media, reviews, and direct uploads; analyzes it with AI to detect themes, sentiment, and patterns across 30+ languages; and generates executive summaries, customer personas, pain points, and journey maps. Kimola exposes a public REST API for presets (pre-trained classification and entity-extraction models), reports, feedback feeds, query consumption, and subscription usage, plus the Kimola Cognitive API for running text through custom and pre-built classification models and returning tagged predictions with probabilities. Official Python, Node.js, and C# SDKs are published. Kimola is backed by 500 Global.
image: https://kimola.com/images/kimola-og.webp
layout: provider
modified: '2026-07-19'
name: Kimola
nav: Providers
network: true
overview: 'Kimola is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Market Research, Customer Feedback, Text Analytics, and Sentiment Analysis.


  Kimola''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, authentication, and 23 more developer resources.'
plans:
- name: Kimola Plans Pricing
  plan_count: 5
  slug: kimola-plans-pricing
random_paper: 13
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 15.1
      score: 17.3
      weight: 0.15
    base: 35.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.13
  coverage:
    artifact_dirs: 24
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 4.5
    contract_quality: 7.8
    developer_ergonomics: 44.6
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 36.1
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kimola/kimola-2026-07-25T223754.png
security:
- kind: authentication
  name: Kimola Authentication
  slug: kimola-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kimola Domain Security
  slug: kimola-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Classify customer feedback with a Kimola model
  slug: kimola-classify-feedback
- name: Read research insights from a Kimola feed and report
  slug: kimola-read-report-insights
slug: kimola
tags:
- Company
- Market Research
- Customer Feedback
- Text Analytics
- Sentiment Analysis
- Natural Language Processing
- Consumer Insights
- Machine Learning
- Artificial Intelligence
website: https://kimola.com
---
