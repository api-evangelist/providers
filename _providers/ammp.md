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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/ammp/security/ammp-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ammp-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ammp/security/ammp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ammp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ammp.io
- group: start
  title: ''
  type: Login
  url: https://os.ammp.io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ammp.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.ammp.io/blog
- group: operate
  title: ''
  type: Support
  url: https://www.ammp.io/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.ammp.io/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ammp.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ammp.io/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.ammp.io/trust
- group: other
  href: https://artifacts.apis.io/ammp/privacy/ammp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ammp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ammp/compliance/ammp-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ammp-compliance.yml
created: '2026-07-17'
description: AMMP (AMMP OS) is a distributed energy monitoring and operations platform for operators of commercial and industrial (C&I) solar and battery-storage portfolios. It unifies visibility across multi-vendor fleets, pulling data directly from more than 30 manufacturer cloud platforms and its own AMMP Edge data logger, and layers on monitoring, alerting, stakeholder reporting, commercial (SLA/cost) tracking, and customizable dashboards. AMMP OS monitors over 10,000 sites across 35+ countries and emphasizes vendor independence and ISO/IEC 27001:2022 certified security. Surfaced as a portfolio company of point-nine and enriched by the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ammp.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ammp.io over HTTP.
  name: AMMP MCP Server
  slug: ammp
modified: '2026-07-17'
name: AMMP
nav: Providers
network: true
overview: 'AMMP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Solar, Energy, Renewable Energy, and Monitoring.


  AMMP''s developer surface includes pricing, engineering blog, support, and 10 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 17.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 16.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ammp/ammp-2026-07-25T200104.png
security:
- kind: domain-security
  name: AMMP Domain Security
  slug: ammp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: AMMP Trust Center
  slug: ammp-trust-center
  summary_line: ISO 27001
slug: ammp
tags:
- Company
- Solar
- Energy
- Renewable Energy
- Monitoring
- Asset Management
- Battery Storage
- IoT
- Clean Energy
website: https://www.ammp.io
---
