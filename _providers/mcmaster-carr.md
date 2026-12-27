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
- group: other
  href: https://artifacts.apis.io/mcmaster-carr/hosts/mcmaster-carr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcmaster-carr-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcmaster-carr/vendors/mcmaster-carr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcmaster-carr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mcmaster-carr/security/mcmaster-carr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcmaster-carr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mcmaster.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.mcmaster.com/help/api
- group: docs
  title: ''
  type: Documentation
  url: https://www.mcmaster.com/help/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.mcmaster.com/help/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mcmaster.com/help/api
- group: operate
  title: ''
  type: Support
  url: https://www.mcmaster.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mcmaster.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mcmaster.com/privacy
created: '2026-11-16'
description: McMaster-Carr is a leading industrial supply company offering a vast catalog of products ranging from raw materials to specialized hardware. Their website provides detailed product information, pricing, and ordering capabilities for engineers, manufacturers, and maintenance professionals. The site includes resources such as API documentation, eProcurement integration, and support channels, reflecting a comprehensive online commerce platform for industrial needs.
image: https://images1.mcmaster.com/init/gfx/mcmlogo_1200x630.png?ver=1783591692
layout: provider
modified: '2026-11-16'
name: McMaster-Carr
nav: Providers
network: true
overview: 'McMaster-Carr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Industrial, Supplies, Catalog, and Engineering.


  McMaster-Carr''s developer surface includes documentation, API reference, getting-started guide, support, and 7 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 15.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.76
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.8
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcmaster-carr/mcmaster-carr-2026-12-08T230407.png
security:
- kind: domain-security
  name: McMaster-Carr Domain Security
  slug: mcmaster-carr-domain-security
  summary_line: TLSv1.2 · DMARC
slug: mcmaster-carr
tags:
- Company
- Industrial
- Supplies
- Catalog
- Engineering
website: https://www.mcmaster.com/
---
