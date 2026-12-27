---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Kaniko is a command-line tool distributed as the container image gcr.io/kaniko-project/executor that builds container images from a Dockerfile. It supports multiple build context sources (GCS, S3, Azu
  name: Kaniko CLI
  slug: kaniko-cli
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/kaniko/plans/kaniko-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kaniko-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kaniko/rate-limits/kaniko-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kaniko-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kaniko/finops/kaniko-finops.yml
  title: ''
  type: FinOps
  url: finops/kaniko-finops.yml
- group: company
  title: ''
  type: Website
  url: https://github.com/GoogleContainerTools/kaniko
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/GoogleContainerTools/kaniko/blob/main/README.md
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/GoogleContainerTools/kaniko/blob/main/docs/tutorial.md
- group: other
  title: ''
  type: Development
  url: https://github.com/GoogleContainerTools/kaniko/blob/main/DEVELOPMENT.md
- group: other
  title: ''
  type: Contributing
  url: https://github.com/GoogleContainerTools/kaniko/blob/main/CONTRIBUTING.md
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/GoogleContainerTools/kaniko/releases
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleContainerTools
created: '2026-03-26'
description: Kaniko is an open-source tool from Google that builds container images from a Dockerfile inside a container or Kubernetes cluster without requiring a Docker daemon. It executes each command within a Dockerfile in userspace, enabling secure container builds in environments where running a Docker daemon is impractical or insecure. The project was archived on June 3, 2025, and is now read-only.
finops:
- has_sources: false
  method: generated
  name: Kaniko Finops
  primary_unit: request
  service_category: API
  slug: kaniko-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kaniko.png
layout: provider
modified: '2026-04-28'
name: Kaniko
nav: Providers
network: true
overview: 'Kaniko is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Archived, Build Tools, CLI, Container Images, and Containers.


  Kaniko''s developer surface includes documentation, getting-started guide, release notes, and 7 more developer resources.'
plans:
- name: Kaniko Plans Pricing
  plan_count: 3
  slug: kaniko-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Kaniko Rate Limits
  slug: kaniko-rate-limits
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 15.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.03
  coverage:
    artifact_dirs: 6
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 26.2
  previous_composite: 13.0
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
screenshot: https://apis.io/screenshots/kaniko/kaniko-2026-06-20T183915.png
slug: kaniko
tags:
- Archived
- Build Tools
- CLI
- Container Images
- Containers
- Daemonless
- Google
- Kubernetes
- Open Source
---
