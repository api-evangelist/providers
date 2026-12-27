---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.bbn.com'', ''status'': 302, ''note'': ''declared website redirects to https://www.rtx.com/what-we-do/bbn-technologies — a different registrable domain (bbn.com -> rtx.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: company
  title: ''
  type: Blog
  url: https://www.rtx.com/news
- group: company
  title: ''
  type: Website
  url: https://www.bbn.com
- group: auth
  href: https://artifacts.apis.io/bbn-technologies/security/bbn-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bbn-technologies-domain-security.yml
created: '2026-07-17'
description: BBN Technologies is a research and development organization founded in 1948 (originally Bolt Beranek and Newman) and now operating as RTX BBN Technologies, a division of RTX (Raytheon). BBN is historically notable for pioneering the ARPANET, early network email, and packet-switched networking, and today conducts advanced defense and intelligence R&D across AI/machine learning, command and control, cyber operations, signal processing and spectrum, networking, quantum and photonics, and voice and language technologies. BBN serves government and defense customers and does not publish a public developer portal, API, or SDK surface; this profile is maintained for network identity and discovery only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bbn-technologies.png
layout: provider
modified: '2026-10-06'
name: BBN Technologies
nav: Providers
network: true
overview: 'BBN Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defense, Research and Development, Aerospace, and Networking.


  BBN Technologies'' developer surface includes engineering blog and 2 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 13.3
      score: 3.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.75
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bbn-technologies/bbn-technologies-2026-07-25T202523.png
security:
- kind: domain-security
  name: BBN Technologies Domain Security
  slug: bbn-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bbn-technologies
tags:
- Company
- Defense
- Research and Development
- Aerospace
- Networking
- Artificial Intelligence
- Cybersecurity
- Government
website: https://www.bbn.com
---
