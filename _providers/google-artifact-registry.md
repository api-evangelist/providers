---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 0
  name: Google Artifact Registry Agentic Access
  operation_count: 69
  slug: google-artifact-registry-agentic-access
  summary_line: 69 operations · 38 acting
api_count: 1
apis:
- baseURL: https://artifactregistry.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Artifact Registry — 5 operation(s) for projects.
  name: Google Artifact Registry Projects API
  slug: google-artifact-registry-projects-api
artifact_total: 23
collections:
- collection_type: open
  name: Google Artifact Registry DockerImages API
  slug: open-google-artifact-registry-dockerimages-api
- collection_type: open
  name: Google Artifact Registry DockerImages Files API
  slug: open-google-artifact-registry-files-api
- collection_type: open
  name: Google Artifact Registry DockerImages Google Artifact Registry API API
  slug: open-google-artifact-registry-google-artifact-registry-api-api
- collection_type: open
  name: Google Artifact Registry DockerImages Locations API
  slug: open-google-artifact-registry-locations-api
- collection_type: open
  name: Google Artifact Registry DockerImages MavenArtifacts API
  slug: open-google-artifact-registry-mavenartifacts-api
- collection_type: open
  name: Google Artifact Registry DockerImages NpmPackages API
  slug: open-google-artifact-registry-npmpackages-api
- collection_type: open
  name: Google Artifact Registry DockerImages Packages API
  slug: open-google-artifact-registry-packages-api
- collection_type: open
  name: Google Artifact Registry DockerImages PythonPackages API
  slug: open-google-artifact-registry-pythonpackages-api
- collection_type: open
  name: Google Artifact Registry DockerImages Repositories API
  slug: open-google-artifact-registry-repositories-api
- collection_type: open
  name: Google Artifact Registry DockerImages Tags API
  slug: open-google-artifact-registry-tags-api
- collection_type: open
  name: Google Artifact Registry DockerImages Versions API
  slug: open-google-artifact-registry-versions-api
- collection_type: open
  name: Google Artifact Registry API
  slug: open-google-artifact-registry
common:
- group: operate
  title: ''
  type: Deprecation
  url: https://cloud.google.com/terms/deprecation
- group: design
  href: https://artifacts.apis.io/google-artifact-registry/rules/google-artifact-registry-rules.yml
  title: ''
  type: Spectral
  url: rules/google-artifact-registry-rules.yml
- group: design
  href: https://artifacts.apis.io/google-artifact-registry/json-ld/google-artifact-registry-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-artifact-registry-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-artifact-registry/vocabulary/google-artifact-registry-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-artifact-registry-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-artifact-registry/data-model/google-artifact-registry-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-artifact-registry-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-artifact-registry/cli/google-artifact-registry-cli.yml
  title: ''
  type: CLI
  url: cli/google-artifact-registry-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-artifact-registry/changelog/google-artifact-registry-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-artifact-registry-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-artifact-registry/lifecycle/google-artifact-registry-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-artifact-registry-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-artifact-registry/errors/google-artifact-registry-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-artifact-registry-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-artifact-registry/conformance/google-artifact-registry-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-artifact-registry-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-artifact-registry/llms/google-artifact-registry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-artifact-registry-llms.txt
- group: agent
  href: https://artifacts.apis.io/google-artifact-registry/well-known/google-artifact-registry-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-artifact-registry-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-artifact-registry/hosts/google-artifact-registry-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-artifact-registry-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-artifact-registry/integrations/google-artifact-registry-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-artifact-registry-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-artifact-registry/packages/google-artifact-registry-packages.yml
  title: ''
  type: SDKs
  url: packages/google-artifact-registry-packages.yml
- group: build
  href: https://artifacts.apis.io/google-artifact-registry/packages/google-artifact-registry-packages.yml
  title: ''
  type: Packages
  url: packages/google-artifact-registry-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S436446409:1794455810875449
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cloud.google.cn/support/docs/reference/v2
- group: commercial
  href: https://artifacts.apis.io/google-artifact-registry/plans/google-artifact-registry-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-artifact-registry-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-artifact-registry/rate-limits/google-artifact-registry-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-artifact-registry-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-artifact-registry/finops/google-artifact-registry-finops.yml
  title: ''
  type: FinOps
  url: finops/google-artifact-registry-finops.yml
- group: agent
  href: https://artifacts.apis.io/google-artifact-registry/agentic-access/google-artifact-registry-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-artifact-registry-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-artifact-registry/security/google-artifact-registry-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-artifact-registry-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-artifact-registry/security/google-artifact-registry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-artifact-registry-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-artifact-registry/authentication/google-artifact-registry-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-artifact-registry-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-artifact-registry/scopes/google-artifact-registry-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-artifact-registry-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/artifact-registry
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/artifact-registry/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/artifact-registry/docs/overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/artifact-registry/pricing
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: start
  title: ''
  type: Signup
  url: https://cloud.google.com/free
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: operate
  title: ''
  type: ChangeLog
  url: https://cloud.google.com/artifact-registry/docs/release-notes
- group: docs
  title: ''
  type: APIReference
  url: https://cloud.google.com/artifact-registry/docs/reference/rest
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/terms/site-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
created: '2026-03-26'
description: Google Artifact Registry is a universal package manager for managing container images, language packages, and OS packages on Google Cloud. It provides a single location for storing and managing artifacts with integration into Google Cloud CI/CD tooling, vulnerability scanning, and fine-grained access control.
finops:
- has_sources: false
  method: generated
  name: Google Artifact Registry Finops
  primary_unit: request
  service_category: API
  slug: google-artifact-registry-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-artifact-registry.png
jsonld:
- class_count: 91
  name: Google Artifact Registry Context
  property_count: 149
  slug: google-artifact-registry-context
layout: provider
modified: '2026-09-16'
name: Google Artifact Registry
nav: Providers
network: true
overview: 'Google Artifact Registry is listed with 1 API on the [APIs.io](https://apis.io/) network: Projects API. Tagged areas include Artifacts, Containers, Google Cloud, Packages, and Registry.


  The Google Artifact Registry catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Google Artifact Registry''s developer surface includes CLI, changelog, sandbox, authentication, documentation, getting-started guide, pricing, and 34 more developer resources.'
plans:
- name: Google Artifact Registry Plans Pricing
  plan_count: 3
  slug: google-artifact-registry-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 8
  name: Google Artifact Registry Rate Limits
  slug: google-artifact-registry-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Artifact Registry API Rules
  rule_count: 64
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 5
  slug: google-artifact-registry-rules
scopes:
- name: Google Artifact Registry Scopes
  scope_count: 1
  slug: google-artifact-registry-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 71.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 67.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.81
  coverage:
    artifact_dirs: 34
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 80.3
    developer_ergonomics: 74.4
    discoverability: 73.2
    operational_transparency: 78.6
  previous_composite: 71.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/google-artifact-registry/google-artifact-registry-2026-06-20T182019.png
security:
- kind: authentication
  name: Google Artifact Registry Authentication
  slug: google-artifact-registry-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Artifact Registry Domain Security
  slug: google-artifact-registry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Artifact Registry Vulnerability Disclosure
  slug: google-artifact-registry-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-artifact-registry
tags:
- Artifacts
- Containers
- Google Cloud
- Packages
- Registry
website: https://cloud.google.com/artifact-registry
---
