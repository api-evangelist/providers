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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: http://api.appsamurai.com
  baseurl_source: declared
  description: The Campaign Spend API from Appsamurai — 1 operation(s) for campaign spend.
  name: Appsamurai Campaign Spend API
  phrasing_intents:
  - id: getCampaignSpend
    intent: Pull campaign spend data
    question: How much have my AppSamurai campaigns spent over the last 30 days?
  phrasing_ops: 1
  slug: appsamurai-campaign-spend-api
- baseURL: https://api.storyly.io
  baseurl_source: contract
  description: App management endpoints
  name: Appsamurai App API
  phrasing_intents:
  - id: listApps
    intent: List apps for my account
    question: Which apps are registered under my Storyly account?
  phrasing_ops: 1
  slug: appsamurai-app-api
- baseURL: https://api.storyly.io
  baseurl_source: contract
  description: Audience management endpoints
  name: Appsamurai Audience API
  phrasing_intents:
  - id: listAudiences
    intent: List external audiences
    question: Which audiences have I created for my Storyly account?
  - id: createAudience
    intent: Create an external audience
    question: How do I import a CSV of users as an audience?
  - id: updateAudience
    intent: Rename an external audience
    question: Can I rename an audience I already created?
  phrasing_ops: 3
  slug: appsamurai-audience-api
- baseURL: https://api.storyly.io
  baseurl_source: contract
  description: Instance management endpoints
  name: Appsamurai Instance API
  phrasing_intents:
  - id: listInstances
    intent: List external Storyly instances
    question: Which Storyly instances exist for my app?
  phrasing_ops: 1
  slug: appsamurai-instance-api
- baseURL: https://api.storyly.io
  baseurl_source: contract
  description: Segment management endpoints
  name: Appsamurai Segment API
  phrasing_intents:
  - id: listSegments
    intent: List external segments
    question: Which external segments have I created for Storyly?
  - id: createSegment
    intent: Create an external segment
    question: How do I create a new external segment for my Storyly account?
  - id: deleteSegment
    intent: Delete an external segment
    question: How do I delete an external segment by its label?
  phrasing_ops: 3
  slug: appsamurai-segment-api
- baseURL: https://api.storyly.io
  baseurl_source: contract
  description: Story management endpoints
  name: Appsamurai Story API
  phrasing_intents:
  - id: getStories
    intent: List stories in a story group
    question: What stories are in a particular story group?
  - id: createStory
    intent: Create a story
    question: How do I add a new story to a story group?
  - id: deleteStory
    intent: Delete a story
    question: How do I remove a story by its ID?
  - id: updateStory
    intent: Update a story
    question: How do I change the title or media of an existing story?
  - id: getStoryStats
    intent: Get story statistics
    question: How many views did a story get between two dates?
  phrasing_ops: 5
  slug: appsamurai-story-api
- baseURL: https://api.storyly.io
  baseurl_source: contract
  description: Story group management endpoints
  name: Appsamurai Story Group API
  phrasing_intents:
  - id: getStoryGroups
    intent: List story groups
    question: Which Storyly story groups exist for my instance?
  - id: createStoryGroup
    intent: Create a story group
    question: How do I create a story group with a cover image?
  - id: deleteStoryGroup
    intent: Delete a story group
    question: How do I delete a story group?
  - id: updateStoryGroup
    intent: Update a story group
    question: How do I change the title or status of an existing story group?
  - id: getStoryGroupStats
    intent: Get story group statistics
    question: How many stories were in a story group over a date range?
  phrasing_ops: 5
  slug: appsamurai-story-group-api
artifact_total: 21
collections:
- collection_type: open
  name: AppSamurai Campaign Spend API
  slug: open-appsamurai-campaign-spend-api
- collection_type: open
  name: Storyly External API
  slug: open-appsamurai-storyly-external-api
common:
- group: other
  href: https://artifacts.apis.io/appsamurai/overlays/appsamurai-storyly-external-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/appsamurai-storyly-external-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/appsamurai/overlays/appsamurai-campaign-spend-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/appsamurai-campaign-spend-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/appsamurai/security/appsamurai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appsamurai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://appsamurai.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.storyly.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.storyly.io/docs
- group: operate
  title: ''
  type: HelpCenter
  url: https://appsamurai.com/help/
- group: operate
  title: ''
  type: Support
  url: https://appsamurai.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://appsamurai.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Netvent
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.appsamurai.com/login
- group: start
  title: ''
  type: Login
  url: https://dashboard.appsamurai.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://appsamurai.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://appsamurai.com/terms-of-use/
- group: auth
  title: ''
  type: Compliance
  url: https://appsamurai.com/information-security-policy/
- group: auth
  href: https://artifacts.apis.io/appsamurai/authentication/appsamurai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appsamurai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/appsamurai/llms/appsamurai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appsamurai-llms.txt
- group: build
  href: https://artifacts.apis.io/appsamurai/packages/appsamurai-packages.yml
  title: ''
  type: Packages
  url: packages/appsamurai-packages.yml
- group: build
  href: https://artifacts.apis.io/appsamurai/packages/appsamurai-packages.yml
  title: ''
  type: SDKs
  url: packages/appsamurai-packages.yml
- group: agent
  href: https://artifacts.apis.io/appsamurai/well-known/appsamurai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/appsamurai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/appsamurai/mcp/appsamurai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/appsamurai-mcp.yml
- group: design
  href: https://artifacts.apis.io/appsamurai/errors/appsamurai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/appsamurai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/appsamurai/conventions/appsamurai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/appsamurai-conventions.yml
- group: design
  href: https://artifacts.apis.io/appsamurai/conformance/appsamurai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/appsamurai-conformance.yml
- group: docs
  title: ''
  type: APIReference
  url: https://help.appsamurai.com/en/articles/11105087-appsamurai-campaign-spend-api
- group: operate
  title: ''
  type: StatusPage
  url: https://status.storyly.io/
- group: design
  href: https://artifacts.apis.io/appsamurai/lifecycle/appsamurai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/appsamurai-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/appsamurai/mcp/appsamurai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/appsamurai-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/appsamurai/data-model/appsamurai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/appsamurai-data-model.yml
- group: design
  href: https://artifacts.apis.io/appsamurai/components/appsamurai-components.yml
  title: ''
  type: Components
  url: components/appsamurai-components.yml
- group: operate
  href: https://artifacts.apis.io/appsamurai/changelog/appsamurai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/appsamurai-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/appsamurai/plans/appsamurai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appsamurai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/appsamurai/rate-limits/appsamurai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/appsamurai-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.storyly.io/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.storyly.io/docs/introduction
- group: agent
  href: https://artifacts.apis.io/appsamurai/llms/appsamurai-storyly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appsamurai-storyly-llms.txt
- group: agent
  href: https://artifacts.apis.io/appsamurai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/appsamurai/terms/appsamurai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/appsamurai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/appsamurai/privacy/appsamurai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/appsamurai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/appsamurai/eligibility/appsamurai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/appsamurai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/appsamurai/data-license/appsamurai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/appsamurai-data-license.yml
created: '2026-07-17'
description: AppSamurai (legally Apps Medya Teknoloji A.S., engineering org Netvent) is a global, AI-powered mobile app growth platform founded in 2016. It offers user acquisition, retargeting, OEM / on-device app discovery, rewarded user acquisition and monetization across one platform, plus Storyly, its AI-powered in-app content experience product for mobile commerce, and the Interceptd ad fraud detection product. AppSamurai reaches over two billion users across more than 130 countries and works with mobile operators and device manufacturers such as Samsung, Xiaomi, Huawei, Oppo and Lenovo. It publishes two APIs. The Storyly External API covers 18 operations over apps, instances, story groups, stories, audiences and segments, authenticated with a bearer JWT, with a provider-published OpenAPI advertised through an RFC 9727 api-catalog on its docs host. The AppSamurai Campaign Spend API is a single keyed HTTP GET returning campaign spend reporting. AppSamurai also runs a live remote MCP
  server at mcp.storyly.io serving Storyly Placement SDK knowledge to agents, and ships embeddable Placement widget SDKs for Android, iOS, Web, React Native and Flutter. AppSamurai is ISO 27001 certified for information security. This profile was surfaced as a 500 Global portfolio company and enriched by the API Evangelist pipeline.
finops:
- has_sources: true
  method: derived
  name: Appsamurai Finops
  primary_unit: subscription
  service_category: ''
  slug: appsamurai-finops
  template: false
image: https://appsamurai.com/og-default.png
layout: provider
modified: '2026-08-13'
name: Appsamurai
nav: Providers
network: true
overview: 'Appsamurai publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Campaign Spend API, App API, Audience API, and 4 more. Tagged areas include Company, Mobile, Advertising, User Acquisition, and Marketing.


  The Appsamurai catalog on APIs.io includes 1 Spectral governance ruleset.


  Appsamurai''s developer surface includes documentation, support, engineering blog, signup flow, authentication, API reference, changelog, and 34 more developer resources.'
plans:
- name: Appsamurai Plans Pricing
  plan_count: 3
  slug: appsamurai-plans-pricing
- name: Appsamurai Price Estimates
  plan_count: 0
  slug: appsamurai-price-estimates
random_paper: 35
rate_limits:
- limit_count: 0
  name: Appsamurai Rate Limits
  slug: appsamurai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Appsamurai API Rules
  rule_count: 62
  severity_counts:
    error: 54
    hint: 0
    info: 6
    warn: 2
  slug: appsamurai-rules
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.42
  coverage:
    artifact_dirs: 36
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 53.4
    developer_ergonomics: 64.5
    discoverability: 89.3
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 14.3
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/appsamurai/appsamurai-2026-07-25T200844.png
security:
- kind: authentication
  name: Appsamurai Authentication
  slug: appsamurai-authentication
  summary_line: http-bearer/apiKey · 2 schemes
- kind: domain-security
  name: Appsamurai Domain Security
  slug: appsamurai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Appsamurai Vulnerability Disclosure
  slug: appsamurai-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 4
skills:
- name: appsamurai-publish-a-story
  slug: appsamurai-publish-a-story
  url: https://artifacts.apis.io/appsamurai/skills/appsamurai-publish-a-story.md
- name: appsamurai-pull-campaign-spend
  slug: appsamurai-pull-campaign-spend
  url: https://artifacts.apis.io/appsamurai/skills/appsamurai-pull-campaign-spend.md
- name: appsamurai-report-on-content-performance
  slug: appsamurai-report-on-content-performance
  url: https://artifacts.apis.io/appsamurai/skills/appsamurai-report-on-content-performance.md
- name: appsamurai-target-content-with-audiences
  slug: appsamurai-target-content-with-audiences
  url: https://artifacts.apis.io/appsamurai/skills/appsamurai-target-content-with-audiences.md
slug: appsamurai
tags:
- Company
- Mobile
- Advertising
- User Acquisition
- Marketing
- App Growth
- Attribution
- Analytics
- Mobile Marketing
- SDK
- Storyly
- Content Experience
- In-App Stories
- MCP
- Mobile Commerce
website: https://appsamurai.com
---
