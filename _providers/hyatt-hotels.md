---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hyatt's public bug bounty program is documented on HackerOne, but no public developer API is exposed.
  name: Hyatt Hotels Bug Bounty API
  slug: hyatt-hotels-bug-bounty-api
artifact_total: 7
asyncapis:
- description: ''
  name: Hyatt Hotels Webhooks
  slug: hyatt-hotels-webhooks
common:
- group: design
  href: https://artifacts.apis.io/hyatt-hotels/asyncapi/hyatt-hotels-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hyatt-hotels-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/hyatt-hotels/changelog/hyatt-hotels-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hyatt-hotels-changelog.yml
- group: auth
  href: https://artifacts.apis.io/hyatt-hotels/authentication/hyatt-hotels-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hyatt-hotels-authentication.yml
- group: design
  href: https://artifacts.apis.io/hyatt-hotels/conformance/hyatt-hotels-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hyatt-hotels-conformance.yml
- group: other
  href: https://artifacts.apis.io/hyatt-hotels/hosts/hyatt-hotels-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hyatt-hotels-hosts.yml
- group: other
  href: https://artifacts.apis.io/hyatt-hotels/vendors/hyatt-hotels-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hyatt-hotels-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hackerone.com/en/articles/8509950-response-program-setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hackerone.com/
- group: auth
  href: https://artifacts.apis.io/hyatt-hotels/security/hyatt-hotels-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyatt-hotels-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hyatt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hyatt
- group: company
  title: ''
  type: Website
  url: https://www.hyatt.com/
- group: company
  title: ''
  type: Website
  url: https://about.hyatt.com/
- group: auth
  href: https://artifacts.apis.io/hyatt-hotels/security/hyatt-hotels-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hyatt-hotels-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/hyatt
- group: commercial
  href: https://artifacts.apis.io/hyatt-hotels/plans/hyatt-hotels-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hyatt-hotels-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hyatt-hotels/rate-limits/hyatt-hotels-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hyatt-hotels-rate-limits.yml
- group: company
  title: ''
  type: Newsroom
  url: https://newsroom.hyatt.com/
- group: company
  title: ''
  type: Careers
  url: https://careers.hyatt.com/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.hyatt.com/overview/default.aspx
created: '2026-03-24'
description: 'Hyatt Hotels Corporation (NYSE: H) is a Chicago-headquartered global hospitality company that develops, owns, operates, manages, franchises and licenses hotels, resorts, branded residences and vacation-ownership properties across brands including Park Hyatt, Grand Hyatt, Hyatt Regency, Andaz, Alila, Thompson Hotels, Hyatt Centric, Hyatt Place, Hyatt House and Miraval. No Hyatt developer portal, API reference, machine-readable contract or first-party SDK was found on any reachable Hyatt host or in any public registry as of September 2026; api.hyatt.com resolves to a live but undocumented gateway, and hyatt.com sits behind an edge bot challenge no automated client can read. Partner connectivity runs through third parties (Hapi for event streams and transactional APIs, Sabre SynXis for reservations), and Hyatt''s conversational surface ships as a Hyatt-branded app inside ChatGPT rather than an endpoint Hyatt hosts. Hyatt has run a public HackerOne bug bounty program since January
  2019.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hyatt-hotels.png
layout: provider
modified: '2026-09-13'
name: Hyatt Hotels
nav: Providers
network: true
overview: 'Hyatt Hotels is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Hospitality, Hotels, Travel, Lodging, and Resorts.


  The Hyatt Hotels catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Hyatt Hotels'' developer surface includes changelog, authentication, getting-started guide, documentation, and 16 more developer resources.'
plans:
- name: Hyatt Hotels Plans Pricing
  plan_count: 0
  slug: hyatt-hotels-plans-pricing
press:
- date: ''
  title: Hyatt opens up ChatGPT to employees
  url: https://www.phocuswire.com/news/technology/hyatt-chatgpt-enterprise
- date: ''
  title: Way's Premier Experiential Platform Powers Ancillary and ...
  url: https://www.prnewswire.com/news-releases/ways-premier-experiential-platform-powers-ancillary-and-loyalty-experiences-for-hyatt-302537321.html
- date: ''
  title: Bullish Hoplamazian talks AI, 2026 pace, more
  url: https://www.hotelinvestmenttoday.com/Financials/C-Corps/Bullish-Hoplamazian-talks-AI-2026-pace-more
- date: ''
  title: Hyatt Unveils New Suite of Events Offerings, Together by ...
  url: https://newsroom.hyatt.com/together_by_hyatt
- date: ''
  title: 'Transforming Hospitality: AI''s Game-Changing Role in Hotels'
  url: https://transformhospitality.com/blog/transforming-hospitality-ais-game-changing-role-in-hotels/
random_paper: 14
rate_limits:
- limit_count: 0
  name: Hyatt Hotels Rate Limits
  slug: hyatt-hotels-rate-limits
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 28.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.41
  coverage:
    artifact_dirs: 21
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 32.6
    discoverability: 58.9
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 30.4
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
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hyatt-hotels/hyatt-hotels-2026-10-11T190449.png
security:
- kind: authentication
  name: Hyatt Hotels Authentication
  slug: hyatt-hotels-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hyatt Hotels Domain Security
  slug: hyatt-hotels-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Hyatt Hotels Vulnerability Disclosure
  slug: hyatt-hotels-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: hyatt-hotels
tags:
- Hospitality
- Hotels
- Travel
- Lodging
- Resorts
- Loyalty
- Reservations
- Fortune 1000
website: https://www.hyatt.com/
---
