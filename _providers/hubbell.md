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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/hubbell/security/hubbell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hubbell-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hubbellincorporated
- group: company
  title: ''
  type: Website
  url: https://www.hubbell.com
- group: start
  title: ''
  type: CustomerPortal
  url: https://www.hubbellconnect.com
- group: design
  href: https://artifacts.apis.io/hubbell/rules/hubbell-rules.yml
  title: ''
  type: Rules
  url: rules/hubbell-rules.yml
created: '2026-03-24'
description: Hubbell is a global manufacturer of high-quality electrical and electronic products for non-residential and residential construction, industrial, and utility applications. The company has provided trusted infrastructure solutions since 1888 across power and utilities, lighting and controls, wiring and electrical, and datacom product categories serving commercial, data center, industrial, healthcare, telecom, and water and gas markets.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hubbell.png
layout: provider
modified: '2026-04-28'
name: Hubbell
nav: Providers
network: true
overview: 'Hubbell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Datacom, Electrical, Infrastructure, Lighting, and Power.


  The Hubbell catalog on APIs.io includes 1 Spectral governance ruleset.'
press:
- date: ''
  title: 'Hubbell: Embracing a New Era with an Evolved Mission ...'
  url: https://www.prnewswire.com/news-releases/hubbell-embracing-a-new-era-with-an-evolved-mission-and-brand-identity-302161360.html
- date: ''
  title: Aclara Partners with Utilidata to Bring Distributed AI to the Grid ...
  url: https://hubbell.gcs-web.com/news-releases/news-release-details/aclara-partners-utilidata-bring-distributed-ai-grid-edge
- date: ''
  title: Hubbell Incorporated 2024 Annual Report - Investor
  url: https://investor.hubbell.com/ar2024/
- date: ''
  title: Hubbell Incorporated
  url: https://cn.linkedin.com/company/hubbellincorporated?trk=ppro_cprof
- date: ''
  title: 'Artificial Intelligence Part 1: The Basics for Utilities'
  url: https://blog.hubbell.com/en/aclara/artificial-intelligence-part-1-the-basics-for-utilities
random_paper: 14
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: Hubbell API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: hubbell-rules
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.26
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hubbell/hubbell-2026-08-07T182014.png
security:
- kind: domain-security
  name: Hubbell Domain Security
  slug: hubbell-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hubbell
tags:
- Datacom
- Electrical
- Infrastructure
- Lighting
- Power
- Utilities
- Fortune 1000
website: https://www.hubbell.com
---
