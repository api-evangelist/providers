---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: other
  href: https://artifacts.apis.io/octarine/hosts/octarine-hosts.yml
  title: ''
  type: Hosts
  url: hosts/octarine-hosts.yml
- group: build
  href: https://artifacts.apis.io/octarine/integrations/octarine-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/octarine-integration-edges.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/octarinesec
- group: other
  title: VMware
  type: ParentCompany
  url: https://apis.io/providers/vmware/
- group: company
  title: ''
  type: Website
  url: http://www.octarinesec.com
coverage:
  checked: '2026-11-25'
  detail: Octarine was acquired by VMware in 2020 and its own domain octarinesec.com no longer resolves (no DNS answer, no HTTP status on www or apex), so there is no first-party API surface left to probe.
  evidence:
  - status: 0
    url: http://www.octarinesec.com
  - status: 0
    url: https://octarinesec.com
  reason: defunct
  state: none
created: '2026-07-17'
description: Octarine was a cloud-native application security startup that built a security platform for Kubernetes and service-mesh environments, providing runtime visibility, policy enforcement, and threat detection for containerized workloads and microservices. Backed by Accel and Samsung NEXT, Octarine was acquired by VMware in May 2020 and its technology was folded into VMware Carbon Black Cloud and the Tanzu portfolio to deliver Kubernetes and container security. As an independent company Octarine no longer operates a public developer or API surface; its former domain octarinesec.com no longer resolves. This profile is retained in the API Evangelist network as a portfolio-company / acquisition record rather than an active API provider.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/octarine.png
layout: provider
modified: '2026-08-21'
name: Octarine
nav: Providers
network: true
overview: Octarine is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Kubernetes, Cloud-Native, and Container Security.
random_paper: 13
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.18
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: octarine
tags:
- Company
- Security
- Kubernetes
- Cloud-Native
- Container Security
- DevSecOps
- Service Mesh
- Acquired
website: http://www.octarinesec.com
---
