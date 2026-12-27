---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/wanderlog/plans/wanderlog-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wanderlog-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wanderlog/components/wanderlog-components.yml
  title: ''
  type: Components
  url: components/wanderlog-components.yml
- group: auth
  href: https://artifacts.apis.io/wanderlog/security/wanderlog-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/wanderlog-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/wanderlog/conformance/wanderlog-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wanderlog-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wanderlog/well-known/wanderlog-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wanderlog-well-known.yml
- group: other
  href: https://artifacts.apis.io/wanderlog/hosts/wanderlog-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wanderlog-hosts.yml
- group: build
  href: https://artifacts.apis.io/wanderlog/integrations/wanderlog-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wanderlog-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wanderlog/vendors/wanderlog-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wanderlog-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.wanderlog.com/
- group: auth
  href: https://artifacts.apis.io/wanderlog/security/wanderlog-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wanderlog-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wanderlog/security/wanderlog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wanderlog-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wanderlog.com
- group: company
  title: ''
  type: Blog
  url: https://wanderlog.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.wanderlog.com/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://wanderlog.com/pro
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wanderlog.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wanderlog.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://wanderlog.com/register
- group: start
  title: ''
  type: Login
  url: https://wanderlog.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wanderlog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://wanderlog.com/privacy
coverage:
  checked: '2026-12-24'
  detail: Wanderlog is a consumer trip-planning app whose site, footer and help center offer no API, developer docs or partner program; api.wanderlog.com serves the marketing homepage, /llms.txt is 404, and the only machine surfaces are embeddable mapEmbed iframes for bloggers.
  evidence:
  - status: 200
    url: https://wanderlog.com
  - status: 200
    url: https://api.wanderlog.com/
  - status: 404
    url: https://wanderlog.com/llms.txt
  - status: 200
    url: https://wanderlog.com/embed-travel-map-on-blog
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Wanderlog (Travelchime Inc., San Francisco, a Y Combinator company) makes a consumer travel itinerary and road trip planner for web, iOS and Android: collaborative trip plans, places lists, daily itineraries on a map, reservation import by email forwarding or Gmail scanning, budgeting and bill splitting, travel guides, and free embeddable travel maps for bloggers. A paid Pro tier adds offline access, route optimization, Google Maps export and AI assistance. Wanderlog publishes no public API or developer program.'
image: https://wanderlog.com/assets/Routes__defaultOGImage.png
layout: provider
modified: '2026-12-24'
name: Wanderlog
nav: Providers
network: true
overview: 'Wanderlog is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Trip Planning, Itineraries, and Maps.


  Wanderlog''s developer surface includes documentation, engineering blog, support, pricing, signup flow, and 16 more developer resources.'
plans:
- name: Wanderlog Plans Pricing
  plan_count: 2
  slug: wanderlog-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.76
      facet: regulatory
      mean: 15.1
      score: 33.5
      weight: 0.15
    base: 22.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 14.3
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
    score: 33.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wanderlog Domain Security
  slug: wanderlog-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Wanderlog Vulnerability Disclosure
  slug: wanderlog-vulnerability-disclosure
  summary_line: no policy recorded
slug: wanderlog
tags:
- Company
- Travel
- Trip Planning
- Itineraries
- Maps
- Consumer App
- Mobile App
website: https://wanderlog.com
---
