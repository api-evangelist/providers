---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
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
    pagination_ratio: false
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
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: LocalClarity Agentic Access
  operation_count: 6
  slug: localclarity-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 3
apis:
- baseURL: https://dev.localclarity.com/
  baseurl_source: declared
  description: LocalClarity data endpoints.
  name: LocalClarity Endpoints API
  phrasing_intents:
  - id: sendReply
    intent: Reply to a review on a location
    question: How do I reply to a Google review on a location from my profile?
  - id: getInsights
    intent: Get reputation insights for a location
    question: What insights does LocalClarity give me about a location's reputation?
  - id: getLocations
    intent: List locations for a profile
    question: Which locations does a profile have?
  - id: getOrganizations
    intent: List organizations a profile belongs to
    question: Which organizations is a profile a member of?
  - id: getProfiles
    intent: List my reputation profiles
    question: What reputation profiles do I have access to?
  - id: getReviews
    intent: Get reviews for a location
    question: How do I pull reviews from the reputation manager for a location?
  phrasing_ops: 6
  slug: localclarity-endpoints-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/localclarity/capabilities/localclarity-capability-edges.yml
  title: LocalClarity Business Capability Map
  type: CapabilityMap
  url: capabilities/localclarity-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/localclarity/overlays/localclarity-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/localclarity-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/localclarity/agentic-access/localclarity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/localclarity-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/localclarity/authentication/localclarity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/localclarity-authentication.yml
- group: auth
  href: https://artifacts.apis.io/localclarity/security/localclarity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/localclarity-domain-security.yml
- group: design
  href: https://artifacts.apis.io/localclarity/conventions/localclarity-conventions.yml
  title: ''
  type: Conventions
  url: conventions/localclarity-conventions.yml
- group: design
  href: https://artifacts.apis.io/localclarity/errors/localclarity-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/localclarity-problem-types.yml
- group: design
  href: https://artifacts.apis.io/localclarity/lifecycle/localclarity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/localclarity-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/localclarity/changelog/localclarity-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/localclarity-changelog.yml
- group: design
  href: https://artifacts.apis.io/localclarity/data-model/localclarity-data-model.yml
  title: ''
  type: DataModel
  url: data-model/localclarity-data-model.yml
- group: design
  href: https://artifacts.apis.io/localclarity/conformance/localclarity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/localclarity-conformance.yml
- group: build
  href: https://artifacts.apis.io/localclarity/packages/localclarity-packages.yml
  title: ''
  type: Packages
  url: packages/localclarity-packages.yml
- group: agent
  href: https://artifacts.apis.io/localclarity/llms/localclarity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/localclarity-llms.txt
- group: agent
  href: https://artifacts.apis.io/localclarity/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.localclarity.com/
- group: docs
  title: ''
  type: Documentation
  url: https://reputationmanager.io/api/assets/apidocs/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://reputationmanager.io/api/assets/apidocs/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.localclarity.com/getting-started-localclarity
- group: operate
  title: ''
  type: Support
  url: https://www.localclarity.com/resources/knowledge-base
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/localclarity/
- group: company
  title: ''
  type: Blog
  url: https://www.localclarity.com/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://www.localclarity.com/development-roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://www.localclarity.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.localclarity.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.localclarity.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.localclarity.com/terms/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.localclarity.com/terms/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.localclarity.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/localClarity
- group: commercial
  href: https://artifacts.apis.io/localclarity/plans/localclarity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/localclarity-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/localclarity/rate-limits/localclarity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/localclarity-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/localclarity/finops/localclarity-finops.yml
  title: ''
  type: FinOps
  url: finops/localclarity-finops.yml
- group: commercial
  href: https://artifacts.apis.io/localclarity/terms/localclarity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/localclarity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/localclarity/privacy/localclarity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/localclarity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/localclarity/eligibility/localclarity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/localclarity-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/localclarity/ai-preferences/localclarity-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/localclarity-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/localclarity/data-license/localclarity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/localclarity-data-license.yml
created: '2026-06-13'
description: LocalClarity is an AI-driven local search management platform for enterprises, agencies, and global brands, operated alongside seoClarity and Actonia. It manages Google Business Profiles at scale, tracks local rankings and keywords, monitors and responds to reviews across 50+ sources with generative-AI response automation and sentiment analysis, and manages listing data across Google, Apple Business Connect, Bing, Facebook and Waze in 90+ countries and 14 languages. Its REST API exposes six documented operations covering profiles, organizations, locations, reviews, review replies and Google Business Profile performance insights, authenticated with an API key that administrators generate themselves from the Data Studio module and send in the Authorization header.
finops:
- has_sources: true
  method: derived
  name: LocalClarity Finops
  primary_unit: location
  service_category: ''
  slug: localclarity-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/localclarity.png
jsonld:
- class_count: 0
  name: Localclarity Context
  property_count: 0
  slug: localclarity-context
layout: provider
modified: '2026-08-13'
name: LocalClarity
nav: Providers
network: true
overview: 'LocalClarity publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Endpoints API. Tagged areas include Local SEO, Google Business Profile, Review Management, Local Search, and Listings Management.


  The LocalClarity catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LocalClarity''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, engineering blog, and 30 more developer resources.'
plans:
- name: LocalClarity Plans Pricing
  plan_count: 6
  slug: localclarity-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: LocalClarity Rate Limits
  slug: localclarity-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: LocalClarity API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: localclarity-rules
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.57
  coverage:
    artifact_dirs: 38
    catalog_earned: 64.5
    catalog_earned_first_party: 12.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 64.4
    developer_ergonomics: 48.3
    discoverability: 71.4
    operational_transparency: 31.0
  previous_composite: 53.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/localclarity/localclarity-2026-06-20T184634.png
security:
- kind: authentication
  name: LocalClarity Authentication
  slug: localclarity-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: LocalClarity Domain Security
  slug: localclarity-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: List LocalClarity profiles, accounts and locations
  slug: localclarity-list-locations
  url: https://artifacts.apis.io/localclarity/skills/localclarity-list-locations.md
- name: Pull Google Business Profile performance insights
  slug: localclarity-performance-insights
  url: https://artifacts.apis.io/localclarity/skills/localclarity-performance-insights.md
- name: Retrieve reviews and publish a reply
  slug: localclarity-review-and-reply
  url: https://artifacts.apis.io/localclarity/skills/localclarity-review-and-reply.md
slug: localclarity
tags:
- Local SEO
- Google Business Profile
- Review Management
- Local Search
- Listings Management
- Reputation Management
- Local Marketing
- Business Listings
- Location Data
- Sentiment Analysis
- Multi-Location Brands
- Marketing
website: https://www.localclarity.com/
---
