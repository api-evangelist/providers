---
access_model:
  confidence: medium
  gated: private
  gated_source:
  - tag:No Public API
  label: Free trial
  onboarding: unknown
  pricing: free-trial
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: true
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Logical surface for Podia products - online courses, digital downloads, coaching, and webinars. Podia does not expose a public REST API for products; enrollment can only be automated through the Zapie
  name: Podia Products API
  provenance: unpublished
  slug: podia-products-api
- description: Logical surface for Podia customers, email audience, and tags. No public REST API exists. Through Zapier, Podia can add someone to your audience and subscribe them for email, apply and react to tags (
  name: Podia Customers and Audience API
  provenance: unpublished
  slug: podia-customers-audience-api
- description: Logical surface for Podia communities and membership plans. No public REST API is documented. Zapier exposes "Someone Joins Community" and "Someone Leaves Community" triggers, plus actions to add or r
  name: Podia Community API
  provenance: unpublished
  slug: podia-community-api
- description: Logical surface for Podia sales and orders. No public REST API or webhook is available to receive order data. Zapier surfaces a "New Sale" trigger that fires when someone purchases a free or paid cour
  name: Podia Sales API
  provenance: unpublished
  slug: podia-sales-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/podia/security/podia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/podia-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/podiadotcom
- group: company
  title: ''
  type: Website
  url: https://www.podia.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.podia.com/en/articles/11371075-does-podia-have-a-public-api-or-webhooks
- group: build
  title: ''
  type: Integrations
  url: https://zapier.com/apps/podia/integrations
- group: commercial
  href: https://artifacts.apis.io/podia/plans/podia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/podia-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/podia/rate-limits/podia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/podia-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/podia/llms/podia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/podia-llms.txt
- group: operate
  href: https://artifacts.apis.io/podia/changelog/podia-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/podia-changelog.yml
- group: design
  href: https://artifacts.apis.io/podia/lifecycle/podia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/podia-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://podia.statuspage.io
- group: design
  href: https://artifacts.apis.io/podia/components/podia-components.yml
  title: ''
  type: Components
  url: components/podia-components.yml
- group: design
  href: https://artifacts.apis.io/podia/data-model/podia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/podia-data-model.yml
- group: design
  href: https://artifacts.apis.io/podia/conformance/podia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/podia-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.podia.com/dpa
- group: build
  href: https://artifacts.apis.io/podia/integrations/podia-zapier-surface.yml
  title: ''
  type: Integrations
  url: integrations/podia-zapier-surface.yml
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.podia.com
- group: operate
  title: ''
  type: Support
  url: https://help.podia.com
- group: company
  title: ''
  type: Blog
  url: https://www.podia.com/articles
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/podia
- group: commercial
  title: ''
  type: Pricing
  url: https://www.podia.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.podia.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.podia.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.podia.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.podia.com/privacy
- group: commercial
  href: https://artifacts.apis.io/podia/terms/podia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/podia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/podia/privacy/podia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/podia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/podia/eligibility/podia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/podia-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/podia/data-license/podia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/podia-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: 'Podia''s own help center article "Does Podia have a public API or webhooks?" answers itself in one line - "Podia does not offer a public API or webhooks" - and every contract probe agreed: api.podia.com resolves but serves an HTML 404 at /openapi.json, /swagger.json, /api-docs and /graphql, and developers.podia.com, developer.podia.com and docs.podia.com do not exist.'
  evidence:
  - status: 200
    url: https://help.podia.com/en/articles/11371075-does-podia-have-a-public-api-or-webhooks.md
  - status: 404
    url: https://api.podia.com/openapi.json
  - status: 404
    url: https://developers.podia.com/
  - status: 404
    url: https://www.podia.com/.well-known/agent-card.json
  - status: 200
    url: https://help.podia.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-07-05'
description: 'Podia is an all-in-one creator platform for selling online courses, digital downloads, coaching, webinars, and memberships, with a website builder, blog, communities, and built-in email marketing. As of this review, Podia does NOT offer a public or partner developer API and does not expose webhooks. The company''s own help center states plainly that "Podia does not offer a public API or webhooks," and directs builders to Zapier as the only supported integration path. The logical resources below (products, customers/audience, community, and sales) are therefore documented as endpointsModeled - they reflect the objects and events Podia surfaces through its Zapier app, not a first-party REST API. There is no published base URL, authentication scheme, or OpenAPI description to catalog. What Podia does publish, and what this profile captures, is a real client-side surface: an Advanced JavaScript tracking API exposing Podia.Customer and Podia.Conversion objects plus three DOM CustomEvents
  on every storefront page, an embeddable email-capture form that POSTs to a per-creator subscriptions endpoint, and a 509-link llms.txt at help.podia.com that renders every help article as markdown. Podia also runs a public Atlassian status page and a Beamer changelog, and allows GPTBot, ClaudeBot and PerplexityBot in robots.txt - the missing agent surface here is a missing API product, not an anti-AI posture.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/podia.png
layout: provider
modified: '2026-08-13'
name: Podia
nav: Providers
network: true
overview: 'Podia publishes no API. The 4 entries listed on the [APIs.io](https://apis.io/) network are product areas recorded for completeness, each marked as not an API. Tagged areas include Creator Economy, Online Courses, Digital Products, Membership, and Email Marketing.


  Podia''s developer surface includes documentation, changelog, support, engineering blog, pricing, signup flow, and 23 more developer resources.'
plans:
- name: Podia Plans Pricing
  plan_count: 3
  slug: podia-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Podia Rate Limits
  slug: podia-rate-limits
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 34.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.9
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 69.6
    operational_transparency: 42.9
  previous_composite: 34.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/podia/podia-2026-10-11T192815.png
security:
- kind: domain-security
  name: Podia Domain Security
  slug: podia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: podia
tags:
- Creator Economy
- Online Courses
- Digital Products
- Membership
- Email Marketing
- Zapier Only
- Creator Platform
- Community
- Website Builder
- Client-Side JavaScript
website: https://www.podia.com
---
