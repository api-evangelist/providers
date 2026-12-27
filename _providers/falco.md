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
    agent_skills: verified
    agentic_access: derived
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
    openapi_examples: verified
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
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Falco Agentic Access
  operation_count: 4
  slug: falco-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- description: The Falco Plugin API provides a C ABI interface for developing plugins that extend Falco with new event sources and field extractors. Plugins are shared libraries that implement the plugin API and can
  name: Falco Plugin API
  slug: falco-plugin-api
- description: The Falco gRPC API provided a streaming interface for consuming Falco alert outputs and querying version information from a running Falco instance. The embedded gRPC server and gRPC Output have been d
  name: Falco gRPC API
  slug: falco-grpc-api
- baseURL: http://localhost:8765
  baseurl_source: spec
  description: Health check endpoints
  name: Falco Health API
  slug: falco-health-api
- baseURL: http://localhost:8765
  baseurl_source: spec
  description: Rules management endpoints
  name: Falco Rules API
  slug: falco-rules-api
- baseURL: http://localhost:8765
  baseurl_source: spec
  description: Version information
  name: Falco Version API
  slug: falco-version-api
artifact_total: 18
collections:
- collection_type: open
  name: Falco HTTP Health API
  slug: open-falco-health-api
- collection_type: open
  name: Falco HTTP Health Rules API
  slug: open-falco-rules-api
- collection_type: open
  name: Falco HTTP Health Version API
  slug: open-falco-version-api
- collection_type: open
  name: Falco HTTP API
  slug: open-falco
common:
- group: commercial
  href: https://artifacts.apis.io/falco/plans/falco-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/falco-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/falco/rate-limits/falco-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/falco-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/falco/finops/falco-finops.yml
  title: ''
  type: FinOps
  url: finops/falco-finops.yml
- group: other
  href: https://artifacts.apis.io/falco/capabilities/falco-capability-edges.yml
  title: Falco Business Capability Map
  type: CapabilityMap
  url: capabilities/falco-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/falcosecurity/plugin-sdk-go/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/falcosecurity/plugin-sdk-go/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/falcosecurity/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/falcosecurity/.github/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/falcosecurity/plugin-sdk-go/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/falco/agentic-access/falco-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/falco-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/falco/security/falco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/falco-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/falco-security-oss
- group: company
  title: ''
  type: Website
  url: https://falco.org
- group: docs
  title: ''
  type: Documentation
  url: https://falco.org/docs/
- group: company
  title: ''
  type: Blog
  url: https://falco.org/blog/
- group: operate
  title: ''
  type: Community
  url: https://falco.org/community/
- group: start
  title: ''
  type: GettingStarted
  url: https://falco.org/docs/getting-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://falco.org/docs/reference/changelog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/falcosecurity
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/falcosecurity/falco
- group: design
  href: https://artifacts.apis.io/falco/json-ld/falco-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/falco-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/falco/terms/falco-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/falco-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/falco/deprecation/falco-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/falco-deprecation-policy.yml
- group: commercial
  href: https://artifacts.apis.io/falco/data-license/falco-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/falco-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/falcosecurity/prempti
created: '2025-01-01'
description: Falco is a cloud-native runtime security tool that detects unexpected application behavior and alerts on threats at runtime using eBPF. It is a CNCF graduated project that continuously monitors Linux kernel syscalls and compares them against configurable security rules to detect intrusions, privilege escalation, and other suspicious behaviors.
finops:
- has_sources: false
  method: generated
  name: Falco Finops
  primary_unit: request
  service_category: API
  slug: falco-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/falco.png
json_schemas:
- name: Falco Alert Output
  property_count: 9
  slug: falco-alert-output
- name: Falco Rules File
  property_count: 0
  slug: falco-rules
jsonld:
- class_count: 5
  name: Falco Context
  property_count: 28
  slug: falco-context
layout: provider
modified: '2026-05-19'
name: Falco
nav: Providers
network: true
overview: 'Falco publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Health API, Rules API, Version API, and 2 more. Tagged areas include Cloud-Native, eBPF, Runtime Security, Security, and Threat Detection.


  The Falco catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Falco''s developer surface includes documentation, engineering blog, getting-started guide, changelog, and 21 more developer resources.'
plans:
- name: Falco Plans Pricing
  plan_count: 3
  slug: falco-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Falco Rate Limits
  slug: falco-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Falco — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: falco-jsonschema-spectral-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: base
      contribution: 2.75
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.15
  coverage:
    artifact_dirs: 20
    catalog_earned: 61.3
    catalog_earned_first_party: 0.0
    catalog_gap: 53.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 59.5
    developer_ergonomics: 41.2
    discoverability: 57.1
    operational_transparency: 38.1
  open_source:
    applies: true
    score: 65.0
  previous_composite: 38.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/falco/falco-2026-06-20T181029.png
security:
- kind: domain-security
  name: Falco Domain Security
  slug: falco-domain-security
  summary_line: TLSv1.3 · HSTS
slug: falco
tags:
- Cloud-Native
- eBPF
- Runtime Security
- Security
- Threat Detection
website: https://falco.org
---
