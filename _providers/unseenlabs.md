---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/unseenlabs/hosts/unseenlabs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unseenlabs-hosts.yml
- group: build
  href: https://artifacts.apis.io/unseenlabs/integrations/unseenlabs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/unseenlabs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/unseenlabs/vendors/unseenlabs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unseenlabs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/unseenlabs/security/unseenlabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unseenlabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unseenlabs.com/en/
- group: company
  title: ''
  type: Blog
  url: https://unseenlabs.com/en/news/
- group: operate
  title: ''
  type: Support
  url: https://unseenlabs.com/en/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unseenlabs.com/en/privacy-policy/
- group: commercial
  title: ''
  type: LegalNotice
  url: https://unseenlabs.com/en/legal-notice/
- group: company
  title: ''
  type: PressCenter
  url: https://unseenlabs.com/en/press-center/
- group: company
  title: ''
  type: Careers
  url: https://careers.werecruit.io/en/unseenlabs
- group: company
  title: ''
  type: LinkedIn
  url: https://fr.linkedin.com/company/unseenlabs
- group: other
  title: ''
  type: X
  url: https://x.com/unseenlabs
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCB_r4fheho1CQaLGdrzCECw
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/unseenlabs
- group: other
  title: ''
  type: X-SecondaryMarketListing
  url: https://equityzen.com/company/unseenlabs
created: '2026-12-24'
description: Unseenlabs (UNSEENLABS SAS, registered in Rennes, France; headquartered in Cesson-Sevigne) is a space company founded in 2015 by the Galic brothers that operates a constellation of satellites for space-based radio-frequency (RF) detection, geolocation and characterisation. It supplies maritime domain awareness to governments, fisheries, marine insurers, shipowners, offshore operators, NGOs and data integrators, detecting vessels independently of declarative systems such as AIS, and is extending its RF intelligence to land and multi-domain surveillance. Customers can task detections or receive an RF data delivery service. The public website publishes no developer portal, API documentation or public API.
image: https://unseenlabs.com/app/themes/default/assets/images/front/logo-share-6a75f4d596.jpg
layout: provider
modified: '2026-12-24'
name: Unseenlabs
nav: Providers
network: true
overview: 'Unseenlabs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Satellite, RF Detection, and Maritime Domain Awareness.


  Unseenlabs'' developer surface includes engineering blog, support, YouTube channel, and 13 more developer resources.'
plans:
- name: Unseenlabs Plans Pricing
  plan_count: 0
  slug: unseenlabs-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Unseenlabs Rate Limits
  slug: unseenlabs-rate-limits
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.54
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unseenlabs Domain Security
  slug: unseenlabs-domain-security
  summary_line: TLSv1.3 · HSTS
slug: unseenlabs
tags:
- Company
- Space
- Satellite
- RF Detection
- Maritime Domain Awareness
- Geospatial Intelligence
- Surveillance
- France
website: https://unseenlabs.com/en/
---
