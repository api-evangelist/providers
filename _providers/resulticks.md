---
access_model:
  confidence: high
  label: Contact sales
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - https://www.resulticks.com/meeting-request.html
  - https://www.go.resul.io/book-a-meeting.html
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Resul (Resulticks) Web API is a JSON REST API served from the https://apis.resu.io base domain, documented publicly at gud.resulticks.com. Its call surface is grouped into six documented categorie
  name: Resul Web API
  slug: resulticks-web-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/resulticks/security/resulticks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resulticks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.resulticks.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.resulticks.com/privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.resulticks.com/terms-and-conditions.html
- group: operate
  title: ''
  type: Support
  url: https://www.resulticks.com/contact-us.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gud.resulticks.com/
- group: docs
  title: ''
  type: Documentation
  url: https://gud.resulticks.com/
- group: docs
  title: ''
  type: APIReference
  url: https://gud.resulticks.com/API-reference/introduction/
- group: start
  title: ''
  type: GettingStarted
  url: https://gud.resulticks.com/Get-started/introduction/
- group: company
  title: ''
  type: Blog
  url: https://www.go.resul.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/resulticks
- group: auth
  href: https://artifacts.apis.io/resulticks/authentication/resulticks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/resulticks-authentication.yml
- group: design
  href: https://artifacts.apis.io/resulticks/conventions/resulticks-conventions.yml
  title: ''
  type: Conventions
  url: conventions/resulticks-conventions.yml
- group: build
  href: https://artifacts.apis.io/resulticks/packages/resulticks-packages.yml
  title: ''
  type: Packages
  url: packages/resulticks-packages.yml
- group: build
  href: https://artifacts.apis.io/resulticks/packages/resulticks-packages.yml
  title: ''
  type: SDKs
  url: packages/resulticks-packages.yml
- group: design
  href: https://artifacts.apis.io/resulticks/components/resulticks-components.yml
  title: ''
  type: Components
  url: components/resulticks-components.yml
- group: design
  href: https://artifacts.apis.io/resulticks/errors/resulticks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/resulticks-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/resulticks/rate-limits/resulticks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/resulticks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/resulticks/plans/resulticks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/resulticks-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/resulticks/lifecycle/resulticks-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/resulticks-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/resulticks/conformance/resulticks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/resulticks-conformance.yml
- group: agent
  href: https://artifacts.apis.io/resulticks/llms/resulticks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/resulticks-llms.txt
- group: commercial
  href: https://artifacts.apis.io/resulticks/terms/resulticks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/resulticks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/resulticks/privacy/resulticks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/resulticks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/resulticks/eligibility/resulticks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/resulticks-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/resulticks/ai-preferences/resulticks-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/resulticks-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/resulticks/data-license/resulticks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/resulticks-data-license.yml
created: '2026-07-17'
description: Resulticks is an enterprise omnichannel marketing automation and audience engagement platform, operating under the RESUL brand. It pairs a cookie-independent customer data platform with real-time campaign orchestration across email, SMS, WhatsApp, RCS, LINE, web and mobile push, in-app messaging, voice, social and paid channels, plus audience scoring, Audience 360 journey analytics, a form generator and AI-assisted audience building. Resulticks publishes a public documentation portal at gud.resulticks.com carrying a REST API reference — account setup, data ingestion, audience and target-list management, communication creation and scheduling, and response analytics — against the base domain https://apis.resu.io, alongside web, Flutter, React Native, Cordova and iOS SDK guides. It ships no machine-readable API definition (no OpenAPI, AsyncAPI, GraphQL schema or MCP server), no public pricing, and no status or changelog page; the API host itself is not reachable from the public
  internet and is customer-scoped. Resulticks is backed by 500 Global.
image: https://www.resulticks.com/images/apple-touch-icon.png
layout: provider
modified: '2026-08-13'
name: Resulticks
nav: Providers
network: true
overview: 'Resulticks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Marketing Automation, Omnichannel, and Customer Engagement.


  Resulticks'' developer surface includes support, documentation, API reference, getting-started guide, engineering blog, authentication, and 21 more developer resources.'
plans:
- name: Resulticks Plans Pricing
  plan_count: 0
  slug: resulticks-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Resulticks Rate Limits
  slug: resulticks-rate-limits
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 20.4
      score: 17.0
      weight: 0.15
    base: 26.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.99
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 26.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/resulticks/resulticks-2026-09-02T153607.png
security:
- kind: authentication
  name: Resulticks Authentication
  slug: resulticks-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Resulticks Domain Security
  slug: resulticks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: resulticks
tags:
- Company
- Marketing
- Marketing Automation
- Omnichannel
- Customer Engagement
- Customer Data Platform
- MarTech
- Campaign Management
- Audiences
- Analytics
- Messaging
- SMS
- Email
- Push Notifications
- WhatsApp
website: https://www.resulticks.com/
---
