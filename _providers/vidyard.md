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
  dimensions:
    agent_card: near-conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: signal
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
  score: 28.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Vidyard Dashboard API provides full CRUD access to your Vidyard account assets including players, videos, chapters, organizations, teams, users, roles, events, campaigns, tags, webhooks, embeds, a
  name: Vidyard Dashboard API
  slug: vidyard-dashboard-api
- description: The Video Agent API enables integration of Vidyard's AI-powered video generation into any application or custom workflow. It allows triggering personalized video creation of Vidyard campaigns programm
  name: Vidyard Video Agent API
  slug: vidyard-video-agent-api
- description: The Analytics Webhook API allows subscribing to and streaming video view data from Vidyard to an external application. View events are delivered as HTTP POST requests in JSON format to a configured en
  name: Vidyard Analytics Webhook API
  slug: vidyard-analytics-webhook-api
artifact_total: 13
asyncapis:
- description: ''
  name: Vidyard Webhooks
  slug: vidyard-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/vidyard/security/vidyard-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vidyard-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vidyard/security/vidyard-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vidyard-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vidyard/security/vidyard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vidyard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vidyard.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.vidyard.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Vidyard
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vidyard
- group: company
  title: ''
  type: Blog
  url: https://www.vidyard.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vidyard.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vidyard.com/
- group: other
  title: ''
  type: X
  url: https://x.com/vidyard
- group: commercial
  href: https://artifacts.apis.io/vidyard/plans/vidyard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vidyard-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vidyard/rate-limits/vidyard-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vidyard-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vidyard/finops/vidyard-finops.yml
  title: ''
  type: FinOps
  url: finops/vidyard-finops.yml
- group: other
  href: https://artifacts.apis.io/vidyard/a2a/vidyard-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vidyard-a2a.yml
- group: agent
  href: https://artifacts.apis.io/vidyard/llms/vidyard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vidyard-llms.txt
- group: agent
  href: https://artifacts.apis.io/vidyard/well-known/vidyard-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vidyard-well-known.yml
- group: auth
  href: https://artifacts.apis.io/vidyard/authentication/vidyard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vidyard-authentication.yml
- group: design
  href: https://artifacts.apis.io/vidyard/errors/vidyard-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vidyard-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vidyard/conventions/vidyard-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vidyard-conventions.yml
- group: design
  href: https://artifacts.apis.io/vidyard/data-model/vidyard-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vidyard-data-model.yml
- group: design
  href: https://artifacts.apis.io/vidyard/asyncapi/vidyard-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vidyard-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vidyard/conformance/vidyard-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vidyard-conformance.yml
- group: design
  href: https://artifacts.apis.io/vidyard/lifecycle/vidyard-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vidyard-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/vidyard/changelog/vidyard-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vidyard-changelog.yml
- group: build
  href: https://artifacts.apis.io/vidyard/packages/vidyard-packages.yml
  title: ''
  type: Packages
  url: packages/vidyard-packages.yml
- group: build
  href: https://artifacts.apis.io/vidyard/packages/vidyard-packages.yml
  title: ''
  type: SDKs
  url: packages/vidyard-packages.yml
- group: build
  href: https://artifacts.apis.io/vidyard/cli/vidyard-cli.yml
  title: ''
  type: CLI
  url: cli/vidyard-cli.yml
- group: design
  href: https://artifacts.apis.io/vidyard/components/vidyard-components.yml
  title: ''
  type: Components
  url: components/vidyard-components.yml
- group: build
  title: ''
  type: Postman
  url: https://vy-docs.s3.amazonaws.com/postman/VidyardAnalyticsWebhooks.postman_collection.json
- group: auth
  title: ''
  type: Security
  url: https://www.vidyard.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.vidyard.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.vidyard.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.vidyard.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://knowledge.vidyard.com/hc/en-us/articles/360010000133-How-to-use-the-Vidyard-Dashboard-API
- group: operate
  title: ''
  type: Support
  url: https://knowledge.vidyard.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://knowledge.vidyard.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Vidyard
- group: start
  title: ''
  type: SignUp
  url: https://www.vidyard.com/sign-up-for-free/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vidyard.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vidyard.com/privacy/
- group: build
  title: ''
  type: Integrations
  url: https://www.vidyard.com/integrations/
- group: other
  href: https://artifacts.apis.io/vidyard/privacy/vidyard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vidyard-privacy-policy.yml
created: '2026-06-12'
description: Vidyard is a video platform for business that provides REST APIs for managing video libraries, generating sharing links, tracking viewer analytics, and integrating with CRM and marketing tools. The Dashboard API enables programmatic control over players, videos, chapters, organizations, teams, users, events, campaigns, webhooks, and more. The Video Agent API supports AI-powered personalized video creation workflows, and the Analytics Webhook API streams real-time viewer data to external systems.
finops:
- has_sources: true
  method: derived
  name: Vidyard Finops
  primary_unit: seat
  service_category: ''
  slug: vidyard-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vidyard.png
jsonld:
- class_count: 6
  name: Vidyard Context
  property_count: 20
  slug: vidyard-context
layout: provider
modified: '2026-08-13'
name: Vidyard
nav: Providers
network: true
overview: 'Vidyard is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Analytics Webhook API, and 2 more. Tagged areas include Video, Video Platform, Video Analytics, Video Sharing, and Sales Video.


  The Vidyard catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 JSON-LD context.


  Vidyard''s developer surface includes documentation, GitHub presence, engineering blog, pricing, authentication, changelog, CLI, and 36 more developer resources.'
plans:
- name: Vidyard Plans Pricing
  plan_count: 5
  slug: vidyard-plans-pricing
- name: Vidyard Price Estimates
  plan_count: 0
  slug: vidyard-price-estimates
random_paper: 35
rate_limits:
- limit_count: 3
  name: Vidyard Rate Limits
  slug: vidyard-rate-limits
score:
  band: exemplar
  composite: 67.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.66
      facet: regulatory
      mean: 17.9
      score: 35.6
      weight: 0.15
    base: 64.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.64
  coverage:
    artifact_dirs: 29
    catalog_earned: 78.0
    catalog_earned_first_party: 24.0
    catalog_gap: 37.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 53.2
    developer_ergonomics: 76.7
    discoverability: 78.6
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 67.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vidyard/vidyard-2026-06-20T201023.png
security:
- kind: authentication
  name: Vidyard Authentication
  slug: vidyard-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Vidyard Domain Security
  slug: vidyard-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Vidyard Vulnerability Disclosure
  slug: vidyard-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Vidyard Trust Center
  slug: vidyard-trust-center
  summary_line: SOC 2 Type 2, GDPR, Microsoft SSPA
slug: vidyard
tags:
- Video
- Video Platform
- Video Analytics
- Video Sharing
- Sales Video
- CRM Integration
- Marketing
- AI Video
- Webhook
- A2A
website: https://www.vidyard.com/
---
