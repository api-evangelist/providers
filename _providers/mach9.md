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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 17.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/mach9/well-known/mach9-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mach9-well-known.yml
- group: other
  href: https://artifacts.apis.io/mach9/hosts/mach9-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mach9-hosts.yml
- group: build
  href: https://artifacts.apis.io/mach9/integrations/mach9-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mach9-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mach9/vendors/mach9-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mach9-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mach9/security/mach9-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mach9-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mach9.ai/
- group: company
  title: ''
  type: Blog
  url: https://mach9.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://mach9.ai/get-started
- group: company
  title: ''
  type: Newsroom
  url: https://mach9.ai/news
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.mach9.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mach9.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/20709218
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mach9geo/
- group: company
  title: ''
  type: Careers
  url: https://mach9.ai/careers
created: '2026-12-23'
description: Mach9 (Mach9 Robotics Inc.) makes AI CAD software for civil engineering. It turns reality-capture data from mobile mapping, terrestrial SLAM and aerial scans into finished engineering deliverables, drafting features automatically at centimeter-level accuracy and at infrastructure scale. Its customers include survey and engineering firms, electric utilities, telecommunications providers and transportation agencies. Mach9 was founded in 2021, is backed by Y Combinator and is headquartered in San Francisco. It does not publish a public developer API.
image: https://mach9.ai/mach9-assets/images/mach9-share-default-20261104.jpg
layout: provider
modified: '2026-12-23'
name: Mach9
nav: Providers
network: true
overview: 'Mach9 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Civil Engineering, CAD, Artificial Intelligence, and Reality Capture.


  Mach9''s developer surface includes engineering blog, getting-started guide, and 12 more developer resources.'
plans:
- name: Mach9 Plans Pricing
  plan_count: 0
  slug: mach9-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Mach9 Rate Limits
  slug: mach9-rate-limits
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 12.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.97
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 50.0
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mach9 Domain Security
  slug: mach9-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mach9
tags:
- Company
- Civil Engineering
- CAD
- Artificial Intelligence
- Reality Capture
- LiDAR
- Mobile Mapping
- Surveying
- Geospatial
website: https://mach9.ai/
---
