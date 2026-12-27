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
    auth_clarity: bearer
    cli: quarter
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Alpha REST API for Google's Jules autonomous coding agent. Exposes Sources (connected GitHub repositories), Sessions (units of work against a source with a prompt and optional plan-approval workflow),
  name: Jules API
  slug: jules-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/jules-google/security/jules-google-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jules-google-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jules.google
- group: other
  title: ''
  type: WebApp
  url: https://jules.google.com
- group: docs
  title: ''
  type: Documentation
  url: https://jules.google/docs/
- group: docs
  title: ''
  type: APIDocumentation
  url: https://developers.google.com/jules/api
- group: docs
  title: ''
  type: APIReference
  url: https://developers.google.com/jules/api/reference/rest
- group: build
  title: ''
  type: CLI
  url: https://jules.google/docs/cli/reference/
- group: build
  title: ''
  type: CLIExamples
  url: https://jules.google/docs/cli/examples/
- group: build
  title: ''
  type: GeminiCLIExtension
  url: https://github.com/gemini-cli-extensions/jules
- group: commercial
  title: ''
  type: Pricing
  url: https://jules.google/#pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.google/technology/google-labs/jules/
- group: other
  title: ''
  type: Announcement
  url: https://developers.googleblog.com/en/meet-jules-tools-a-command-line-companion-for-googles-async-coding-agent/
- group: other
  title: ''
  type: GoogleLabs
  url: https://labs.google
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: other
  title: ''
  type: Company
  url: https://about.google
- group: commercial
  href: https://artifacts.apis.io/jules-google/terms/jules-google-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jules-google-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jules-google/privacy/jules-google-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jules-google-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jules-google/eligibility/jules-google-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jules-google-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jules-google/ai-preferences/jules-google-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jules-google-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jules-google/data-license/jules-google-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jules-google-data-license.yml
created: '2026-05-24'
description: 'Jules is Google''s autonomous, asynchronous AI coding agent, developed inside Google Labs and powered by the Gemini family of models (currently Gemini 2.5 Pro on the free tier and Gemini 3 Pro on paid tiers). Jules connects to a user''s GitHub repositories, clones the target repo into a sandboxed Google Cloud VM, generates a multi-step plan, and then executes coding tasks such as bug fixes, refactors, dependency bumps, test authoring, and small feature builds, ultimately opening a pull request for human review. Jules ships three surfaces beyond the web app at jules.google.com: a documented REST API in alpha at jules.googleapis.com/v1alpha (Sources, Sessions, Activities) authenticated via X-Goog-Api-Key, a lightweight CLI called Jules Tools installable via npm, and a Gemini CLI extension that exposes Jules as a /jules slash command. Access is gated to Google account holders and the API is experimental. Jules is sold as part of the Google AI subscription bundles, with a free
  introductory plan (15 tasks/day, 3 concurrent), Google AI Pro at $19.99/month (100 tasks/day, 15 concurrent, Gemini 3 Pro), and Google AI Ultra at $124.99/month (300 tasks/day, 60 concurrent, priority Gemini 3 Pro access).'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jules-google.png
layout: provider
modified: '2026-05-24'
name: Jules
nav: Providers
network: true
overview: 'Jules is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Coding Agents, Autonomous Agent, Asynchronous Agent, and Developer Tools.


  Jules'' developer surface includes documentation, API reference, CLI, pricing, engineering blog, and 16 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 21.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.45
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 21.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jules-google/jules-google-2026-06-20T183823.png
security:
- kind: domain-security
  name: Jules Domain Security
  slug: jules-google-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jules-google
tags:
- Artificial Intelligence
- Coding Agents
- Autonomous Agent
- Asynchronous Agent
- Developer Tools
- Code Generation
- Pull Requests
- GitHub
- Gemini
- Google Labs
- Software Development Lifecycle
- DevOps
website: https://jules.google
---
