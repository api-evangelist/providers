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
  href: https://artifacts.apis.io/heptio/hosts/heptio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heptio-hosts.yml
- group: other
  title: VMware
  type: ParentCompany
  url: https://apis.io/providers/vmware/
- group: auth
  href: https://artifacts.apis.io/heptio/security/heptio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heptio-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/heptio
- group: company
  title: ''
  type: Website
  url: http://www.heptio.com
coverage:
  checked: '2026-11-25'
  detail: Heptio was acquired by VMware in 2018; www.heptio.com and heptio.com return no HTTP response and its open-source projects moved to github.com/vmware-tanzu, so no API surface remains.
  evidence:
  - status: 0
    url: https://www.heptio.com
  - status: 200
    url: https://github.com/heptio
  reason: defunct
  state: none
created: '2026-07-17'
description: Heptio was a Seattle-based cloud-native software company founded in 2016 by Craig McLuckie and Joe Beda, two of the original co-creators of Kubernetes, to help enterprises adopt and operate Kubernetes. It built a suite of widely used open-source Kubernetes tools including Ark (later renamed Velero) for backup and restore, Sonobuoy for conformance testing, Contour as an Envoy-based ingress controller, ksonnet, and Gimbal. Heptio was acquired by VMware in November 2018 and folded into the VMware Tanzu portfolio; the company brand was retired and most of its open-source projects were migrated from the github.com/heptio organization to github.com/vmware-tanzu. This profile is preserved as a historical/defunct-company record in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/heptio.png
layout: provider
modified: '2026-08-21'
name: Heptio
nav: Providers
network: true
overview: Heptio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Source, Kubernetes, Cloud-Native, and Containers.
random_paper: 9
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 10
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
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Heptio Domain Security
  slug: heptio-domain-security
  summary_line: DMARC
slug: heptio
tags:
- Company
- Open Source
- Kubernetes
- Cloud-Native
- Containers
- DevOps
- Infrastructure
- Defunct
- Acquired
website: http://www.heptio.com
---
