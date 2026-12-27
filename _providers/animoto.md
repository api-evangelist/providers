---
access_model:
  confidence: medium
  label: Public self-service product; API access closed
  onboarding: unknown
  pricing: unknown
  public: true
  source:
  - https://animoto.com/pricing
  - https://animoto.com/sign-up
  - https://api.animoto.com/jobs/
  trial: true
  try_now: true
agent_readiness:
  band: human-only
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Animoto API is a partner-facing RESTful web service for programmatically directing and rendering videos from images, video clips, music and text. The host is live and authenticating (HTTP Basic, r
  name: Animoto API
  slug: api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://animoto.com/
- group: company
  title: ''
  type: Blog
  url: https://animoto.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://animoto.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.animoto.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://animoto.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://animoto.com/log_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://animoto.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://animoto.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/animoto
- group: auth
  title: ''
  type: Compliance
  url: https://help.animoto.com/hc/en-us/articles/360004421634-General-Data-Protection-Regulation-GDPR-and-Animoto
- group: auth
  href: https://artifacts.apis.io/animoto/security/animoto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/animoto-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/animoto/authentication/animoto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/animoto-authentication.yml
- group: build
  href: https://artifacts.apis.io/animoto/packages/animoto-packages.yml
  title: ''
  type: Packages
  url: packages/animoto-packages.yml
- group: build
  href: https://artifacts.apis.io/animoto/packages/animoto-packages.yml
  title: ''
  type: SDKs
  url: packages/animoto-packages.yml
- group: commercial
  href: https://artifacts.apis.io/animoto/plans/animoto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/animoto-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/animoto/rate-limits/animoto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/animoto-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/animoto/lifecycle/animoto-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/animoto-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/animoto/changelog/animoto-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/animoto-changelog.yml
- group: design
  href: https://artifacts.apis.io/animoto/conformance/animoto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/animoto-conformance.yml
- group: agent
  href: https://artifacts.apis.io/animoto/llms/animoto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/animoto-llms.txt
- group: commercial
  href: https://artifacts.apis.io/animoto/terms/animoto-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/animoto-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/animoto/privacy/animoto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/animoto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/animoto/eligibility/animoto-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/animoto-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/animoto/ai-preferences/animoto-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/animoto-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/animoto/data-license/animoto-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/animoto-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: 'Animoto''s API host api.animoto.com is live and answers every path with HTTP 401 and WWW-Authenticate: Basic realm="Application", while the public developer surface has been withdrawn — animoto.com/developer returns 200 but serves the marketing homepage byte-for-byte and the help center''s "Developer Resources" section (id 200768337) contains zero published articles.'
  evidence:
  - status: 401
    url: https://api.animoto.com/jobs/
  - status: 200
    url: https://animoto.com/developer
  - status: 0
    url: https://developer.animoto.com/
  - status: 404
    url: https://animoto.com/.well-known/agent-card.json
  - status: 200
    url: https://rubygems.org/api/v1/gems/animoto.json
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: 'Animoto is a cloud-based video creation platform, founded in 2006 and headquartered in New York City, that lets anyone turn photos, video clips, screen recordings and music into professional-looking videos through a drag-and-drop web editor and a large library of customizable templates. It is widely used for marketing and social-media videos, e-commerce and product promos, slideshows, real-estate tours, training and internal communications, and personal celebration videos, and is sold as subscription SaaS across free, Basic, Professional and Professional Plus tiers. Animoto is part of the Redbrick family of brands. It was surfaced as a portfolio company of kindred-ventures. Animoto formerly ran a partner-facing REST API for programmatic video directing and rendering: the API host api.animoto.com is still live and answers every request with an HTTP Basic challenge, but the developer program around it has been retired — animoto.com/developer now serves the marketing homepage,
  developer.animoto.com and the documented partner sandbox hosts no longer resolve, the help center Developer Resources section is empty, and the official Animoto API Ruby client has not been released since 2013.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/animoto.png
layout: provider
modified: '2026-08-13'
name: Animoto
nav: Providers
network: true
overview: 'Animoto is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Video, Video Creation, and Video Editing.


  Animoto''s developer surface includes engineering blog, pricing, support, signup flow, authentication, changelog, and 19 more developer resources.'
plans:
- name: Animoto Plans Pricing
  plan_count: 4
  slug: animoto-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Animoto Rate Limits
  slug: animoto-rate-limits
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 32.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.48
  coverage:
    artifact_dirs: 21
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 33.5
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
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/animoto/animoto-2026-10-11T142341.png
security:
- kind: authentication
  name: Animoto Authentication
  slug: animoto-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Animoto Domain Security
  slug: animoto-domain-security
  summary_line: TLSv1.3 · DMARC
slug: animoto
tags:
- Company
- Consumer
- Video
- Video Creation
- Video Editing
- Slideshow
- Marketing
- Social Media
- Content Creation
- Software-as-a-Service
website: https://animoto.com/
---
