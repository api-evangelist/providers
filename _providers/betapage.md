---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
  - security
  - '{''url'': ''https://betapage.co/'', ''status'': 301, ''note'': ''declared website redirects to https://pitchwall.co/ — a different registrable domain (betapage.co -> pitchwall.co), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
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
api_count: 0
artifact_total: 16
common:
- group: auth
  href: https://artifacts.apis.io/betapage/security/betapage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/betapage-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/betapage
- group: company
  title: ''
  type: Website
  url: https://betapage.co/
- group: start
  title: ''
  type: Portal
  url: https://betapage.co/submit
- group: company
  title: ''
  type: Blog
  url: https://blog.betapage.co/
- group: operate
  title: ''
  type: Support
  url: https://help.betapage.co/
- group: other
  title: ''
  type: X
  url: https://x.com/beta_page
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/betapage.co/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/betapage
- group: commercial
  title: ''
  type: Pricing
  url: https://pitchwall.co/pages/advertise
- group: commercial
  href: https://artifacts.apis.io/betapage/plans/betapage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/betapage-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/betapage/rate-limits/betapage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/betapage-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/betapage/regulatory/betapage-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/betapage-regulatory-posture.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pitchwall.co/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pitchwall.co/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pitchwall.co/pages/privacy-policy
- group: operate
  title: ''
  type: FAQ
  url: https://pitchwall.co/pages/faqs
- group: operate
  title: ''
  type: Contact
  url: https://pitchwall.co/pages/contact
coverage:
  checked: '2026-09-19'
  detail: 'BetaPage is now PitchWall (every betapage.co path 301s to pitchwall.co) and neither brand ships a developer program: pitchwall.co/api, /docs, /developers and /openapi.json all 404, api.betapage.co and api.pitchwall.co do not resolve, the GitHub org has 0 repositories, and the word "API" appears nowhere on the home page, FAQ, advertise page or help center.'
  evidence:
  - status: 301
    url: https://betapage.co/
  - status: 404
    url: https://pitchwall.co/api
  - status: 404
    url: https://pitchwall.co/openapi.json
  - status: 404
    url: https://pitchwall.co/developers
  - status: 404
    url: https://pitchwall.co/.well-known/agent-card.json
  - status: 200
    url: https://github.com/betapage
  reason: no-developer-program
  state: none
created: '2026-04-19'
description: BetaPage was a startup discovery and listing platform where founders, makers, and early adopters could discover and submit beta-stage and newly launched tech products. The platform served a community of 65,000+ startup founders and tech enthusiasts with 40,000+ tech products listed. BetaPage has since rebranded and redirects to PitchWall (pitchwall.co), an AI product discovery platform. No public developer API has been identified for BetaPage or its successor PitchWall.
features:
- description: Submit and list beta-stage or newly launched tech products for community discovery.
  name: Startup Listing
- description: Community members upvote products, with top-voted products appearing on the homepage.
  name: Community Upvoting
- description: Startups are published instantly upon submission for immediate community exposure.
  name: Instant Publishing
- description: Paid featured placements on the homepage and through the newsletter for expanded reach.
  name: Featured Listings
- description: Newsletter with 30,000+ subscribers distributes featured startups to an engaged audience.
  name: Newsletter Distribution
- description: A dedicated deals section offering discounts on startup products.
  name: Deals Section
- description: Founders gain beta subscribers, early adopters, and traffic through the platform.
  name: Beta Subscriber Acquisition
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/betapage.png
integrations:
- description: BetaPage has rebranded and now redirects to PitchWall (pitchwall.co), an AI product discovery platform.
  name: PitchWall
layout: provider
modified: '2026-09-19'
name: BetaPage
nav: Providers
network: true
overview: 'BetaPage is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Startups, Product Launch, Startup Directory, Early Adopters, and Beta Testing.


  BetaPage''s developer surface includes developer portal, engineering blog, support, pricing, FAQ, and 13 more developer resources.'
plans:
- name: BetaPage Plans Pricing
  plan_count: 4
  slug: betapage-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: BetaPage Rate Limits
  slug: betapage-rate-limits
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 17.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.09
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 17.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/betapage/betapage-2026-06-20T173155.png
security:
- kind: domain-security
  name: BetaPage Domain Security
  slug: betapage-domain-security
  summary_line: TLSv1.3
slug: betapage
tags:
- Startups
- Product Launch
- Startup Directory
- Early Adopters
- Beta Testing
use_cases:
- description: Gain initial product visibility and beta users by submitting a product to BetaPage.
  name: Startup Launch Visibility
- description: Reach a community of 65,000+ early adopters and tech enthusiasts at product launch.
  name: Early Adopter Acquisition
- description: Browse and discover newly launched tech products across various categories.
  name: Product Discovery
- description: Collect early user feedback from an engaged community of startup enthusiasts.
  name: Feedback Collection
- description: Distribute product announcements to 30,000+ newsletter subscribers via featured listings.
  name: Newsletter Marketing
website: https://betapage.co/
---
