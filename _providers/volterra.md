---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.volterra.io/'', ''status'': 301, ''note'': ''declared website redirects to https://www.f5.com/products/distributed-cloud-services — a different registrable domain (volterra.io -> f5.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    cli: quarter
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/volterra/security/volterra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/volterra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.volterra.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/volterraedge
- group: build
  href: https://artifacts.apis.io/volterra/packages/volterra-packages.yml
  title: ''
  type: Packages
  url: packages/volterra-packages.yml
- group: build
  href: https://artifacts.apis.io/volterra/packages/volterra-packages.yml
  title: ''
  type: SDKs
  url: packages/volterra-packages.yml
- group: build
  href: https://artifacts.apis.io/volterra/cli/volterra-cli.yml
  title: ''
  type: CLI
  url: cli/volterra-cli.yml
- group: agent
  href: https://artifacts.apis.io/volterra/llms/volterra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/volterra-llms.txt
created: '2026-07-17'
description: Volterra was a Santa Clara-based distributed cloud company founded in 2017 by Ankur Singla, Harshad Nakil, and Ashish Ranjan, offering the VoltMesh (multi-cloud networking and security) and VoltStack (edge application deployment) SaaS platforms on a global application delivery network. Backed by roughly $50M from Khosla Ventures, Mayfield, M12, Samsung NEXT, and Itochu Technology Ventures, Volterra was acquired by F5 in January 2021 for approximately $500M and became the foundation of F5 Distributed Cloud Services. Its API surface (ves.io.schema, console.ves.volterra.io) is catalogued in the F5 Distributed Cloud Services profile, while the Volterra-branded Terraform provider and vesctl CLI remain published and maintained by F5.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/volterra.png
layout: provider
modified: '2026-07-21'
name: Volterra
nav: Providers
network: true
overview: 'Volterra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Edge Computing, Multi-Cloud, Distributed Cloud, and Networking.


  Volterra''s developer surface includes CLI and 6 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 9.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.65
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.7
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
screenshot: https://apis.io/screenshots/volterra/volterra-2026-09-02T170223.png
security:
- kind: domain-security
  name: Volterra Domain Security
  slug: volterra-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: volterra
tags:
- Company
- Edge Computing
- Multi-Cloud
- Distributed Cloud
- Networking
- Application Security
- Kubernetes
- Acquired
website: https://www.volterra.io/
---
