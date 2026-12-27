---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://augtera.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.nvidia.com/en-us/#referrer=augtera — a different registrable domain (augtera.com -> nvidia.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  title: Nvidia
  type: ParentCompany
  url: https://apis.io/providers/nvidia/
- group: auth
  href: https://artifacts.apis.io/augtera-networks/security/augtera-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/augtera-networks-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/augtera
- group: company
  title: ''
  type: Website
  url: https://augtera.com/
created: '2026-07-17'
description: Augtera Networks is an AI-native networking (Network AIOps) company founded in 2016 and based in Palo Alto, California. Its Network AI platform ingests telemetry from network devices, applies machine-learning anomaly detection (including gray failures), eliminates noise, performs incident root-cause identification, noiseless ticket creation, and auto-mitigation/remediation for data-center and enterprise networks. The platform exposed a Topology REST API for device discovery/lifecycle and DevOps/ITSM integration. Augtera was acquired by NVIDIA in December 2024 and folded into the NVIDIA Spectrum-X networking portfolio; its standalone augtera.com site now 301-redirects to nvidia.com, so no independent public developer/API surface remains. Added to the API Evangelist network as a bain-capital-ventures portfolio lead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/augtera-networks.png
layout: provider
modified: '2026-08-21'
name: Augtera Networks
nav: Providers
network: true
overview: Augtera Networks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Infrastructure, Networking, AIOps, and Network Monitoring.
random_paper: 3
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.49
  coverage:
    artifact_dirs: 4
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
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/augtera-networks/augtera-networks-2026-07-25T201724.png
security:
- kind: domain-security
  name: Augtera Networks Domain Security
  slug: augtera-networks-domain-security
  summary_line: TLSv1.2 · DMARC
slug: augtera-networks
tags:
- Company
- AI Infrastructure
- Networking
- AIOps
- Network Monitoring
- Machine Learning
- Data Center
- Acquired
website: https://augtera.com/
---
