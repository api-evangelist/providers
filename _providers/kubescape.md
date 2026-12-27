---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 26.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 2
  name: Kubescape Agentic Access
  operation_count: 23
  slug: kubescape-agentic-access
  summary_line: 23 operations · 8 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: The open-source Kubescape Operator's in-cluster components (storage, kubevuln, gateway, operator, node-agent) each expose an OpenAPI/Swagger-documented HTTP API reachable inside the cluster at /openap
  name: Kubescape In-Cluster Component API (Open Source)
  slug: kubescape-in-cluster-component-api
- baseURL: https://api.armosec.io/api/v1
  baseurl_source: declared
  description: Agent access keys and exception policies.
  name: Kubescape Access Keys API
  slug: kubescape-access-keys-api
- baseURL: https://api.armosec.io/api/v1
  baseurl_source: declared
  description: Generated NetworkPolicies and seccomp profiles.
  name: Kubescape Network Policies API
  slug: kubescape-network-policies-api
- baseURL: https://api.armosec.io/api/v1
  baseurl_source: declared
  description: Framework, control, and resource posture results.
  name: Kubescape Posture & Compliance API
  slug: kubescape-posture-compliance-api
- baseURL: https://api.armosec.io/api/v1
  baseurl_source: declared
  description: Registry scans and Git repository posture.
  name: Kubescape Registry & Repository API
  slug: kubescape-registry-repository-api
- baseURL: https://api.armosec.io/api/v1
  baseurl_source: declared
  description: Runtime incidents, attack chains, and security risks.
  name: Kubescape Runtime Security API
  slug: kubescape-runtime-security-api
- baseURL: https://api.armosec.io/api/v1
  baseurl_source: declared
  description: Image and workload vulnerability scanning and results.
  name: Kubescape Vulnerabilities API
  slug: kubescape-vulnerabilities-api
artifact_total: 21
collections:
- collection_type: open
  name: ARMO Platform Customer API (Kubescape) Access Keys API
  slug: open-kubescape-access-keys-api
- collection_type: open
  name: ARMO Platform Customer API (Kubescape) Access Keys Network Policies API
  slug: open-kubescape-network-policies-api
- collection_type: open
  name: ARMO Platform Customer API (Kubescape) Access Keys Posture & Compliance API
  slug: open-kubescape-posture-compliance-api
- collection_type: open
  name: ARMO Platform Customer API (Kubescape) Access Keys Registry & Repository API
  slug: open-kubescape-registry-repository-api
- collection_type: open
  name: ARMO Platform Customer API (Kubescape) Access Keys Runtime Security API
  slug: open-kubescape-runtime-security-api
- collection_type: open
  name: ARMO Platform Customer API (Kubescape) Access Keys Vulnerabilities API
  slug: open-kubescape-vulnerabilities-api
- collection_type: open
  name: ARMO Platform Customer API (Kubescape)
  slug: open-kubescape
common:
- group: other
  href: https://artifacts.apis.io/kubescape/capabilities/kubescape-capability-edges.yml
  title: Kubescape Business Capability Map
  type: CapabilityMap
  url: capabilities/kubescape-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kubescape/agentic-access/kubescape-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kubescape-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kubescape/security/kubescape-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kubescape-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kubescape/authentication/kubescape-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kubescape-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kubescape
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/armosec
- group: company
  title: ''
  type: Website
  url: https://kubescape.io
- group: docs
  title: ''
  type: Documentation
  url: https://kubescape.io/docs/
- group: commercial
  href: https://artifacts.apis.io/kubescape/plans/kubescape-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kubescape-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kubescape/rate-limits/kubescape-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kubescape-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kubescape/finops/kubescape-finops.yml
  title: ''
  type: FinOps
  url: finops/kubescape-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://kubescape.io/blog/
created: '2026-07-11'
description: Kubescape is an open-source (Apache 2.0) Kubernetes security platform and CNCF incubating project, originally contributed by ARMO. It provides risk analysis, security and compliance posture scanning, misconfiguration detection, image and runtime vulnerability scanning, and eBPF-based runtime threat detection across the IDE, CI/CD pipelines, and live clusters. The core Kubescape is a CLI and an in-cluster Operator whose components expose OpenAPI/Swagger-documented HTTP APIs in-cluster (there is no single hosted public REST endpoint for the open-source tool). ARMO Platform is the commercial multi-cluster, multi-cloud SaaS built on Kubescape and exposes a documented hosted Customer API (base https://api.armosec.io) for posture, compliance, vulnerabilities, runtime incidents, attack paths, network policies, and registry/repository scanning, authenticated with an X-API-KEY access key.
finops:
- has_sources: true
  method: generated
  name: Kubescape Finops
  primary_unit: ''
  service_category: Security and Compliance
  slug: kubescape-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kubescape.png
layout: provider
modified: '2026-07-11'
name: Kubescape
nav: Providers
network: true
overview: 'Kubescape publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Access Keys API, Network Policies API, Posture & Compliance API, and 4 more. Tagged areas include Kubernetes Security, Cloud Native Security, Container Security, DevSecOps, and Kubernetes.


  The Kubescape catalog on APIs.io includes 1 Spectral governance ruleset.


  Kubescape''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Kubescape Plans Pricing
  plan_count: 4
  slug: kubescape-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 4
  name: Kubescape Rate Limits
  slug: kubescape-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Kubescape API Rules
  rule_count: 60
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 2
  slug: kubescape-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.43
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.8
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kubescape/kubescape-2026-07-25T224314.png
security:
- kind: authentication
  name: Kubescape Authentication
  slug: kubescape-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Kubescape Domain Security
  slug: kubescape-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kubescape
tags:
- Kubernetes Security
- Cloud Native Security
- Container Security
- DevSecOps
- Kubernetes
- Vulnerability Scanning
- Compliance
- Runtime Security
- CNCF
- Open Source
website: https://kubescape.io
---
