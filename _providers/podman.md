---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 115
  human_in_the_loop: 8
  name: Podman Agentic Access
  operation_count: 193
  slug: podman-agentic-access
  summary_line: 193 operations · 115 acting · 8 human-in-the-loop
api_count: 1
apis:
- baseURL: http://d/v6.0.0/libpod
  baseurl_source: declared
  description: Actions related to artifacts
  name: Podman Artifacts API
  slug: podman-artifacts-api
- baseURL: http://d/v6.0.0/libpod
  baseurl_source: declared
  description: Actions related to containers
  name: Podman Containers API
  slug: podman-containers-api
- baseURL: http://d/v6.0.0/libpod
  baseurl_source: declared
  description: Actions related to containers for the compatibility endpoints
  name: Podman containers (compat) API
  slug: podman-containers-compat-api
- baseURL: http://d/v6.0.0/libpod
  baseurl_source: declared
  description: Actions related to exec
  name: Podman Exec API
  slug: podman-exec-api
- baseURL: http://d/v6.0.0/libpod
  baseurl_source: declared
  description: Actions related to exec for the compatibility endpoints
  name: Podman exec (compat) API
  slug: podman-exec-compat-api
- baseURL: http://d/v6.0.0/libpod
  baseurl_source: declared
  description: Actions related to images
  name: Podman Images API
  slug: podman-images-api
- baseURL: http://d/v6.0.0/libpod
  baseurl_source: declared
  description: Actions related to images for the compatibility endpoints
  name: Podman images (compat) API
  slug: podman-images-compat-api
- baseURL: http://d/v6.0.0/libpod
  baseurl_source: declared
  description: Actions related to manifests
  name: Podman Manifests API
  slug: podman-manifests-api
- baseURL: http://d/v6.0.0/libpod
  baseurl_source: declared
  description: Actions related to networks
  name: Podman Networks API
  slug: podman-networks-api
- baseURL: http://d/v6.0.0/libpod
  baseurl_source: declared
  description: Actions related to networks for the compatibility endpoints
  name: Podman networks (compat) API
  slug: podman-networks-compat-api
- baseURL: http://d/v6.0.0/libpod
  baseurl_source: declared
  description: Actions related to pods
  name: Podman Pods API
  slug: podman-pods-api
- baseURL: http://d/v6.0.0/libpod
  baseurl_source: declared
  description: The quadlets API from Podman — 5 operation(s) for quadlets.
  name: Podman Quadlets API
  slug: podman-quadlets-api
- baseURL: http://d/v6.0.0/libpod
  baseurl_source: declared
  description: Actions related to secrets
  name: Podman Secrets API
  slug: podman-secrets-api
- baseURL: http://d/v6.0.0/libpod
  baseurl_source: declared
  description: Actions related to secrets for the compatibility endpoints
  name: Podman secrets (compat) API
  slug: podman-secrets-compat-api
- baseURL: http://d/v6.0.0/libpod
  baseurl_source: declared
  description: Actions related to Podman engine
  name: Podman System API
  slug: podman-system-api
- baseURL: http://d/v6.0.0/libpod
  baseurl_source: declared
  description: Actions related to Podman and compatibility engines
  name: Podman system (compat) API
  slug: podman-system-compat-api
- baseURL: http://d/v6.0.0/libpod
  baseurl_source: declared
  description: Actions related to volumes
  name: Podman Volumes API
  slug: podman-volumes-api
- baseURL: http://d/v6.0.0/libpod
  baseurl_source: declared
  description: Actions related to volumes for the compatibility endpoints
  name: Podman volumes (compat) API
  slug: podman-volumes-compat-api
artifact_total: 43
collections:
- collection_type: open
  name: supports a RESTful API for the Libpod library artifacts API
  slug: open-podman-artifacts-api
- collection_type: open
  name: supports a RESTful API for the Libpod library artifacts containers API
  slug: open-podman-containers-api
- collection_type: open
  name: supports a RESTful API for the Libpod library artifacts containers (compat) API
  slug: open-podman-containers-compat-api
- collection_type: open
  name: supports a RESTful API for the Libpod library artifacts exec API
  slug: open-podman-exec-api
- collection_type: open
  name: supports a RESTful API for the Libpod library artifacts exec (compat) API
  slug: open-podman-exec-compat-api
- collection_type: open
  name: supports a RESTful API for the Libpod library artifacts images API
  slug: open-podman-images-api
- collection_type: open
  name: supports a RESTful API for the Libpod library artifacts images (compat) API
  slug: open-podman-images-compat-api
- collection_type: open
  name: supports a RESTful API for the Libpod library artifacts manifests API
  slug: open-podman-manifests-api
- collection_type: open
  name: supports a RESTful API for the Libpod library artifacts networks API
  slug: open-podman-networks-api
- collection_type: open
  name: supports a RESTful API for the Libpod library artifacts networks (compat) API
  slug: open-podman-networks-compat-api
- collection_type: open
  name: supports a RESTful API for the Libpod library artifacts pods API
  slug: open-podman-pods-api
- collection_type: open
  name: supports a RESTful API for the Libpod library artifacts quadlets API
  slug: open-podman-quadlets-api
- collection_type: open
  name: supports a RESTful API for the Libpod library artifacts secrets API
  slug: open-podman-secrets-api
- collection_type: open
  name: supports a RESTful API for the Libpod library artifacts secrets (compat) API
  slug: open-podman-secrets-compat-api
- collection_type: open
  name: supports a RESTful API for the Libpod library artifacts system API
  slug: open-podman-system-api
- collection_type: open
  name: supports a RESTful API for the Libpod library artifacts system (compat) API
  slug: open-podman-system-compat-api
- collection_type: open
  name: supports a RESTful API for the Libpod library artifacts volumes API
  slug: open-podman-volumes-api
- collection_type: open
  name: supports a RESTful API for the Libpod library artifacts volumes (compat) API
  slug: open-podman-volumes-compat-api
- collection_type: open
  name: supports a RESTful API for the Libpod library
  slug: open-podman
common:
- group: commercial
  href: https://artifacts.apis.io/podman/plans/podman-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/podman-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/podman/rate-limits/podman-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/podman-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/podman/finops/podman-finops.yml
  title: ''
  type: FinOps
  url: finops/podman-finops.yml
- group: other
  href: https://artifacts.apis.io/podman/capabilities/podman-capability-edges.yml
  title: Podman Business Capability Map
  type: CapabilityMap
  url: capabilities/podman-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/containers/podman/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/containers/podman/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/podman-container-tools/podman/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/podman-container-tools/podman/blob/main/CODE-OF-CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/podman-container-tools/podman/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/containers/podman/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/podman/agentic-access/podman-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/podman-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/podman/security/podman-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/podman-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://podman.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.podman.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/containers
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/containers/podman
- group: company
  title: ''
  type: Blog
  url: https://podman.io/blogs/
- group: operate
  title: ''
  type: Community
  url: https://podman.io/community/
- group: start
  title: ''
  type: GettingStarted
  url: https://podman.io/get-started
- group: commercial
  href: https://artifacts.apis.io/podman/terms/podman-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/podman-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/podman/data-license/podman-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/podman-data-license.yml
created: '2026-03-16'
description: Podman is a daemonless, open-source container engine for developing, managing, and running OCI containers on Linux, supporting both rootful and rootless operation as a drop-in replacement for Docker. The Podman REST API exposes a Docker-compatible surface alongside Libpod-specific endpoints for pods, volumes, networks, secrets, generators, and system management.
finops:
- has_sources: false
  method: generated
  name: Podman Finops
  primary_unit: request
  service_category: API
  slug: podman-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/podman.png
layout: provider
modified: '2026-05-19'
name: Podman
nav: Providers
network: true
overview: 'Podman publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Artifacts API, Containers API, containers (compat) API, and 15 more. Tagged areas include Cloud-Native, Containers, DevOps, OCI, and Open Source.


  The Podman catalog on APIs.io includes 1 Spectral governance ruleset.


  Podman''s developer surface includes documentation, engineering blog, getting-started guide, and 18 more developer resources.'
plans:
- name: Podman Plans Pricing
  plan_count: 3
  slug: podman-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: Podman Rate Limits
  slug: podman-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Podman API Rules
  rule_count: 56
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 12
  slug: podman-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: base
      contribution: 6.33
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.24
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 64.6
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 41.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/podman/podman-2026-06-20T191837.png
security:
- kind: domain-security
  name: Podman Domain Security
  slug: podman-domain-security
  summary_line: TLSv1.3 · DMARC
slug: podman
tags:
- Cloud-Native
- Containers
- DevOps
- OCI
- Open Source
website: https://podman.io/
---
