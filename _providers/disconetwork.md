---
access_model:
  confidence: medium
  label: Sales-Gated
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://support.disconetwork.com/hc/en-us/articles/15854633791003-Disco-Pricing-Billing
  - https://disconetwork.com/reporting-api
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: paginated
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
  score: 39.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Disconetwork Agentic Access
  operation_count: 6
  slug: disconetwork-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 3
apis:
- description: The channel-partner management API behind DiscoBeat. Lists ad categories and subcategories, reads channel details, manages channel-wide and publisher-specific subcategory exclusions, and lists, inspec
  name: DiscoBeat Channel API
  slug: disconetwork-discobeat-channel-api
- description: 'The server-to-server conversion intake used by advertisers who cannot run the Web SDK. A POST carries an event name, the publisher account id and one of three customer identifiers (raw email, SHA-256 '
  name: Disco Event API
  slug: disconetwork-event-api
- baseURL: https://api.disconetwork.com
  baseurl_source: contract
  description: The Discobeat API from Disconetwork — 3 operation(s) for discobeat.
  name: Disconetwork Discobeat API
  phrasing_intents:
  - id: getReportingSummary
    intent: Summarize Discobeat channel metrics
    question: How many plays and listens did my channel get across all publishers this week?
  - id: getReportingPublishers
    intent: Break down Discobeat metrics by publisher
    question: Which of my publishers had the most plays?
  - id: getReportingV2Report
    intent: Build a flat Discobeat report
    question: How do I get flat rows of Discobeat plays and listens for certain publishers?
  phrasing_ops: 3
  slug: disconetwork-discobeat-api
- baseURL: https://partners.disconetwork.com
  baseurl_source: declared
  description: The Events API from Disconetwork — 2 operation(s) for events.
  name: Disconetwork Events API
  phrasing_intents:
  - id: createAnEventUsedToRecordUserActions
    intent: Record a single user action event
    question: How do I send a single user action event to Disco?
  - id: createABatchOfEventsUsedToRecordUserActions
    intent: Record a batch of user action events
    question: Can I send up to 20 user actions in one request?
  phrasing_ops: 2
  slug: disconetwork-events-api
- baseURL: https://partners.disconetwork.com
  baseurl_source: declared
  description: The Recommendations API from Disconetwork — 1 operation(s) for recommendations.
  name: Disconetwork Recommendations API
  phrasing_intents:
  - id: getDiscoAdvertiserRecommendations
    intent: Get offers for a post-purchase experience
    question: What offers should I show a customer after they buy something?
  phrasing_ops: 1
  slug: disconetwork-recommendations-api
artifact_total: 20
asyncapis:
- description: ''
  name: Disconetwork Event Surface
  slug: disconetwork-event-surface
collections:
- collection_type: postman
  name: Disco Reporting API
  slug: postman-disconetwork-reporting-v1
- collection_type: postman
  name: Disco Reporting API V2
  slug: postman-disconetwork-reporting-v2
- collection_type: open
  name: External API for Disco Integration Partners
  slug: open-disconetwork-partner-api
- collection_type: open
  name: Disco Reporting API
  slug: open-disconetwork-reporting-api-v1
- collection_type: open
  name: Disco Reporting API V2
  slug: open-disconetwork-reporting-api-v2
common:
- group: other
  href: https://artifacts.apis.io/disconetwork/capabilities/disconetwork-capability-edges.yml
  title: Disconetwork Business Capability Map
  type: CapabilityMap
  url: capabilities/disconetwork-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/disconetwork/overlays/disconetwork-partner-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/disconetwork-partner-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/disconetwork/overlays/disconetwork-reporting-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/disconetwork-reporting-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/disconetwork/overlays/disconetwork-reporting-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/disconetwork-reporting-api-v2-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/disconetwork/agentic-access/disconetwork-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/disconetwork-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://disconetwork.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://disconetwork.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.disconetwork.com/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.disconetwork.com/docs/api-ref/external-api-for-disco-integration-partners
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.disconetwork.com/docs/publish-discofeed
- group: build
  href: https://artifacts.apis.io/disconetwork/postman/disconetwork-reporting-v2.postman_collection.json
  title: ''
  type: Postman
  url: postman/disconetwork-reporting-v2.postman_collection.json
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.disconetwork.com/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://support.disconetwork.com/hc/en-us/articles/15854633791003-Disco-Pricing-Billing
- group: commercial
  href: https://artifacts.apis.io/disconetwork/plans/disconetwork-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/disconetwork-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/disconetwork/rate-limits/disconetwork-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/disconetwork-rate-limits.yml
- group: start
  title: ''
  type: SignUp
  url: https://disconetwork.com/book-a-demo
- group: operate
  title: ''
  type: StatusPage
  url: https://status.disconetwork.com
- group: design
  href: https://artifacts.apis.io/disconetwork/lifecycle/disconetwork-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/disconetwork-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/disconetwork/changelog/disconetwork-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/disconetwork-changelog.yml
- group: auth
  href: https://artifacts.apis.io/disconetwork/authentication/disconetwork-authentication.yml
  title: ''
  type: Authentication
  url: authentication/disconetwork-authentication.yml
- group: design
  href: https://artifacts.apis.io/disconetwork/conventions/disconetwork-conventions.yml
  title: ''
  type: Conventions
  url: conventions/disconetwork-conventions.yml
- group: design
  href: https://artifacts.apis.io/disconetwork/conformance/disconetwork-conformance.yml
  title: ''
  type: Conformance
  url: conformance/disconetwork-conformance.yml
- group: design
  href: https://artifacts.apis.io/disconetwork/errors/disconetwork-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/disconetwork-problem-types.yml
- group: design
  href: https://artifacts.apis.io/disconetwork/data-model/disconetwork-data-model.yml
  title: ''
  type: DataModel
  url: data-model/disconetwork-data-model.yml
- group: start
  href: https://artifacts.apis.io/disconetwork/sandbox/disconetwork-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/disconetwork-sandbox.yml
- group: build
  href: https://artifacts.apis.io/disconetwork/packages/disconetwork-packages.yml
  title: ''
  type: Packages
  url: packages/disconetwork-packages.yml
- group: build
  href: https://artifacts.apis.io/disconetwork/packages/disconetwork-packages.yml
  title: ''
  type: SDKs
  url: packages/disconetwork-packages.yml
- group: design
  href: https://artifacts.apis.io/disconetwork/components/disconetwork-components.yml
  title: ''
  type: Components
  url: components/disconetwork-components.yml
- group: agent
  href: https://artifacts.apis.io/disconetwork/llms/disconetwork-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/disconetwork-llms.txt
- group: agent
  href: https://artifacts.apis.io/disconetwork/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/disconetwork/mcp/disconetwork-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/disconetwork-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/disconetwork/security/disconetwork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/disconetwork-domain-security.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://disconetwork.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://disconetwork.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://disconetwork.com/press
- group: commercial
  href: https://artifacts.apis.io/disconetwork/terms/disconetwork-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/disconetwork-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/disconetwork/privacy/disconetwork-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/disconetwork-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/disconetwork/eligibility/disconetwork-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/disconetwork-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/disconetwork/data-license/disconetwork-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/disconetwork-data-license.yml
created: '2026-07-17'
description: 'Disco (disconetwork.com, Disco Technology Inc.) is a commerce media network focused on the post-purchase moment. It helps ecommerce brands and platforms monetize order-confirmation, order-tracking, checkout, email and app surfaces by placing relevant partner offers in front of shoppers, and gives advertisers a performance channel to reach buyers at the point of purchase. Its product suite spans DiscoOffers (publisher monetization), DiscoBeat (a headless, white-labeled commerce media API for SaaS platforms), DiscoMix (non-endemic demand for retail media networks) and OffersAI (the ranking and personalization engine). Disco publishes a real developer surface: a partner-integration OpenAPI at docs.disconetwork.com, two versions of a Reporting API with downloadable OpenAPI 3.0.3 specs and Postman collections, a documented DiscoBeat Channel API, a JavaScript Web SDK, and an llms.txt. Backed by Felicis.'
finops:
- has_sources: true
  method: derived
  name: Disconetwork Finops
  primary_unit: ''
  service_category: ''
  slug: disconetwork-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/disconetwork.png
layout: provider
modified: '2026-08-12'
name: Disconetwork
nav: Providers
network: true
overview: 'Disconetwork publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Discobeat API, Events API, Recommendations API, and 2 more. Tagged areas include Company, Commerce Media, Retail Media, Post-Purchase, and Advertising.


  The Disconetwork catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Disconetwork''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, changelog, authentication, and 32 more developer resources.'
plans:
- name: Disconetwork Plans Pricing
  plan_count: 0
  slug: disconetwork-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: Disconetwork Rate Limits
  slug: disconetwork-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Disconetwork API Rules
  rule_count: 55
  severity_counts:
    error: 50
    hint: 0
    info: 4
    warn: 1
  slug: disconetwork-rules
score:
  band: strong
  composite: 55.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.39
  coverage:
    artifact_dirs: 41
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 57.6
    developer_ergonomics: 75.7
    discoverability: 78.6
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/disconetwork/disconetwork-2026-07-25T212103.png
security:
- kind: authentication
  name: Disconetwork Authentication
  slug: disconetwork-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Disconetwork Domain Security
  slug: disconetwork-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Pull DiscoBeat channel reporting
  slug: disconetwork-pull-channel-reporting
  url: https://artifacts.apis.io/disconetwork/skills/disconetwork-pull-channel-reporting.md
- name: Serve post-purchase offers and record the resulting events
  slug: disconetwork-serve-post-purchase-offers
  url: https://artifacts.apis.io/disconetwork/skills/disconetwork-serve-post-purchase-offers.md
slug: disconetwork
tags:
- Company
- Commerce Media
- Retail Media
- Post-Purchase
- Advertising
- E-Commerce
- AdTech
- Marketing
- Analytics
- Reporting
website: https://disconetwork.com
---
