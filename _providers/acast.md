---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Acast Agentic Access
  operation_count: 8
  slug: acast-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- description: Register HTTP callback URLs to receive real-time notifications when events occur on your account - for example when a new episode is published. Webhooks are server-to-endpoint HTTP callbacks, not a bi
  name: Acast Webhooks
  slug: acast-webhooks-api
- baseURL: https://api.acast.com
  baseurl_source: declared
  description: Place or update ad markers on an episode for dynamic ad insertion.
  name: Acast Ad Markers API
  slug: acast-ad-markers-api
- baseURL: https://api.acast.com
  baseurl_source: declared
  description: Create, read, update, and delete episodes within a show.
  name: Acast Episodes API
  slug: acast-episodes-api
- baseURL: https://api.acast.com
  baseurl_source: declared
  description: Read podcast show metadata assigned to the API key's user.
  name: Acast Shows API
  slug: acast-shows-api
artifact_total: 15
collections:
- collection_type: open
  name: Acast Publishing Ad Markers API
  slug: open-acast-ad-markers-api
- collection_type: open
  name: Acast Publishing Ad Markers Episodes API
  slug: open-acast-episodes-api
- collection_type: open
  name: Acast Publishing Ad Markers Shows API
  slug: open-acast-shows-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.acast.com/en/blog
- group: other
  href: https://artifacts.apis.io/acast/capabilities/acast-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/acast-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/acast/agentic-access/acast-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/acast-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/acast/security/acast-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/acast-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/acast/security/acast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acast-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/acast/authentication/acast-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acast-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/acast
- group: company
  title: ''
  type: Website
  url: https://www.acast.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.acast.com/
- group: commercial
  href: https://artifacts.apis.io/acast/plans/acast-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acast-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/acast/rate-limits/acast-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acast-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/acast/finops/acast-finops.yml
  title: ''
  type: FinOps
  url: finops/acast-finops.yml
created: '2026-07-05'
description: Acast is a podcast hosting, distribution, and advertising marketplace that helps creators publish shows, distribute to every major listening platform, and monetize through dynamic ad insertion and sponsorships. Acast exposes a documented public Publishing API for programmatically managing shows and episodes - listing shows and episodes, fetching details, and creating, updating, and deleting episodes - plus placing ad markers and receiving webhook notifications for events like new episode publications. The API is documented openly at developers.acast.com, but access is gated - an X-API-Key credential is issued by Acast's customer success team to accounts on the Ace plan or in the Acast Creator Network.
finops:
- has_sources: true
  method: generated
  name: Acast Finops
  primary_unit: ''
  service_category: Media and Podcasting
  slug: acast-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/acast.png
layout: provider
modified: '2026-10-06'
name: Acast
nav: Providers
network: true
overview: 'Acast publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Ad Markers API, Episodes API, Shows API, and 1 more. Tagged areas include Podcasts, Podcast Hosting, Publishing, Advertising, and Monetization.


  The Acast catalog on APIs.io includes 1 Spectral governance ruleset.


  Acast''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Acast Plans Pricing
  plan_count: 4
  slug: acast-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 3
  name: Acast Rate Limits
  slug: acast-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Acast API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: acast-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.39
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 31.0
    discoverability: 66.1
    operational_transparency: 16.7
  previous_composite: 30.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/acast/acast-2026-07-25T181426.png
security:
- kind: authentication
  name: Acast Authentication
  slug: acast-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Acast Domain Security
  slug: acast-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Acast Vulnerability Disclosure
  slug: acast-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: acast
tags:
- Podcasts
- Podcast Hosting
- Publishing
- Advertising
- Monetization
- Media
- Audio
website: https://www.acast.com
---
