---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Lingo.dev Agentic Access
  operation_count: 7
  slug: lingo-dev-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- description: Open-source command-line tool that localizes JSON, YAML, Markdown, CSV, and PO files in one command, tracking a lockfile so only new or changed content is processed. Connects to the Lingo.dev engine b
  name: Lingo.dev CLI
  slug: cli
- description: Open-source build-time React localization. The Compiler detects translatable strings and generates localized variants at build time without i18n wrappers, translation keys, or t() function calls, usin
  name: Lingo.dev Compiler
  slug: compiler
- baseURL: https://api.lingo.dev
  baseurl_source: declared
  description: The Account API from Lingo.dev — 1 operation(s) for account.
  name: Lingo.dev Account API
  phrasing_intents:
  - id: whoami
    intent: Get the account behind my API key
    question: Which account does my API key belong to?
  phrasing_ops: 1
  slug: lingo-dev-account-api
- baseURL: https://api.lingo.dev
  baseurl_source: declared
  description: The Asynchronous API from Lingo.dev — 2 operation(s) for asynchronous.
  name: Lingo.dev Asynchronous API
  phrasing_intents:
  - id: createLocalizationJobGroup
    intent: Submit content for localization to many locales
    question: How do I translate a document into several languages at once?
  - id: listLocalizationJobs
    intent: List localization jobs
    question: Which localization jobs have I submitted?
  - id: getLocalizationJobGroup
    intent: Check a localization job group's status
    question: Has each locale finished translating my content?
  phrasing_ops: 3
  slug: lingo-dev-asynchronous-api
- baseURL: https://api.lingo.dev
  baseurl_source: declared
  description: The Synchronous API from Lingo.dev — 3 operation(s) for synchronous.
  name: Lingo.dev Synchronous API
  phrasing_intents:
  - id: localize
    intent: Translate key-value content into a locale
    question: How do I translate a JSON object of strings from English into French?
  - id: recognize
    intent: Detect the language of a text string
    question: How do I tell which language a customer's message is in?
  - id: estimate
    intent: Estimate the cost of localizing content
    question: How many tokens will localizing this content cost?
  phrasing_ops: 3
  slug: lingo-dev-synchronous-api
artifact_total: 17
collections:
- collection_type: open
  name: Lingo.dev Engine Account API
  slug: open-lingo-dev-account-api
- collection_type: open
  name: Lingo.dev Engine Account Asynchronous API
  slug: open-lingo-dev-asynchronous-api
- collection_type: open
  name: Lingo.dev Engine Account Synchronous API
  slug: open-lingo-dev-synchronous-api
- collection_type: open
  name: Lingo.dev Engine API
  slug: open-lingo-dev
common:
- group: other
  href: https://artifacts.apis.io/lingo-dev/capabilities/lingo-dev-capability-edges.yml
  title: Lingo.dev Business Capability Map
  type: CapabilityMap
  url: capabilities/lingo-dev-capability-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://lingo.dev/en/pricing
- group: agent
  href: https://artifacts.apis.io/lingo-dev/agentic-access/lingo-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lingo-dev-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lingo-dev/security/lingo-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lingo-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lingo-dev/security/lingo-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lingo-dev-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lingo-dev/authentication/lingo-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lingo-dev-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lingodotdev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lingodotdev
- group: company
  title: ''
  type: Website
  url: https://lingo.dev
- group: docs
  title: ''
  type: Documentation
  url: https://lingo.dev/en/docs
- group: commercial
  href: https://artifacts.apis.io/lingo-dev/plans/lingo-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lingo-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lingo-dev/rate-limits/lingo-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lingo-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lingo-dev/finops/lingo-dev-finops.yml
  title: ''
  type: FinOps
  url: finops/lingo-dev-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://lingo.dev/en/blog
created: '2026-06-21'
description: Lingo.dev (formerly Replexica) is an AI localization platform for software teams. Its hosted Localization Engine exposes a Bearer/X-API-Key REST API and SDK for translating text, objects, chat messages, HTML, and string arrays while preserving structure, brand voice, and glossaries. Open-source tooling - the CLI and the build-time React Compiler - sits on top of the same engine.
finops:
- has_sources: true
  method: generated
  name: Lingo.dev Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: lingo-dev-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lingo-dev.png
layout: provider
modified: '2026-09-16'
name: Lingo.dev
nav: Providers
network: true
overview: 'Lingo.dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Asynchronous API, Synchronous API, and 2 more. Tagged areas include Artificial Intelligence, Localization, Translation, i18n, and Developer Tools.


  The Lingo.dev catalog on APIs.io includes 1 Spectral governance ruleset.


  Lingo.dev''s developer surface includes pricing, authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Lingo.dev Plans Pricing
  plan_count: 3
  slug: lingo-dev-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: Lingo.dev Rate Limits
  slug: lingo-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Lingo.dev API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: lingo-dev-rules
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.93
  coverage:
    artifact_dirs: 18
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 56.2
    developer_ergonomics: 38.4
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 39.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lingo-dev/lingo-dev-2026-07-25T225242.png
security:
- kind: authentication
  name: Lingo.dev Authentication
  slug: lingo-dev-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Lingo.dev Domain Security
  slug: lingo-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Lingo.dev Vulnerability Disclosure
  slug: lingo-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lingo-dev
tags:
- Artificial Intelligence
- Localization
- Translation
- i18n
- Developer Tools
- Internationalization
website: https://lingo.dev
---
