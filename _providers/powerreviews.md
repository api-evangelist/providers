---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agentic_access: derived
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
  score: 21.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: PowerReviews Agentic Access
  operation_count: 12
  slug: powerreviews-agentic-access
  summary_line: 12 operations · 4 acting
api_count: 2
apis:
- baseURL: https://writeservices.powerreviews.com
  baseurl_source: contract
  description: Endpoint for submitting answers.
  name: PowerReviews B2B Answer API
  slug: powerreviews-b2b-answer-api
- baseURL: https://writeservices.powerreviews.com
  baseurl_source: contract
  description: Endpoint for submitting merchant responses.
  name: PowerReviews B2B MerchantResponse API
  slug: powerreviews-b2b-merchantresponse-api
- baseURL: https://writeservices.powerreviews.com
  baseurl_source: contract
  description: Endpoint for submitting questions
  name: PowerReviews B2B Question API
  slug: powerreviews-b2b-question-api
- baseURL: https://writeservices.powerreviews.com
  baseurl_source: contract
  description: Endpoints designed to provide external integration to PowerReviews WAR
  name: PowerReviews B2B Write a Review API
  slug: powerreviews-b2b-write-a-review-api
- baseURL: https://readservices-b2c.powerreviews.com
  baseurl_source: declared
  description: Endpoints for merchant configuration
  name: PowerReviews Configuration API
  slug: powerreviews-configuration-api
- baseURL: https://readservices-b2c.powerreviews.com
  baseurl_source: declared
  description: Endpoints for product questions and answers by merchant
  name: PowerReviews Q&A API
  slug: powerreviews-q-a-api
- baseURL: https://readservices-b2c.powerreviews.com
  baseurl_source: declared
  description: Endpoints for product reviews by merchant
  name: PowerReviews Reviews API
  slug: powerreviews-reviews-api
- baseURL: https://readservices-b2c.powerreviews.com
  baseurl_source: declared
  description: Endpoints for product snippets by merchant
  name: PowerReviews Snippets API
  slug: powerreviews-snippets-api
artifact_total: 19
common:
- group: commercial
  href: https://artifacts.apis.io/powerreviews/finops/powerreviews-finops.yml
  title: ''
  type: FinOps
  url: finops/powerreviews-finops.yml
- group: other
  href: https://artifacts.apis.io/powerreviews/capabilities/powerreviews-capability-edges.yml
  title: PowerReviews Business Capability Map
  type: CapabilityMap
  url: capabilities/powerreviews-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/powerreviews/overlays/powerreviews-readservices-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/powerreviews-readservices-overlay.yaml
- group: other
  href: https://artifacts.apis.io/powerreviews/overlays/powerreviews-writeservices-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/powerreviews-writeservices-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/powerreviews/agentic-access/powerreviews-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/powerreviews-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.powerreviews.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.powerreviews.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.powerreviews.com/Content/Home.htm
- group: docs
  title: ''
  type: APIReference
  url: https://developers.powerreviews.com/Content/reference/read.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.powerreviews.com/Content/Getting%20Started%20APIs/Getting%20Started.htm
- group: operate
  title: ''
  type: Support
  url: https://www.powerreviews.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.powerreviews.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/powerreviews
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/powerreviews
- group: start
  title: ''
  type: SignUp
  url: https://www.powerreviews.com/demo/
- group: start
  title: ''
  type: Login
  url: https://auth.powerreviews.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.powerreviews.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://syndigo.com/legal/privacy-notice/
- group: operate
  title: ''
  type: StatusPage
  url: http://status.powerreviews.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.powerreviews.com/Content/What's%20New/Deprecated%20Functionality.htm
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.powerreviews.com/Content/What's%20New/Changelog.htm
- group: operate
  href: https://artifacts.apis.io/powerreviews/changelog/powerreviews-changelog.yml
  title: PowerReviews changelog artifact
  type: ChangeLog
  url: changelog/powerreviews-changelog.yml
- group: design
  href: https://artifacts.apis.io/powerreviews/lifecycle/powerreviews-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/powerreviews-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/powerreviews/authentication/powerreviews-authentication.yml
  title: ''
  type: Authentication
  url: authentication/powerreviews-authentication.yml
- group: design
  href: https://artifacts.apis.io/powerreviews/conventions/powerreviews-conventions.yml
  title: ''
  type: Conventions
  url: conventions/powerreviews-conventions.yml
- group: design
  href: https://artifacts.apis.io/powerreviews/errors/powerreviews-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/powerreviews-problem-types.yml
- group: design
  href: https://artifacts.apis.io/powerreviews/conformance/powerreviews-conformance.yml
  title: ''
  type: Conformance
  url: conformance/powerreviews-conformance.yml
- group: design
  href: https://artifacts.apis.io/powerreviews/data-model/powerreviews-data-model.yml
  title: ''
  type: DataModel
  url: data-model/powerreviews-data-model.yml
- group: design
  href: https://artifacts.apis.io/powerreviews/components/powerreviews-components.yml
  title: ''
  type: Components
  url: components/powerreviews-components.yml
- group: build
  href: https://artifacts.apis.io/powerreviews/packages/powerreviews-packages.yml
  title: ''
  type: Packages
  url: packages/powerreviews-packages.yml
- group: agent
  href: https://artifacts.apis.io/powerreviews/llms/powerreviews-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/powerreviews-llms.txt
- group: agent
  href: https://artifacts.apis.io/powerreviews/mcp/powerreviews-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/powerreviews-mcp.yml
- group: build
  href: https://artifacts.apis.io/powerreviews/mcp/powerreviews-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/powerreviews-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/powerreviews/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/powerreviews/rate-limits/powerreviews-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/powerreviews-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/powerreviews/plans/powerreviews-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/powerreviews-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/powerreviews/security/powerreviews-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/powerreviews-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/powerreviews/terms/powerreviews-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/powerreviews-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/powerreviews/eligibility/powerreviews-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/powerreviews-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/powerreviews/ai-preferences/powerreviews-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/powerreviews-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/powerreviews/data-license/powerreviews-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/powerreviews-data-license.yml
created: '2026-03-16'
description: 'PowerReviews provides ratings and reviews software and APIs for collecting, syndicating, and displaying user-generated reviews, questions, and answers so shoppers can make better purchase decisions and retailers and brands can drive e-commerce conversion. The platform publishes two public HTTP API surfaces: a Read API (readservices-b2c.powerreviews.com) that returns reviews, questions, answers, product snippets, and merchant display configuration for a merchant and locale, and a Write API (writeservices.powerreviews.com) that retrieves the write-a-review template and submits reviews, questions, answers, and merchant responses server-to-server. Both are authenticated with a merchant-scoped apikey query parameter issued by PowerReviews support, and are documented in a MadCap Flare developer portal with Swagger 2.0 references. PowerReviews was acquired by Syndigo and now sits inside the Syndigo Product Experience Cloud.'
finops:
- has_sources: true
  method: derived
  name: PowerReviews Finops
  primary_unit: ''
  service_category: ''
  slug: powerreviews-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/powerreviews.png
layout: provider
modified: '2026-08-13'
name: PowerReviews
nav: Providers
network: true
overview: 'PowerReviews publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including B2B Answer API, B2B MerchantResponse API, B2B Question API, and 5 more. Tagged areas include E-Commerce, Ratings and Reviews, User Generated Content, Retail, and Marketing.


  The PowerReviews catalog on APIs.io includes 1 Spectral governance ruleset.


  PowerReviews'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 34 more developer resources.'
plans:
- name: PowerReviews Plans Pricing
  plan_count: 0
  slug: powerreviews-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: PowerReviews Rate Limits
  slug: powerreviews-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: PowerReviews API Rules
  rule_count: 54
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 2
  slug: powerreviews-rules
score:
  band: developing
  composite: 48.0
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
    base: 47.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.99
  coverage:
    artifact_dirs: 37
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 46.3
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 59.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 50.0
      total: 8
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
screenshot: https://apis.io/screenshots/powerreviews/powerreviews-2026-06-20T192030.png
security:
- kind: authentication
  name: PowerReviews Authentication
  slug: powerreviews-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: PowerReviews Domain Security
  slug: powerreviews-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: Render reviews and rating snippets for product pages
  slug: powerreviews-display-product-reviews
  url: https://artifacts.apis.io/powerreviews/skills/powerreviews-display-product-reviews.md
- name: Post merchant responses and Q&A content
  slug: powerreviews-respond-to-reviews
  url: https://artifacts.apis.io/powerreviews/skills/powerreviews-respond-to-reviews.md
- name: Submit a review server-to-server
  slug: powerreviews-submit-review-server-to-server
  url: https://artifacts.apis.io/powerreviews/skills/powerreviews-submit-review-server-to-server.md
- name: Sync PowerReviews review content into a downstream system
  slug: powerreviews-sync-reviews-to-crm
  url: https://artifacts.apis.io/powerreviews/skills/powerreviews-sync-reviews-to-crm.md
slug: powerreviews
tags:
- E-Commerce
- Ratings and Reviews
- User Generated Content
- Retail
- Marketing
- Syndication
- Questions and Answers
- Product Data
website: https://www.powerreviews.com/
---
