---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/skycell/llms/skycell-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skycell-llms.txt
- group: other
  href: https://artifacts.apis.io/skycell/hosts/skycell-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/skycell-hosts.yml
- group: build
  href: https://artifacts.apis.io/skycell/integrations/skycell-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/skycell-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skycell/vendors/skycell-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/skycell-vendors.yml
- group: auth
  href: https://artifacts.apis.io/skycell/security/skycell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skycell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skycell.ch
- group: company
  title: ''
  type: Blog
  url: https://blog.skycell.ch/blog
- group: start
  title: ''
  type: Login
  url: https://booking.skycell.ch/
- group: operate
  title: ''
  type: Support
  url: https://skycell.ch/services/asset-tracking/support
- group: operate
  title: ''
  type: Contact
  url: https://skycell.ch/about-us/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skycell.ch/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skycell.ch/booking-terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/skycell-ag/
created: '2026-12-21'
description: SkyCell AG is a Swiss cold supply chain company serving the pharmaceutical industry. It offers temperature-controlled pharma containers (1500X, 6500X, 1500DF) with door-to-door service and real-time insights, supply chain orchestration through Validaide and its IoT X / IoT X Connect monitoring products, and asset tracking for ULDs and special cargo with IoT ULD Track and IoT Duo. Customers book shipments through the SkyCell booking portal. No public developer API or API documentation is published on its site.
image: https://skycell.ch/hubfs/Website%20Migration%20Assets/OG/Opengraph_SkyCell.jpg
layout: provider
modified: '2026-12-24'
name: SkyCell
nav: Providers
network: true
overview: 'SkyCell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Cold Chain, Pharmaceuticals, and Supply Chain.


  SkyCell''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.66
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SkyCell Domain Security
  slug: skycell-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skycell
tags:
- Company
- Logistics
- Cold Chain
- Pharmaceuticals
- Supply Chain
- IoT
- Asset Tracking
- Temperature Monitoring
website: https://skycell.ch
---
