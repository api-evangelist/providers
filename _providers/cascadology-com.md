---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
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
  score: 8.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'A static STAC 1.0.0 catalog of Cascadology open waterfall data: a CC0 sample collection with approximate WGS84 coordinates, country codes and region tags in GeoJSON, GPX 1.1 and OGC KML 2.2, plus a li'
  name: Cascadology Open Waterfall Data Catalog
  slug: open-waterfall-data-catalog
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/cascadology-com/plans/cascadology-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cascadology-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cascadology-com/conformance/cascadology-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cascadology-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/cascadology-com/a2a/cascadology-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cascadology-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/cascadology-com/hosts/cascadology-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cascadology-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/cascadology-com/integrations/cascadology-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cascadology-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cascadology-com/vendors/cascadology-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cascadology-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://cascadology.com/
- group: auth
  href: https://artifacts.apis.io/cascadology-com/security/cascadology-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cascadology-com-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://cascadology.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://cascadology.com/feed.xml
- group: company
  title: ''
  type: About
  url: https://cascadology.com/blog/about/
- group: operate
  title: ''
  type: FAQ
  url: https://cascadology.com/blog/faq/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/myjfYGcYUg
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cascadology.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://cascadology.com/data-deletion
- group: other
  title: ''
  type: DataProcessing
  url: https://cascadology.com/gdpr
created: '2026-12-23'
description: 'Cascadology (product name Cascadology Waterfall Finder) is a free interactive global map and community for discovering waterfalls, cascades and springs, with country browse pages, hiking details, photos, directions and a mobile app. It publishes machine-readable discovery surfaces rather than a developer API: a STAC 1.0.0 open data catalog of a CC0 waterfall sample in GeoJSON, GPX and KML, a live peak-flow feed built on US National Weather Service alerts, an A2A agent card, WebFinger, OpenSearch, RSS and podcast feeds, and a waterfall seasons iCalendar.'
image: https://cascadology.com/icon-512.png
layout: provider
modified: '2026-12-23'
name: Cascadology
nav: Providers
network: true
overview: 'Cascadology is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Waterfalls, Maps, Travel, and Outdoors.


  Cascadology''s developer surface includes engineering blog, FAQ, and 14 more developer resources.'
plans:
- name: Cascadology Plans Pricing
  plan_count: 1
  slug: cascadology-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Cascadology Rate Limits
  slug: cascadology-com-rate-limits
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 13.3
      score: 13.1
      weight: 0.15
    base: 16.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.54
  coverage:
    artifact_dirs: 12
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cascadology Domain Security
  slug: cascadology-com-domain-security
  summary_line: TLSv1.3
slug: cascadology-com
tags:
- Company
- Waterfalls
- Maps
- Travel
- Outdoors
- Hiking
- Geospatial
- Open Data
website: https://cascadology.com/
---
