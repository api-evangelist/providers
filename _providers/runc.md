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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: runc is a CLI tool for spawning and running containers on Linux according to the OCI (Open Container Initiative) specification. It is the reference implementation of the OCI runtime specification, pro
  name: Runc
  slug: runc
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/runc/plans/runc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/runc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/runc/rate-limits/runc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/runc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/runc/finops/runc-finops.yml
  title: ''
  type: FinOps
  url: finops/runc-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/opencontainers/runc/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/opencontainers/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/opencontainers/runc/blob/main/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/runc/security/runc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opencontainers.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opencontainers
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/opencontainers/runc
- group: company
  title: ''
  type: Blog
  url: https://opencontainers.org/posts/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/opencontainers/runc/blob/main/README.md
- group: docs
  title: ''
  type: Specification
  url: https://github.com/opencontainers/runtime-spec
- group: auth
  title: ''
  type: Security
  url: https://github.com/opencontainers/runc/blob/main/SECURITY.md
- group: commercial
  href: https://artifacts.apis.io/runc/terms/runc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/runc-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/runc/data-license/runc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/runc-data-license.yml
created: '2026-03-26'
description: runc is a CLI tool for spawning and running containers on Linux according to the OCI (Open Container Initiative) specification. It is the reference implementation of the OCI runtime specification and is used as the default low-level container runtime by Docker, containerd, Podman, and other container platforms. runc manages container lifecycle operations including creating, starting, pausing, resuming, killing, and deleting containers. It implements the OCI Runtime Specification and exposes a command-line interface that higher-level runtimes use to manage individual container instances. runc also supports checkpoint/restore via CRIU, rootless containers (no root privileges needed via user namespaces), cgroup v2, seccomp syscall filtering, AppArmor, SELinux, and Intel Memory Protection Extensions. The current stable release line is 1.3.x (runc 1.5.0 expected late April 2026).
examples:
- key_count: 7
  name: Runc Container Config Example
  slug: runc-container-config-example
finops:
- has_sources: false
  method: generated
  name: Runc Finops
  primary_unit: request
  service_category: API
  slug: runc-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/runc.png
json_schemas:
- name: OCI Runtime Container Configuration
  property_count: 8
  slug: runc-container-config
json_structures:
- name: Runc Container Config Structure
  property_count: 0
  slug: runc-container-config-structure
jsonld:
- class_count: 43
  name: Runc Context
  property_count: 5
  slug: runc-context
layout: provider
modified: '2026-05-02'
name: Runc
nav: Providers
network: true
overview: 'Runc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Container Runtime, Containers, Linux, OCI, and Open Source.


  The Runc catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Runc''s developer surface includes engineering blog, documentation, and 14 more developer resources.'
plans:
- name: Runc Plans Pricing
  plan_count: 3
  slug: runc-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Runc Rate Limits
  slug: runc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Runc — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: runc-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: base
      contribution: 7.24
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 27.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.31
  coverage:
    artifact_dirs: 16
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 23.5
    contract_quality: 29.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 34.3
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/runc/runc-2026-06-20T193250.png
security:
- kind: domain-security
  name: Runc Domain Security
  slug: runc-domain-security
  summary_line: TLSv1.3 · HSTS
slug: runc
tags:
- Container Runtime
- Containers
- Linux
- OCI
- Open Source
- CNCF
- Open Container Initiative
- Cloud-Native
website: https://opencontainers.org/
---
