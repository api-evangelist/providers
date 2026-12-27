---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/remnote/security/remnote-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remnote-domain-security.yml
- group: build
  href: https://artifacts.apis.io/remnote/packages/remnote-packages.yml
  title: ''
  type: Packages
  url: packages/remnote-packages.yml
- group: build
  href: https://artifacts.apis.io/remnote/packages/remnote-packages.yml
  title: ''
  type: SDKs
  url: packages/remnote-packages.yml
- group: agent
  href: https://artifacts.apis.io/remnote/llms/remnote-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/remnote-llms.txt
- group: design
  href: https://artifacts.apis.io/remnote/lifecycle/remnote-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/remnote-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/remnote/changelog/remnote-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/remnote-changelog.yml
- group: company
  title: ''
  type: Website
  url: https://www.remnote.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://plugins.remnote.com/
- group: docs
  title: ''
  type: Documentation
  url: https://plugins.remnote.com/
- group: docs
  title: ''
  type: APIReference
  url: https://plugins.remnote.com/api/modules
- group: start
  title: ''
  type: GettingStarted
  url: https://plugins.remnote.com/getting-started/quick_start_guide
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.remnote.com/
- group: company
  title: ''
  type: Blog
  url: https://www.remnote.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/remnoteio
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.remnote.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://plugins.remnote.com/CHANGELOG
- group: commercial
  title: ''
  type: Pricing
  url: https://www.remnote.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.remnote.com/sign_up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.remnote.com/terms_of_service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.remnote.com/privacy_policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.remnote.com
- group: docs
  title: MCP Documentation
  type: MCPDocumentation
  url: https://help.remnote.com/en/articles/16424066-connecting-ai-agents-to-remnote-with-mcp
- group: commercial
  href: https://artifacts.apis.io/remnote/terms/remnote-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/remnote-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/remnote/privacy/remnote-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/remnote-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/remnote/eligibility/remnote-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/remnote-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/remnote/ai-preferences/remnote-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/remnote-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/remnote/data-license/remnote-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/remnote-data-license.yml
created: '2026-07-17'
description: RemNote is an AI-powered note-taking, spaced-repetition, and PDF-annotation study platform founded at MIT and backed by General Catalyst, used by over a million students to take notes, generate flashcards, annotate PDFs and slides, and study with an integrated spaced-repetition queue and AI tutor. For developers, RemNote exposes a first-party front-end Plugin SDK (@remnote/plugin-sdk) — a React-first, sandboxed extension platform with a Rem API, hooks, widgets, and virtual embeds — rather than a hosted backend REST API. Plugins run either sandboxed in an iframe or natively on the main thread, with scoped access at the Rem, Document, and Powerup level, and are published through an in-app plugin marketplace after a code-review process.
image: https://www.remnote.com/favicon.ico
layout: provider
modified: '2026-09-06'
name: Remnote
nav: Providers
network: true
overview: 'Remnote is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Note Taking, Knowledge Management, Spaced Repetition, and Flashcards.


  Remnote''s developer surface includes changelog, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 20 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 18.4
      score: 5.5
      weight: 0.15
    base: 27.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.18
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 55.4
    operational_transparency: 38.1
  previous_composite: 25.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/remnote/remnote-2026-09-02T153349.png
security:
- kind: domain-security
  name: Remnote Domain Security
  slug: remnote-domain-security
  summary_line: TLSv1.3 · DMARC
slug: remnote
tags:
- Company
- Note Taking
- Knowledge Management
- Spaced Repetition
- Flashcards
- Education
- Productivity
- Plugin SDK
- Artificial Intelligence
- Learning
website: https://www.remnote.com
---
