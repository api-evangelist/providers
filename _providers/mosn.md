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
    operation_distinctiveness: distinct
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
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: MOSN is a cloud-native network proxy that supports multiple protocols (HTTP/1.1, HTTP/2, gRPC), dynamic routing, load balancing, observability via Prometheus metrics, TLS, and WASM-based custom extens
  name: MOSN
  slug: mosn
- description: MOSN API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: MOSN API
  slug: mosn-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/mosn/rules/mosn-rules.yml
  title: ''
  type: Spectral
  url: rules/mosn-rules.yml
- group: design
  href: https://artifacts.apis.io/mosn/vocabulary/mosn-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mosn-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mosn/conformance/mosn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mosn-conformance.yml
- group: other
  href: https://artifacts.apis.io/mosn/hosts/mosn-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mosn-hosts.yml
- group: build
  href: https://artifacts.apis.io/mosn/integrations/mosn-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mosn-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mosn/vendors/mosn-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mosn-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cch123
- group: start
  title: ''
  type: GettingStarted
  url: https://mosn.io/docs/quick-start/istio
- group: commercial
  href: https://artifacts.apis.io/mosn/plans/mosn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mosn-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mosn/rate-limits/mosn-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mosn-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mosn/finops/mosn-finops.yml
  title: ''
  type: FinOps
  url: finops/mosn-finops.yml
- group: company
  title: ''
  type: Website
  url: https://mosn.io
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/mosn/mosn/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/mosn/mosn/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/mosn/mosn/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/mosn/mosn/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/mosn/security/mosn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mosn-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://mosn.io/index.xml
- group: commercial
  href: https://artifacts.apis.io/mosn/terms/mosn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mosn-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/mosn/data-license/mosn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mosn-data-license.yml
coverage:
  checked: '2026-12-21'
  detail: Documentation is publicly available at https://mosn.io/docs/ but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract.
  evidence:
  - status: 200
    url: https://mosn.io/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-04-28'
description: MOSN (Modular Open Smart Network) is a cloud-native network proxy written in Go, open-sourced by Ant Group. It serves as a Service Mesh data plane and can function as L4/L7 load balancer, API gateway, and cloud-native ingress, with multi-protocol support including HTTP/1.1, HTTP/2, and gRPC.
finops:
- has_sources: false
  method: generated
  name: MOSN Finops
  primary_unit: request
  service_category: API
  slug: mosn-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mosn.png
layout: provider
modified: '2026-09-16'
name: MOSN
nav: Providers
network: true
overview: 'MOSN is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Service Mesh, Proxy, API Gateway, Cloud-Native, and Open Source.


  The MOSN catalog on APIs.io includes 1 Spectral governance ruleset.


  MOSN''s developer surface includes getting-started guide, engineering blog, and 18 more developer resources.'
plans:
- name: MOSN Plans Pricing
  plan_count: 3
  slug: mosn-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: MOSN Rate Limits
  slug: mosn-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: MOSN API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: mosn-rules
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: base
      contribution: 2.83
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 21.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.26
  coverage:
    artifact_dirs: 21
    catalog_earned: 43.8
    catalog_earned_first_party: 0.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.6
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 50.0
  previous_composite: 15.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mosn/mosn-2026-06-20T185820.png
security:
- kind: domain-security
  name: MOSN Domain Security
  slug: mosn-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: mosn
tags:
- Service Mesh
- Proxy
- API Gateway
- Cloud-Native
- Open Source
website: https://mosn.io
---
