---
access_model:
  confidence: medium
  label: Customer-only API
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://cast.app/pricing.html
  - https://school.cast.app/cast-api/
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read-only REST API for exporting Cast.app campaign performance data — per-campaign engagement summaries, paged engagement events (delivered / view / play / action / feedback) with contact and device d
  name: Cast Analytics API
  slug: cast-analytics-api
- description: Server-side endpoint for minting a personalized Cast presentation permalink for one contact in one project, in play (automated presentation), ama (Ask Me Anything), information (customer center), or p
  name: Cast In-app Delivery API
  slug: cast-in-app-delivery-api
artifact_total: 10
asyncapis:
- description: ''
  name: Cast Corporation Webhooks
  slug: cast-corporation-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://cast.app/
- group: docs
  title: ''
  type: Documentation
  url: https://school.cast.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://school.cast.app/
- group: docs
  title: ''
  type: APIReference
  url: https://school.cast.app/cast-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://school.cast.app/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cast-corp
- group: operate
  title: ''
  type: Support
  url: mailto:support@cast.app
- group: operate
  title: ''
  type: Community
  url: https://castcommunity.slack.com/join/shared_invite/zt-xd5ge8yq-sNtPTAXPaSKb0RXMUIAOvA
- group: commercial
  title: ''
  type: Pricing
  url: https://cast.app/pricing.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cast.app/terms-and-conditions.html
- group: start
  title: ''
  type: SignUp
  url: https://cast.app/designer/login
- group: company
  title: ''
  type: Blog
  url: https://cast.app/articles.html
- group: auth
  href: https://artifacts.apis.io/cast-corporation/security/cast-corporation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cast-corporation-domain-security.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://school.cast.app/security-documents/
- group: auth
  title: ''
  type: Compliance
  url: https://school.cast.app/security-documents/
- group: design
  href: https://artifacts.apis.io/cast-corporation/conformance/cast-corporation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cast-corporation-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cast-corporation/llms/cast-corporation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cast-corporation-llms.txt
- group: auth
  href: https://artifacts.apis.io/cast-corporation/authentication/cast-corporation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cast-corporation-authentication.yml
- group: design
  href: https://artifacts.apis.io/cast-corporation/conventions/cast-corporation-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cast-corporation-conventions.yml
- group: design
  href: https://artifacts.apis.io/cast-corporation/errors/cast-corporation-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cast-corporation-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cast-corporation/lifecycle/cast-corporation-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cast-corporation-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cast-corporation/data-model/cast-corporation-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cast-corporation-data-model.yml
- group: design
  href: https://artifacts.apis.io/cast-corporation/asyncapi/cast-corporation-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cast-corporation-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cast-corporation/components/cast-corporation-components.yml
  title: ''
  type: Components
  url: components/cast-corporation-components.yml
- group: build
  href: https://artifacts.apis.io/cast-corporation/packages/cast-corporation-packages.yml
  title: ''
  type: Packages
  url: packages/cast-corporation-packages.yml
- group: build
  href: https://artifacts.apis.io/cast-corporation/packages/cast-corporation-packages.yml
  title: ''
  type: SDKs
  url: packages/cast-corporation-packages.yml
- group: commercial
  href: https://artifacts.apis.io/cast-corporation/plans/cast-corporation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cast-corporation-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cast-corporation/rate-limits/cast-corporation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cast-corporation-rate-limits.yml
- group: operate
  title: ''
  type: SLA
  url: https://school.cast.app/security-docs/service-level-agreement/
- group: commercial
  href: https://artifacts.apis.io/cast-corporation/terms/cast-corporation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cast-corporation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cast-corporation/compliance/cast-corporation-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cast-corporation-compliance.yml
- group: other
  href: https://artifacts.apis.io/cast-corporation/eligibility/cast-corporation-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cast-corporation-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cast-corporation/ai-preferences/cast-corporation-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cast-corporation-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cast-corporation/data-license/cast-corporation-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cast-corporation-data-license.yml
created: '2026-07-17'
description: 'Cast Corporation (Cast.app) is an AI-agent platform that automates customer success and post-sales revenue operations for B2B SaaS and technology companies. Its autonomous "digital CSM" agents deliver personalized business reviews, grounded answers, onboarding, usage adoption, churn reduction, renewal influence, and referral workflows across email, in-app, and chat in 17 languages. Cast positions itself as an autopilot layer over an existing stack, connecting natively to 60+ systems including Salesforce, HubSpot, Gainsight, Totango, and data warehouses, with customers such as Pure Storage, HPE, and Aruba Networks. Backed by Techstars, Array Ventures, Soma Capital, New York Venture Partners, Leonis Capital, and Comcast NBCUniversal LiftLabs. Cast publishes two documented REST surfaces: a Cast Analytics API for exporting campaign engagement events and summaries, and an In-app Delivery API plus embeddable loader for minting personalized presentation permalinks inside a customer''s
  own web app. Both are documented in prose only — Cast publishes no OpenAPI, AsyncAPI, GraphQL SDL, or Postman collection.'
finops:
- has_sources: true
  method: derived
  name: Cast Corporation Finops
  primary_unit: ''
  service_category: ''
  slug: cast-corporation-finops
  template: true
image: https://uploads-ssl.webflow.com/5f3f7b0970b95a4ebfda0084/66bd8a8750ec202866f9fbeb_cast-media.gif
layout: provider
modified: '2026-08-13'
name: Cast Corporation
nav: Providers
network: true
overview: 'Cast Corporation is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Success, Artificial Intelligence, AI Agents, and Revenue Operations.


  The Cast Corporation catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Cast Corporation''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, engineering blog, and 27 more developer resources.'
plans:
- name: Cast Corporation Plans Pricing
  plan_count: 2
  slug: cast-corporation-plans-pricing
- name: Cast Corporation Price Estimates
  plan_count: 0
  slug: cast-corporation-price-estimates
random_paper: 32
rate_limits:
- limit_count: 0
  name: Cast Corporation Rate Limits
  slug: cast-corporation-rate-limits
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    base: 48.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.93
  coverage:
    artifact_dirs: 29
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 48.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cast-corporation/cast-corporation-2026-07-25T204732.png
security:
- kind: authentication
  name: Cast Corporation Authentication
  slug: cast-corporation-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Cast Corporation Domain Security
  slug: cast-corporation-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Cast Corporation Trust Center
  slug: cast-corporation-trust-center
  summary_line: SOC 2, SOC 3, GDPR, WCAG 2.2 AA
slug: cast-corporation
tags:
- Company
- Customer Success
- Artificial Intelligence
- AI Agents
- Revenue Operations
- Software-as-a-Service
- Automation
- Post-Sales
- Analytics
- Webhook
- Embeddable
website: https://cast.app/
---
