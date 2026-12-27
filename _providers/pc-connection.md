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
- group: auth
  href: https://artifacts.apis.io/pc-connection/security/pc-connection-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pc-connection-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.connection.com
created: '2026-03-24'
description: PC Connection (now Connection) is a leading IT solutions provider to business, government, healthcare, and education markets, offering technology products and services. No public developer APIs are currently documented for this organization.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pc-connection.png
layout: provider
modified: '2026-04-28'
name: PC Connection
nav: Providers
network: true
overview: PC Connection is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include IT Solutions, Technology, Reseller, and Procurement.
press:
- date: ''
  title: Connection Launches Helix Center for Applied AI and ...
  url: https://www.businesswire.com/news/home/20231214409898/en/Connection-Launches-Helix-Center-for-Applied-AI-and-Robotics
- date: ''
  title: Artificial Intelligence
  url: https://www.connection.com/solutions-services/artificial-intelligence?srsltid=AfmBOor5eD_nU3YiYqFtZoo8Fq_fTvTT94mnMdGFuA2pVQ_pe2RIma0o
- date: ''
  title: CNXN Helix Wins U.S. Department of the Navy Prize ...
  url: https://ir.connection.com/news-releases/news-release-details/cnxn-helix-wins-us-department-navy-prize-challenge-gen-ai
- date: ''
  title: Connection Launches Helix Center for Applied AI and Robotics
  url: https://ir.connection.com/news-releases/news-release-details/connection-launches-helix-center-applied-ai-and-robotics
- date: ''
  title: Connection Wins Intel Partner of the Year Award for AI PC
  url: https://chimecentral.org/resource-press-release/connection-wins-intel-partner-year-award-ai-pc
random_paper: 8
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.16
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 2.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PC Connection Domain Security
  slug: pc-connection-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pc-connection
tags:
- IT Solutions
- Technology
- Reseller
- Procurement
website: https://www.connection.com
---
