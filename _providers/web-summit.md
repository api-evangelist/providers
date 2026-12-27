---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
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
    mcp_server: documented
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Web Summit attendee platform provides conference scheduling, attendee discovery, and networking capabilities through the Web Summit mobile app and web portal. Attendees can browse sessions, discov
  name: Web Summit Attendee Platform
  slug: attendee-platform
- description: The Web Summit Startup Programme (ALPHA and BETA tracks) provides early-stage companies with exhibition space, investor meeting access, masterclass eligibility, and entry into the PITCH competition. T
  name: Web Summit Startup Programme
  slug: startup-programme
- description: The Web Summit Developer Programme provides free ticket access for active developers and open source contributors. The programme includes dedicated content tracks like Developer Summit, AI Summit, Saa
  name: Web Summit Developer Programme
  slug: developer-programme
artifact_total: 26
common:
- group: commercial
  href: https://artifacts.apis.io/web-summit/plans/web-summit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/web-summit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/web-summit/rate-limits/web-summit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/web-summit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/web-summit/finops/web-summit-finops.yml
  title: ''
  type: FinOps
  url: finops/web-summit-finops.yml
- group: auth
  href: https://artifacts.apis.io/web-summit/security/web-summit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/web-summit-domain-security.yml
- group: company
  title: Web Summit Website
  type: Website
  url: https://websummit.com/
- group: company
  title: About Web Summit
  type: Website
  url: https://about.websummit.com/
- group: docs
  title: Web Summit Schedule
  type: Documentation
  url: https://websummit.com/schedule/
- group: commercial
  title: Web Summit Tickets
  type: Pricing
  url: https://websummit.com/tickets/attendees/
- group: company
  title: Web Summit Partners
  type: Partners
  url: https://websummit.com/partners/
- group: company
  title: Web Summit Blog
  type: Blog
  url: https://websummit.com/blog/
- group: operate
  title: Web Summit Support
  type: Support
  url: https://support.websummit.com/support/home
- group: commercial
  title: Web Summit Privacy Policy
  type: PrivacyPolicy
  url: https://about.websummit.com/privacy/
- group: commercial
  title: Web Summit Terms and Conditions
  type: TermsOfService
  url: https://about.websummit.com/website-terms-and-conditions/
- group: build
  title: Web Summit GitHub Organization
  type: GitHubOrganization
  url: https://github.com/websummit
- group: learn
  title: Web Summit YouTube
  type: YouTube
  url: https://www.youtube.com/websummit
- group: company
  title: Web Summit LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/web-summit
- group: build
  title: ''
  type: Integrations
  url: https://websummit.com/partners/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/websummit/postgres-mcp
- group: agent
  title: ''
  type: LlmsText
  url: https://websummit.com/llms.txt
created: '2026-05-03'
description: Web Summit is one of the world's largest technology conferences, held annually in Lisbon, Portugal each November. Founded in 2009, it attracts over 70,000 attendees including founders, investors, policymakers, and executives. Web Summit operates a proprietary event technology platform using data analytics and network science to facilitate attendee connections and meeting scheduling. The organization also runs Collision (Toronto), RISE (Hong Kong), Web Summit Rio, Web Summit Qatar, and Web Summit Vancouver.
features:
- description: Data-driven attendee matching and discovery using network science to connect relevant participants.
  name: Attendee Discovery
- description: One-on-one meeting scheduling tools allowing attendees to book time with other participants.
  name: Meeting Scheduling
- description: Browse, search, and bookmark sessions across multiple conference tracks.
  name: Session Management
- description: iOS and Android mobile app for full event management, networking, and navigation.
  name: Mobile App
- description: Dedicated exhibition space and programming for ALPHA and BETA stage startups.
  name: Startup Showcase
- description: Structured networking events and matchmaking between startups and investors.
  name: Investor Networking
- description: Specialized conference tracks for developers including Developer Summit, AI Summit, and SaaS Summit.
  name: Developer Tracks
- description: Multi-city conference portfolio spanning Lisbon, Toronto, Hong Kong, Rio de Janeiro, Doha, and Vancouver.
  name: Global Events
finops:
- has_sources: false
  method: generated
  name: Web Summit Finops
  primary_unit: request
  service_category: API
  slug: web-summit-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/web-summit.png
integrations:
- description: Web Summit app is available on iOS App Store and Google Play Store for attendee event management.
  name: Mobile Platforms
- description: Attendees can connect LinkedIn profiles to the Web Summit platform for professional networking.
  name: LinkedIn
- description: Web Summit uses email marketing and transactional email for attendee communications and updates.
  name: Email Platforms
- description: Ticket sales are processed through secure payment gateways for individual and corporate ticket purchases.
  name: Payment Processing
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: Web Summit
nav: Providers
network: true
overview: 'Web Summit is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Conferences, Event, Networking, and Technology.


  Web Summit''s developer surface includes documentation, pricing, engineering blog, support, YouTube channel, and 14 more developer resources.'
plans:
- name: Web Summit Plans Pricing
  plan_count: 3
  slug: web-summit-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Web Summit Rate Limits
  slug: web-summit-rate-limits
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.5
  coverage:
    artifact_dirs: 9
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 60.0
    operational_transparency: 11.9
  previous_composite: 18.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/web-summit/web-summit-2026-06-20T201325.png
security:
- kind: domain-security
  name: Web Summit Domain Security
  slug: web-summit-domain-security
  summary_line: TLSv1.3 · DMARC
slug: web-summit
tags:
- Conferences
- Event
- Networking
- Technology
use_cases:
- description: Early-stage startups apply to the ALPHA/BETA programme to pitch investors and gain visibility at the event.
  name: Startup Fundraising
- description: Developers attend specialized summit tracks to learn from engineering leaders at leading technology companies.
  name: Developer Learning
- description: Corporate technology teams attend to build partnerships, identify vendors, and understand market trends.
  name: Enterprise Networking
- description: Companies use the conference platform to connect with top technical talent in a concentrated networking environment.
  name: Talent Recruitment
- description: Companies use Web Summit's media presence and audience to launch new products and announcements.
  name: Product Launch
- description: Researchers, analysts, and press use the event to interview founders and observe emerging technology trends.
  name: Market Research
website: https://websummit.com/
---
