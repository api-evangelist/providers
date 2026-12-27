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
    cli: quarter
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 20
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.werf.io/feed
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/werf/werf/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/werf/werf/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/werf/werf/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/werf/werf/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/werf/werf/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/werf/security/werf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/werf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://werf.io/
- group: docs
  title: ''
  type: Documentation
  url: https://werf.io/docs/v2/
- group: start
  title: ''
  type: GettingStarted
  url: https://werf.io/getting_started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/werf
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/werf/werf
- group: build
  title: Werf CLI
  type: CLI
  url: https://github.com/werf/werf
- group: build
  title: Nelm (Helm 4 Alternative)
  type: GitHubRepository
  url: https://github.com/werf/nelm
- group: build
  title: Kubedog Kubernetes Watch Library
  type: GitHubRepository
  url: https://github.com/werf/kubedog
- group: build
  title: TRDL Secure Software Delivery
  type: GitHubRepository
  url: https://github.com/werf/trdl
- group: build
  title: GitHub Actions Integration
  type: GitHubRepository
  url: https://github.com/werf/actions
- group: build
  title: Nelm Chart TypeScript SDK
  type: GitHubRepository
  url: https://github.com/werf/nelm-chart-ts-sdk
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/werf/werf/releases
- group: operate
  title: ''
  type: Support
  url: https://github.com/werf/werf/discussions
- group: commercial
  href: https://artifacts.apis.io/werf/terms/werf-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/werf-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/werf/data-license/werf-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/werf-data-license.yml
created: '2025'
description: Werf is an open-source CNCF sandbox project providing a complete GitOps-based CI/CD solution for Kubernetes. It implements the full application delivery lifecycle — building images, managing dependencies, deploying Helm charts, and cleaning up container registries — using Git as the single source of truth (Giterminism). Werf integrates natively with all major CI systems, Buildah, Helm, and Kubernetes.
features:
- description: Uses Git as the single source of truth, ensuring all CI/CD configurations are reproducible and auditable from version control.
  name: Giterminism
- description: Rebuilds only modified components and reuses existing container registry layers, dramatically reducing build times.
  name: Incremental Builds
- description: Manages Helm chart deployments to Kubernetes with built-in rollback, planning, and drift detection (werf converge, werf plan, werf rollback).
  name: Kubernetes Deployment
- description: Automatically cleans up stale images from container registries using Git history-aware policies (werf cleanup, werf purge).
  name: Container Registry Cleanup
- description: Full Helm chart management including rendering, linting, bundling, and deploying with werf helm command suite.
  name: Helm Integration
- description: Native integration with GitHub Actions, GitLab CI, CircleCI, Jenkins, and other CI systems via werf ci-env.
  name: Multi-CI Support
- description: TRDL component provides TUF-based secure software update distribution with GPG signature verification.
  name: Secure Software Delivery
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/werf.png
integrations:
- description: Native GitHub Actions for incorporating werf into GitHub-hosted CI/CD pipelines.
  name: GitHub Actions
- description: First-class support for GitLab CI/CD environment variables and pipeline integration.
  name: GitLab CI
- description: Deep integration with Helm package manager for Kubernetes, extending it with werf-specific deployment guarantees.
  name: Helm
- description: Uses Buildah for rootless, daemonless OCI image builds without requiring Docker.
  name: Buildah
- description: Direct integration with Kubernetes API for deploying, monitoring, and managing application resources.
  name: Kubernetes
- description: Compatible with all OCI-compliant container registries including Docker Hub, GHCR, GitLab Registry, and cloud registries.
  name: OCI Registries
- description: CNCF Sandbox project integrating with the broader cloud-native ecosystem including Flux CD and other CNCF tools.
  name: CNCF Ecosystem
layout: provider
modified: '2026-10-06'
name: Werf
nav: Providers
network: true
overview: 'Werf is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include CI/CD, Deployment, DevOps, GitOps, and Kubernetes.


  Werf''s developer surface includes documentation, getting-started guide, CLI, changelog, support, and 17 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    - against: base
      contribution: 8.32
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 16.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 48.2
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 100.0
  previous_composite: 23.7
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/werf/werf-2026-06-20T201353.png
security:
- kind: domain-security
  name: Werf Domain Security
  slug: werf-domain-security
  summary_line: TLSv1.3
slug: werf
tags:
- CI/CD
- Deployment
- DevOps
- GitOps
- Kubernetes
- CNCF
- Helm
- Containers
- Open Source
use_cases:
- description: Build, test, and deploy containerized applications to Kubernetes clusters using GitOps principles.
  name: Kubernetes Application Delivery
- description: Manage CI/CD pipelines for monorepo projects with independent image tagging and selective component redeployment.
  name: Monorepo CI/CD
- description: Package, bundle, and deploy Helm charts with integrated dependency management and Kubernetes compatibility checks.
  name: Helm Chart Management
- description: Automate container image lifecycle from build to cleanup using content-based tagging and Git-aware retention policies.
  name: Container Registry Management
- description: Distribute software updates securely using TUF framework with TRDL, ensuring integrity and authenticity of delivered artifacts.
  name: Secure Software Distribution
website: https://werf.io/
---
