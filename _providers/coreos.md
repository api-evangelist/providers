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
    agent_skills: partial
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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/coreos/security/coreos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coreos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://coreos.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coreos
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coreos/afterburn
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coreos/ai-helpers
created: '2026-07-17'
description: 'CoreOS was a San Francisco-based container infrastructure company founded in 2013 that built a lightweight, automatically-updating Linux distribution (Container Linux, originally CoreOS Linux) and a family of now-foundational cloud-native open source projects: etcd (the distributed key-value store at the heart of Kubernetes), the Quay container registry, the Tectonic enterprise Kubernetes platform, the rkt container engine, flannel networking, Clair image-vulnerability scanning, and Ignition provisioning. Red Hat acquired CoreOS in January 2018 for approximately $250 million. Its technologies were folded into Red Hat''s portfolio — Container Linux became Red Hat CoreOS and the community Fedora CoreOS, Tectonic merged into OpenShift, Quay continues as Red Hat Quay, and etcd and rkt were donated to the Cloud Native Computing Foundation. The company no longer operates independently; coreos.com redirects to Red Hat OpenShift. The github.com/coreos organization remains active as
  the upstream home for Fedora CoreOS components such as Ignition, Butane, and fleetlock.'
image: https://avatars.githubusercontent.com/u/3730757?v=4
layout: provider
modified: '2026-07-18'
name: CoreOS
nav: Providers
network: true
overview: CoreOS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Containers, Kubernetes, Cloud-Native, and Linux.
random_paper: 11
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.93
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
    developer_ergonomics: 6.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.9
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
screenshot: https://apis.io/screenshots/coreos/coreos-2026-07-25T210429.png
security:
- kind: domain-security
  name: CoreOS Domain Security
  slug: coreos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coreos
tags:
- Company
- Containers
- Kubernetes
- Cloud-Native
- Linux
- Container Registry
- Infrastructure
- Open Source
- DevOps
website: http://coreos.com
---
