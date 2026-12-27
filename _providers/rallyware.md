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
    error_semantics: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Rallyware tenant API — identity, task programs, tasks and task units, unit results, badges and KPIs for a customer's field organization. A JSON-LD / Hydra REST API on API Platform (Symfony), secur
  name: Rallyware Platform API
  slug: rallyware-platform-api
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/rallyware/security/rallyware-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rallyware-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://www.rallyware.com/
- group: company
  title: ''
  type: Blog
  url: https://www.rallyware.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.rallyware.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rallyware.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rallyware.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.rallyware.com/security-2
- group: auth
  title: ''
  type: Compliance
  url: https://www.rallyware.com/security-2
- group: auth
  href: https://artifacts.apis.io/rallyware/security/rallyware-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rallyware-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rallyware/security/rallyware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rallyware-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/rallyware/llms/rallyware-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rallyware-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rallyware
- group: build
  href: https://artifacts.apis.io/rallyware/packages/rallyware-packages.yml
  title: ''
  type: Packages
  url: packages/rallyware-packages.yml
- group: build
  href: https://artifacts.apis.io/rallyware/packages/rallyware-packages.yml
  title: ''
  type: SDKs
  url: packages/rallyware-packages.yml
- group: design
  href: https://artifacts.apis.io/rallyware/components/rallyware-components.yml
  title: ''
  type: Components
  url: components/rallyware-components.yml
- group: auth
  href: https://artifacts.apis.io/rallyware/authentication/rallyware-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rallyware-authentication.yml
- group: design
  href: https://artifacts.apis.io/rallyware/conventions/rallyware-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rallyware-conventions.yml
- group: design
  href: https://artifacts.apis.io/rallyware/data-model/rallyware-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rallyware-data-model.yml
- group: design
  href: https://artifacts.apis.io/rallyware/errors/rallyware-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rallyware-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rallyware/lifecycle/rallyware-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rallyware-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rallyware/conformance/rallyware-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rallyware-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/rallyware/plans/rallyware-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rallyware-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rallyware/rate-limits/rallyware-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rallyware-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/rallyware/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/rallyware/terms/rallyware-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rallyware-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rallyware/privacy/rallyware-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rallyware-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rallyware/eligibility/rallyware-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rallyware-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rallyware/ai-preferences/rallyware-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rallyware-ai-preferences.yml
created: '2026-07-17'
description: Rallyware is an AI-powered sales performance and workforce enablement platform that guides distributed sellers, distributors, and field teams toward the next best action using real-time performance data, adaptive learning, gamification, and behavioral insights. It replaces fragmented enablement tools with a single orchestration system for large field and direct-selling organizations, and markets open APIs and pre-built connectors for CRM, POS, WFM, inventory, and HR systems. Rallyware runs a production REST API — JSON-LD/Hydra over API Platform, secured with OAuth2 — but does not publish it. There is no developer portal, no API reference and no OpenAPI, and the API is deployed one tenant per host and provisioned under an enterprise contract. The only public, machine-readable description of that API is Rallyware's own React Native SDK on npm, which ships the API client, its OAuth2 auth strategies, and an embeddable component library; the artifacts in this repository are derived
  from it.
image: https://www.rallyware.com/wp-content/uploads/2026/03/featured-image.png
layout: provider
modified: '2026-08-14'
name: Rallyware
nav: Providers
network: true
overview: 'Rallyware is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales Enablement, Workforce Enablement, Learning and Development, and Performance Management.


  Rallyware''s developer surface includes engineering blog, support, authentication, and 25 more developer resources.'
plans:
- name: Rallyware Plans Pricing
  plan_count: 0
  slug: rallyware-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Rallyware Rate Limits
  slug: rallyware-rate-limits
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 23.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.77
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 27.3
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 26.8
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rallyware/rallyware-2026-09-02T152836.png
security:
- kind: authentication
  name: Rallyware Authentication
  slug: rallyware-authentication
  summary_line: oauth2/http · 4 schemes
- kind: domain-security
  name: Rallyware Domain Security
  slug: rallyware-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Rallyware Vulnerability Disclosure
  slug: rallyware-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Rallyware Trust Center
  slug: rallyware-trust-center
  summary_line: SOC 2, GDPR
skill_count: 2
skills:
- name: Authenticate against a Rallyware tenant and page a collection
  slug: rallyware-authenticate-and-page
  url: https://artifacts.apis.io/rallyware/skills/rallyware-authenticate-and-page.md
- name: Drive a Rallyware task from assignment to completion
  slug: rallyware-complete-a-task
  url: https://artifacts.apis.io/rallyware/skills/rallyware-complete-a-task.md
slug: rallyware
tags:
- Company
- Sales Enablement
- Workforce Enablement
- Learning and Development
- Performance Management
- Gamification
- Direct Selling
- Enterprise Software
website: https://www.rallyware.com/
---
