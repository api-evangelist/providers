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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 23.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Cilium Agentic Access
  operation_count: 41
  slug: cilium-agentic-access
  summary_line: 41 operations · 15 acting
api_count: 1
apis:
- description: The Hubble API is a gRPC-based observability API built on top of Cilium and eBPF that provides deep visibility into network flows, DNS queries, HTTP requests, and service communication within Kubernet
  name: Hubble API
  slug: hubble-api
- description: The Tetragon gRPC API provides access to eBPF-based security observability and runtime enforcement capabilities. It enables querying of kernel-level events including process execution, file access, an
  name: Tetragon API
  slug: tetragon-api
- description: 'The Hubble Relay API is a gRPC service that aggregates and relays network flow data from multiple Hubble agents running across Kubernetes cluster nodes. It provides a single cluster-wide endpoint for '
  name: Hubble Relay API
  slug: hubble-relay-api
- baseURL: https://localhost/v1
  baseurl_source: declared
  description: BGP control plane peers, routes, and route policies
  name: Cilium BGP API
  slug: cilium-bgp-api
- baseURL: https://localhost/v1
  baseurl_source: declared
  description: Cilium daemon configuration, health, and cluster management
  name: Cilium Daemon API
  slug: cilium-daemon-api
- baseURL: https://localhost/v1
  baseurl_source: declared
  description: Endpoint lifecycle management, configuration, and status
  name: Cilium Endpoint API
  slug: cilium-endpoint-api
- baseURL: https://localhost/v1
  baseurl_source: declared
  description: IP address management and allocation
  name: Cilium IPAM API
  slug: cilium-ipam-api
- baseURL: https://localhost/v1
  baseurl_source: declared
  description: The Lrp API from Cilium — 1 operation(s) for lrp.
  name: Cilium Lrp API
  slug: cilium-lrp-api
- baseURL: https://localhost/v1
  baseurl_source: declared
  description: Network policy, security identities, and FQDN/DNS policy
  name: Cilium Policy API
  slug: cilium-policy-api
- baseURL: https://localhost/v1
  baseurl_source: declared
  description: XDP prefilter CIDR management
  name: Cilium Prefilter API
  slug: cilium-prefilter-api
- baseURL: https://localhost/v1
  baseurl_source: declared
  description: The Service API from Cilium — 2 operation(s) for service.
  name: Cilium Service API
  slug: cilium-service-api
artifact_total: 30
asyncapis:
- description: The Hubble event streaming API provides real-time observability into network flows, DNS queries, HTTP requests, and service-to-service communication within Kubernetes clusters. Hubble exposes gRPC-bas
  name: Cilium Hubble Events
  slug: cilium-hubble-asyncapi
collections:
- collection_type: open
  name: Cilium API
  slug: open-cilium-api
- collection_type: open
  name: Cilium BGP API
  slug: open-cilium-bgp-api
- collection_type: open
  name: Cilium BGP Daemon API
  slug: open-cilium-daemon-api
- collection_type: open
  name: Cilium BGP Endpoint API
  slug: open-cilium-endpoint-api
- collection_type: open
  name: Cilium BGP IPAM API
  slug: open-cilium-ipam-api
- collection_type: open
  name: Cilium BGP Lrp API
  slug: open-cilium-lrp-api
- collection_type: open
  name: Cilium BGP Policy API
  slug: open-cilium-policy-api
- collection_type: open
  name: Cilium BGP Prefilter API
  slug: open-cilium-prefilter-api
- collection_type: open
  name: Cilium BGP Service API
  slug: open-cilium-service-api
common:
- group: commercial
  href: https://artifacts.apis.io/cilium/plans/cilium-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cilium-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cilium/rate-limits/cilium-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cilium-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cilium/finops/cilium-finops.yml
  title: ''
  type: FinOps
  url: finops/cilium-finops.yml
- group: other
  href: https://artifacts.apis.io/cilium/capabilities/cilium-capability-edges.yml
  title: Cilium Business Capability Map
  type: CapabilityMap
  url: capabilities/cilium-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/cilium/cilium/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/cilium/cilium/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/cilium/cilium/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/cilium/cilium/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/cilium/cilium/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/cilium/agentic-access/cilium-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cilium-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cilium/security/cilium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cilium-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cilium
- group: company
  title: ''
  type: Website
  url: https://cilium.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cilium.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cilium.io/en/stable/gettingstarted/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cilium
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/cilium/cilium
- group: company
  title: ''
  type: Blog
  url: https://cilium.io/blog/
- group: operate
  title: ''
  type: Community
  url: https://cilium.io/get-involved/
- group: operate
  title: ''
  type: Support
  url: https://cilium.io/get-help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cilium.io/privacy/
- group: operate
  title: ''
  type: Slack
  url: https://slack.cilium.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/cilium/cilium/releases
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@CiliumProject
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cilium.io/terms/
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/cilium
- group: design
  href: https://artifacts.apis.io/cilium/json-ld/cilium-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/cilium-context.jsonld
- group: docs
  href: https://artifacts.apis.io/cilium/json-schema/cilium-endpoint-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cilium-endpoint-schema.json
- group: docs
  href: https://artifacts.apis.io/cilium/asyncapi/cilium-hubble-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/cilium-hubble-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/cilium/openapi/_original/cilium-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/cilium-api-openapi.yml
- group: design
  href: https://artifacts.apis.io/cilium/spectral/cilium-spectral.yml
  title: ''
  type: Spectral
  url: spectral/cilium-spectral.yml
- group: commercial
  href: https://artifacts.apis.io/cilium/terms/cilium-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cilium-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/cilium/data-license/cilium-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cilium-data-license.yml
created: '2026-03-16'
description: Cilium is an open source, cloud native solution for providing, securing, and observing network connectivity between workloads, fueled by the revolutionary kernel technology eBPF. Cilium provides network security, load balancing, and observability for Kubernetes clusters.
finops:
- has_sources: true
  method: generated
  name: Cilium Finops
  primary_unit: ''
  service_category: Cloud Native Networking & Security
  slug: cilium-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cilium.png
json_schemas:
- name: Cilium Endpoint
  property_count: 3
  slug: cilium-endpoint
jsonld:
- class_count: 0
  name: Cilium Context
  property_count: 11
  slug: cilium-context
layout: provider
modified: '2026-05-19'
name: Cilium
nav: Providers
network: true
overview: 'Cilium publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Hubble API, BGP API, Daemon API, and 8 more. Tagged areas include Cloud-Native, eBPF, Kubernetes, Networking, and Security.


  The Cilium catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Cilium''s developer surface includes documentation, getting-started guide, engineering blog, support, changelog, YouTube channel, Stack Overflow tag, and 26 more developer resources.'
plans:
- name: Cilium Plans Pricing
  plan_count: 2
  slug: cilium-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 3
  name: Cilium Rate Limits
  slug: cilium-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Cilium — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 6
  slug: cilium-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Cilium — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: cilium-jsonschema-spectral-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: base
      contribution: 6.41
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 35.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.32
  coverage:
    artifact_dirs: 24
    catalog_earned: 49.5
    catalog_earned_first_party: 0.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 56.2
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 44.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/cilium/cilium-2026-06-20T174342.png
security:
- kind: domain-security
  name: Cilium Domain Security
  slug: cilium-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cilium
tags:
- Cloud-Native
- eBPF
- Kubernetes
- Networking
- Security
website: https://cilium.io/
---
