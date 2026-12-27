---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 132
  human_in_the_loop: 124
  name: Nexad Agentic Access
  operation_count: 281
  slug: nexad-agentic-access
  summary_line: 281 operations · 132 acting · 124 human-in-the-loop
api_count: 2
apis:
- description: Java/Kotlin Android SDK for monetizing apps with native, WebView, chat-message, and modal-overlay ad formats — including contextual ads for AI-chat interfaces. Installed via com.nexad:sdk and initiali
  name: Nexad Android Ads SDK
  slug: nexad-android-ads-sdk
- description: 'The Soku AI platform API (identifies as "NexStudio API"). Powers an autonomous marketing agent across ads, analytics (GA4, GSC, PostHog), SEO hosting, and review-gated writes. Authenticated via OAuth '
  name: Soku (NexStudio) API
  slug: soku-nexstudio-api
artifact_total: 12
common:
- group: commercial
  title: MIT
  type: License
  url: https://github.com/About-Intelligence/soku-cli/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://nex.ad
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.nex.ad
- group: docs
  title: ''
  type: Documentation
  url: https://soku.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nex.ad/docs/android/intro
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nex.ad/docs/android/getting-started
- group: company
  title: ''
  type: Blog
  url: https://soku.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://soku.ai/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://soku.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://soku.ai/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soku.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soku.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://join.slack.com/t/soku-talk/shared_invite/zt-3s9i1a4w7-AWlkU3GAiar3wJM4ToYLEg
- group: build
  title: ''
  type: Integrations
  url: https://soku.ai/integrations
- group: build
  href: https://artifacts.apis.io/nexad/packages/nexad-packages.yml
  title: ''
  type: Packages
  url: packages/nexad-packages.yml
- group: build
  href: https://artifacts.apis.io/nexad/packages/nexad-packages.yml
  title: ''
  type: SDKs
  url: packages/nexad-packages.yml
- group: build
  href: https://artifacts.apis.io/nexad/cli/nexad-cli.yml
  title: ''
  type: CLI
  url: cli/nexad-cli.yml
- group: agent
  href: https://artifacts.apis.io/nexad/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/nexad/mcp/nexad-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nexad-mcp.yml
- group: auth
  href: https://artifacts.apis.io/nexad/authentication/nexad-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nexad-authentication.yml
- group: design
  href: https://artifacts.apis.io/nexad/components/nexad-components.yml
  title: ''
  type: Components
  url: components/nexad-components.yml
- group: design
  href: https://artifacts.apis.io/nexad/lifecycle/nexad-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nexad-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/nexad/changelog/nexad-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nexad-changelog.yml
- group: agent
  href: https://artifacts.apis.io/nexad/llms/nexad-soku-llms.txt
  title: llms.txt (provider-published, verbatim)
  type: LLMsTxt
  url: llms/nexad-soku-llms.txt
- group: agent
  href: https://artifacts.apis.io/nexad/llms/nexad-llms.txt
  title: llms.txt (API Evangelist generated, company-wide)
  type: LLMsTxt
  url: llms/nexad-llms.txt
- group: auth
  href: https://artifacts.apis.io/nexad/security/nexad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexad-domain-security.yml
- group: auth
  title: Security policy (SECURITY.md)
  type: Security
  url: https://github.com/About-Intelligence/soku-cli/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/nexad/security/nexad-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nexad-vulnerability-disclosure.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/About-Intelligence
- group: build
  title: Soku CLI (MIT)
  type: SourceCode
  url: https://github.com/About-Intelligence/soku-cli
- group: agent
  href: https://artifacts.apis.io/nexad/agentic-access/nexad-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nexad-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nexad/conventions/nexad-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nexad-conventions.yml
- group: design
  href: https://artifacts.apis.io/nexad/errors/nexad-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/nexad-error-codes.yml
- group: design
  href: https://artifacts.apis.io/nexad/data-model/nexad-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nexad-data-model.yml
- group: design
  href: https://artifacts.apis.io/nexad/conformance/nexad-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nexad-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/nexad/plans/nexad-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nexad-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nexad/rate-limits/nexad-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nexad-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/nexad/cli/nexad-capabilities.json
  title: Soku CLI capability registry (281 actions)
  type: Capabilities
  url: cli/nexad-capabilities.json
- group: commercial
  href: https://artifacts.apis.io/nexad/terms/nexad-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nexad-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nexad/privacy/nexad-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nexad-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nexad/eligibility/nexad-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nexad-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nexad/ai-preferences/nexad-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nexad-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nexad/data-license/nexad-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nexad-data-license.yml
created: '2026-07-17'
description: 'Nexad (About Intelligence, Inc.) is an AI-native advertising company backed by Andreessen Horowitz, Point72 and Prosus. It ships the Nexad Android Ads SDK — a Java/Kotlin library for embedding contextual, native, WebView, chat-message, and modal-overlay ads directly into mobile and AI-chat applications — and operates Soku AI, an autonomous marketing agent (the NexStudio API at api.soku.ai) that runs and optimizes ad campaigns across Google, Meta, TikTok, and ChatGPT Ads on a 24/7 perceive–decide–act loop with human-in-the-loop approvals. Developers integrate via the Android SDK, the Soku CLI (@soku-ai/cli) for shell-based AI agents such as Claude Code, Codex, and Cursor, an authenticated MCP endpoint at api.soku.ai/mcp, and an open-source marketing skills hub. Nexad publishes no OpenAPI, but it does ship an unusually complete machine-readable substitute: a 281-action capability registry (18 namespaces) in its public MIT-licensed soku-cli repository, where every action declares
  typed inputs, an output shape, a read/write/risk mode and a requires_review flag — 124 of the 281 actions are human-approval-gated at runtime.'
finops:
- has_sources: true
  method: derived
  name: Nexad Finops
  primary_unit: 1,000 credits
  service_category: ''
  slug: nexad-finops
  template: false
image: https://docs.nex.ad/img/logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at api.soku.ai over HTTP.
  name: Nexad MCP Server
  slug: soku
modified: '2026-08-13'
name: Nexad
nav: Providers
network: true
overview: 'Nexad is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Advertising, Marketing, and Marketing Automation.


  Nexad''s developer surface includes documentation, API reference, getting-started guide, engineering blog, changelog, pricing, signup flow, and 36 more developer resources.'
plans:
- name: Nexad Plans Pricing
  plan_count: 10
  slug: nexad-plans-pricing
- name: Nexad Price Estimates
  plan_count: 0
  slug: nexad-price-estimates
random_paper: 8
rate_limits:
- limit_count: 0
  name: Nexad Rate Limits
  slug: nexad-rate-limits
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    base: 44.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.9
  coverage:
    artifact_dirs: 32
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 79.1
    discoverability: 66.7
    operational_transparency: 28.6
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nexad/nexad-2026-08-07T185142.png
security:
- kind: authentication
  name: Nexad Authentication
  slug: nexad-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Nexad Domain Security
  slug: nexad-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nexad Vulnerability Disclosure
  slug: nexad-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 1
skills:
- name: soku
  slug: soku
slug: nexad
tags:
- Company
- Artificial Intelligence
- Advertising
- Marketing
- Marketing Automation
- Contextual Advertising
- Mobile SDK
- Agents
website: https://nex.ad
---
