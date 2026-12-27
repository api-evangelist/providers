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
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Helm Agentic Access
  operation_count: 10
  slug: helm-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 1
apis:
- description: JSON Schema defining the structure and validation rules for Chart.yaml, the metadata file required in every Helm chart. Describes chart name, version, dependencies, maintainers, and other metadata fie
  name: Helm Chart.yaml Schema
  slug: chart-yaml-schema
- description: JSON Schema describing common conventional patterns for values.yaml files in Helm charts. Values.yaml provides default configuration values including container image settings, service configuration, i
  name: Helm Values YAML Schema
  slug: values-yaml-schema
- description: JSON Schema for the index.yaml file served by Helm chart repositories. The index is the primary discovery mechanism listing all available charts and versions with download URLs and integrity digests.
  name: Helm Repository Index Schema
  slug: repository-index-schema
- description: JSON-LD context document mapping Helm concepts to linked data vocabularies including Schema.org, Dublin Core, SPDX, FOAF, and W3C PROV. Enables semantic interoperability of Helm chart metadata.
  name: Helm JSON-LD Context
  slug: json-ld-context
- description: The Helm Go SDK provides Go packages for programmatically performing Helm actions such as install, upgrade, list, and rollback without using the CLI. The SDK is published as helm.sh/helm/v3 and provid
  name: Helm Go SDK
  slug: go-sdk
- description: The Helm Plugins API defines the interface for extending the Helm CLI with additional subcommands. Plugins live in a single directory with a plugin.yaml descriptor and can be implemented as shell scri
  name: Helm Plugins
  slug: plugins
- description: The Helm Chart Template API defines the Go template language extensions, built-in objects, and Sprig function library available for authoring Helm chart templates. Templates render Kubernetes manifest
  name: Helm Chart Template API
  slug: chart-template-api
- baseURL_template: https://{repository-host}
  baseurl_source: spec_template
  description: Extended API endpoints provided by ChartMuseum and compatible chart repository servers for JSON-based chart management.
  name: Helm ChartMuseum API
  slug: helm-chartmuseum-api
- baseURL_template: https://{repository-host}
  baseurl_source: spec_template
  description: Chart package download endpoints for retrieving packaged chart archives and provenance files for signature verification.
  name: Helm Charts API
  slug: helm-charts-api
- baseURL_template: https://{repository-host}
  baseurl_source: spec_template
  description: Standard Helm chart repository endpoints for index and chart download. These endpoints are required for any Helm-compatible chart repository.
  name: Helm Repository API
  slug: helm-repository-api
artifact_total: 26
collections:
- collection_type: open
  name: Helm Chart Repository API
  slug: open-helm-chart-repository
- collection_type: open
  name: Helm Chart Repository ChartMuseum API
  slug: open-helm-chartmuseum-api
- collection_type: open
  name: Helm Chart Repository ChartMuseum Charts API
  slug: open-helm-charts-api
- collection_type: open
  name: Helm Chart ChartMuseum Repository API
  slug: open-helm-repository-api
common:
- group: other
  href: https://artifacts.apis.io/helm/capabilities/helm-capability-edges.yml
  title: Helm Business Capability Map
  type: CapabilityMap
  url: capabilities/helm-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/helm/plans/helm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/helm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/helm/rate-limits/helm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/helm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/helm/finops/helm-finops.yml
  title: ''
  type: FinOps
  url: finops/helm-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/helm/helm/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/helm/helm/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/helm/helm/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/helm/helm/blob/main/code-of-conduct.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/helm/helm/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/helm/helm/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/helm/agentic-access/helm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/helm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/helm/security/helm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helm-domain-security.yml
- group: design
  href: https://artifacts.apis.io/helm/json-ld/helm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/helm-context.jsonld
- group: docs
  href: https://artifacts.apis.io/helm/json-schema/helm-plugin-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/helm-plugin-schema.json
- group: company
  title: Helm Website
  type: Website
  url: https://helm.sh/
- group: docs
  title: Helm Documentation
  type: Documentation
  url: https://helm.sh/docs/
- group: start
  title: Helm Quickstart Guide
  type: GettingStarted
  url: https://helm.sh/docs/intro/quickstart/
- group: build
  title: Helm GitHub Organization
  type: GitHubOrganization
  url: https://github.com/helm
- group: build
  title: Helm GitHub Repository
  type: GitHubRepository
  url: https://github.com/helm/helm
- group: company
  title: Helm Blog
  type: Blog
  url: https://helm.sh/blog/
- group: operate
  title: Helm Changelog
  type: ChangeLog
  url: https://helm.sh/docs/changelog/
- group: operate
  title: Helm Community
  type: Community
  url: https://helm.sh/community/
- group: operate
  title: Helm Slack
  type: Slack
  url: https://kubernetes.slack.com/messages/helm-users
- group: auth
  title: Helm Security Policy
  type: Security
  url: https://helm.sh/community/SECURITY
- group: other
  title: Artifact Hub
  type: ArtifactHub
  url: https://artifacthub.io/
- group: commercial
  href: https://artifacts.apis.io/helm/terms/helm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/helm-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/helm/data-license/helm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/helm-data-license.yml
created: '2025'
description: Package manager for Kubernetes that helps you define, install, and upgrade complex Kubernetes applications using charts. Helm uses a packaging format called charts, which are collections of files that describe a related set of Kubernetes resources. A chart repository is an HTTP server that houses an index.yaml file and packaged chart archives.
finops:
- has_sources: true
  method: generated
  name: Helm Finops
  primary_unit: install
  service_category: Open Source / DevOps
  slug: helm-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/helm.png
json_schemas:
- name: ChartVersion
  property_count: 18
  slug: helm-chart-version
- name: Helm Chart.yaml
  property_count: 15
  slug: helm-chart-yaml
- name: Helm Plugin Descriptor
  property_count: 10
  slug: helm-plugin
- name: Helm Chart Repository Index
  property_count: 3
  slug: helm-repository-index
- name: Helm Values YAML
  property_count: 17
  slug: helm-values-yaml
jsonld:
- class_count: 0
  name: Helm Context
  property_count: 11
  slug: helm-context
layout: provider
modified: '2026-05-19'
name: Helm
nav: Providers
network: true
overview: 'Helm publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including ChartMuseum API, Charts API, Repository API, and 7 more. Tagged areas include Helm, Charts, Cloud-Native, Container Orchestration, and DevOps.


  The Helm catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Helm''s developer surface includes documentation, getting-started guide, engineering blog, changelog, and 23 more developer resources.'
plans:
- name: Helm Plans Pricing
  plan_count: 1
  slug: helm-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: Helm Rate Limits
  slug: helm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Helm — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: helm-jsonschema-spectral-rules
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: base
      contribution: 6.28
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.2
  coverage:
    artifact_dirs: 22
    catalog_earned: 55.7
    catalog_earned_first_party: 0.0
    catalog_gap: 59.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 9.8
    contract_quality: 62.4
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 100.0
  previous_composite: 42.2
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
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/helm/helm-2026-06-20T182629.png
security:
- kind: domain-security
  name: Helm Domain Security
  slug: helm-domain-security
  summary_line: TLSv1.3 · HSTS
slug: helm
tags:
- Helm
- Charts
- Cloud-Native
- Container Orchestration
- DevOps
- Kubernetes
- Package Manager
website: https://helm.sh/
---
