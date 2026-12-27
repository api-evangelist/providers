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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.0
  scored_at: '2026-12-26'
api_count: 8
apis:
- description: RESTful API for managing cluster resources, service groups, and cluster configuration.
  name: Veritas Cluster Server REST API
  slug: veritas-cluster-server-rest-api
- description: Python SDK for programmatic cluster management and automation.
  name: Veritas Cluster Server Python API
  slug: veritas-cluster-server-python-api
- description: Java-based API for integrating VCS management into enterprise applications.
  name: Veritas Cluster Server Java API
  slug: veritas-cluster-server-java-api
- description: Command-line tools for cluster administration and monitoring.
  name: Veritas Cluster Server Command Line Interface
  slug: veritas-cluster-server-command-line-interface
- description: SNMP-based monitoring interface for cluster health and status.
  name: Veritas Cluster Server SNMP Agent
  slug: veritas-cluster-server-snmp-agent
- description: REST API for InfoScale storage and cluster configuration and management operations, supporting storage provisioning, disk group management, and volume operations. Available in InfoScale 8.0 and 9.0.
  name: Veritas InfoScale REST API
  slug: veritas-infoscale-rest-api
- description: Web services API for InfoScale Operations Manager (VIOM) providing meta, query, update, and operations APIs for managing InfoScale objects over HTTPS. Supports management of hosts, clusters, LDEVs, an
  name: Veritas InfoScale Operations Manager Web Services API
  slug: veritas-infoscale-operations-manager-web-services-api
- description: InfoScale container support for Kubernetes and OpenShift, providing CSI-compliant storage drivers for dynamic and static provisioning, volume snapshots, and Prometheus metrics integration for monitori
  name: Veritas InfoScale for Kubernetes Environments
  slug: veritas-infoscale-for-kubernetes-environments
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/veritas-cluster/plans/veritas-cluster-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/veritas-cluster-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/veritas-cluster/rate-limits/veritas-cluster-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/veritas-cluster-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/veritas-cluster/finops/veritas-cluster-finops.yml
  title: ''
  type: FinOps
  url: finops/veritas-cluster-finops.yml
- group: company
  title: ''
  type: Website
  url: https://veritas.com
- group: auth
  href: https://artifacts.apis.io/veritas-cluster/security/veritas-cluster-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/veritas-cluster-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/veritas-cluster/security/veritas-cluster-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veritas-cluster-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://www.veritas.com/support/en_US
- group: start
  title: ''
  type: Portal
  url: https://my.veritas.com/
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://www.veritas.com/support/en_US/article-search.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.veritas.com/about/legal/license-agreements
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.veritas.com/about/legal/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://sort.veritas.com/documents/doc_details/via/8.0/Linux/Documentation/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://www.veritas.com/availability/infoscale/whats-new
- group: company
  title: ''
  type: Blog
  url: https://vox.veritas.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/VeritasTechLLC
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VeritasOS
- group: other
  title: ''
  type: Features
  url: https://www.veritas.com/availability/infoscale
- group: other
  title: ''
  type: UseCases
  url: https://www.veritas.com/availability/infoscale/whats-new
- group: build
  title: ''
  type: Integrations
  url: https://www.veritas.com/availability/infoscale
created: '2024-01-15'
description: APIs for managing and monitoring Veritas Cluster Server (VCS) and InfoScale infrastructure, providing high availability, disaster recovery, and storage management capabilities across on-premises and containerized environments.
finops:
- has_sources: false
  method: generated
  name: Veritas Cluster Server Finops
  primary_unit: request
  service_category: API
  slug: veritas-cluster-finops
  template: true
image: /assets/icons/veritas-cluster.png
layout: provider
modified: '2026-09-16'
name: Veritas Cluster Server
nav: Providers
network: true
overview: 'Veritas Cluster Server is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 7 more. Tagged areas include Clustering, Containers, Disaster Recovery, Failover, and High Availability.


  Veritas Cluster Server''s developer surface includes support, developer portal, documentation, release notes, engineering blog, and 14 more developer resources.'
plans:
- name: Veritas Cluster Server Plans Pricing
  plan_count: 3
  slug: veritas-cluster-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Veritas Cluster Server Rate Limits
  slug: veritas-cluster-rate-limits
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 36.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.65
  coverage:
    artifact_dirs: 7
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 36.3
    developer_ergonomics: 61.6
    discoverability: 62.5
    operational_transparency: 35.7
  previous_composite: 38.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/veritas-cluster/veritas-cluster-2026-06-20T200934.png
security:
- kind: domain-security
  name: Veritas Cluster Server Domain Security
  slug: veritas-cluster-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Veritas Cluster Server Vulnerability Disclosure
  slug: veritas-cluster-vulnerability-disclosure
  summary_line: no policy recorded
slug: veritas-cluster
tags:
- Clustering
- Containers
- Disaster Recovery
- Failover
- High Availability
- Info Scale
- Infrastructure Management
- Kubernetes
- Storage Management
- Veritas
website: https://veritas.com
---
