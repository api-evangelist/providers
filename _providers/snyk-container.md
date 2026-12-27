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
    cli: quarter
    consent_identity: signal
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Snyk Container Agentic Access
  operation_count: 10
  slug: snyk-container-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.snyk.io/rest
  baseurl_source: spec
  description: Manage Snyk Container scanning projects
  name: Snyk Container Projects API
  phrasing_intents:
  - id: listContainerProjects
    intent: List container scanning projects
    question: Which container scanning projects exist in my organization?
  - id: getContainerProject
    intent: Get a container scanning project
    question: What are the details of one container scanning project?
  - id: deleteContainerProject
    intent: Delete a container scanning project
    question: How do I delete a container scanning project?
  - id: getProjectSbom
    intent: Generate an SBOM for a container project
    question: Can I generate a Software Bill of Materials for a container project?
  phrasing_ops: 4
  slug: snyk-container-container-projects-api
- baseURL: https://api.snyk.io/rest
  baseurl_source: spec
  description: Retrieve container vulnerability issues
  name: Snyk Container Issues API
  phrasing_intents:
  - id: listContainerIssues
    intent: List container image vulnerability issues
    question: Which container images in my org have vulnerabilities?
  - id: listPackageIssues
    intent: List package vulnerabilities found in containers
    question: What package vulnerabilities were found inside the container images I scanned?
  phrasing_ops: 2
  slug: snyk-container-issues-api
- baseURL: https://api.snyk.io/rest
  baseurl_source: spec
  description: Manage scan targets (images, registries)
  name: Snyk Container Targets API
  phrasing_intents:
  - id: listTargets
    intent: List container scan targets
    question: Which container registries and image sources are set up for scanning in my organization?
  - id: createTarget
    intent: Add a container registry target
    question: How do I start scanning a new container registry?
  - id: getTarget
    intent: Get a container scan target
    question: What are the details of one container scan target?
  - id: deleteTarget
    intent: Remove a container scan target
    question: How do I stop scanning a container registry?
  phrasing_ops: 4
  slug: snyk-container-targets-api
artifact_total: 27
collections:
- collection_type: postman
  name: Snyk Container Container Projects API
  slug: postman-snyk-container-container-projects-api
- collection_type: postman
  name: Snyk Container Container Projects Issues API
  slug: postman-snyk-container-issues-api
- collection_type: postman
  name: Snyk Container Container Projects Targets API
  slug: postman-snyk-container-targets-api
- collection_type: open
  name: Snyk Container Container Projects API
  slug: open-snyk-container-container-projects-api
- collection_type: open
  name: Snyk Container Container Projects Issues API
  slug: open-snyk-container-issues-api
- collection_type: open
  name: Snyk Container Container Projects Targets API
  slug: open-snyk-container-targets-api
- collection_type: open
  name: Snyk Container API
  slug: open-snyk-container
common:
- group: commercial
  href: https://artifacts.apis.io/snyk-container/plans/snyk-container-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snyk-container-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/snyk-container/rate-limits/snyk-container-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/snyk-container-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/snyk-container/finops/snyk-container-finops.yml
  title: ''
  type: FinOps
  url: finops/snyk-container-finops.yml
- group: other
  href: https://artifacts.apis.io/snyk-container/capabilities/snyk-container-capability-edges.yml
  title: Snyk Container Business Capability Map
  type: CapabilityMap
  url: capabilities/snyk-container-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/snyk-container/overview
- group: agent
  href: https://artifacts.apis.io/snyk-container/agentic-access/snyk-container-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/snyk-container-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/snyk-container/security/snyk-container-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/snyk-container-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/snyk-container/security/snyk-container-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/snyk-container-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/snyk-container/security/snyk-container-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snyk-container-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/snyk-container/authentication/snyk-container-authentication.yml
  title: ''
  type: Authentication
  url: authentication/snyk-container-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://snyk.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.snyk.io/scan-using-snyk/snyk-container
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.snyk.io/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/snyk
- group: company
  title: ''
  type: Blog
  url: https://snyk.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://snyk.io/plans/
- group: start
  title: ''
  type: Signup
  url: https://app.snyk.io/signup
- group: other
  title: ''
  type: REST API
  url: https://apidocs.snyk.io/
- group: docs
  title: ''
  type: API Documentation
  url: https://docs.snyk.io/snyk-api
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.snyk.io/snyk-api/changelog
- group: build
  title: ''
  type: SDKs
  url: https://github.com/snyk/snyk-sdk-java
- group: build
  title: ''
  type: CLI
  url: https://github.com/snyk/cli
- group: other
  title: ''
  type: Kubernetes Operator
  url: https://github.com/snyk/kubernetes-monitor
- group: design
  href: https://artifacts.apis.io/snyk-container/vocabulary/snyk-container-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/snyk-container-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/snyk-container/examples/snyk-container-list-projects-example.json
  title: ''
  type: Examples
  url: examples/snyk-container-list-projects-example.json
- group: build
  href: https://artifacts.apis.io/snyk-container/examples/snyk-container-list-issues-example.json
  title: ''
  type: Examples
  url: examples/snyk-container-list-issues-example.json
- group: build
  title: ''
  type: Integrations
  url: https://snyk.io/integrations/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.snyk.io/llms.txt
- group: other
  href: https://artifacts.apis.io/snyk-container/compliance/snyk-container-compliance.yml
  title: ''
  type: Attestations
  url: compliance/snyk-container-compliance.yml
created: '2026-03-26'
description: Snyk Container helps developers find and fix vulnerabilities in container images and Kubernetes workloads. It integrates into existing development workflows to provide continuous security monitoring throughout the container lifecycle, scanning Docker images, Kubernetes manifests, and Helm charts for known CVEs and misconfigurations.
examples:
- key_count: 4
  name: Snyk Container List Issues Example
  slug: snyk-container-list-issues-example
- key_count: 4
  name: Snyk Container List Projects Example
  slug: snyk-container-list-projects-example
finops:
- has_sources: true
  method: derived
  name: Snyk Container Finops
  primary_unit: subscription
  service_category: ''
  slug: snyk-container-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/snyk-container.png
json_schemas:
- name: Snyk Container Issue
  property_count: 3
  slug: snyk-container-issue
- name: Snyk Container Project
  property_count: 3
  slug: snyk-container-project
json_structures:
- name: Snyk Container Project Structure
  property_count: 0
  slug: snyk-container-project-structure
jsonld:
- class_count: 26
  name: Snyk Container Context
  property_count: 2
  slug: snyk-container-context
layout: provider
modified: '2026-09-16'
name: Snyk Container
nav: Providers
network: true
overview: 'Snyk Container publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Projects API, Issues API, and Targets API. Tagged areas include Container Images, Containers, Kubernetes, Security, and Vulnerability Management.


  The Snyk Container catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Snyk Container''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, signup flow, changelog, and 22 more developer resources.'
plans:
- name: Snyk Container Plans Pricing
  plan_count: 3
  slug: snyk-container-plans-pricing
- name: Snyk Container Price Estimates
  plan_count: 0
  slug: snyk-container-price-estimates
random_paper: 21
rate_limits:
- limit_count: 5
  name: Snyk Container Rate Limits
  slug: snyk-container-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Snyk Container — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: snyk-container-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Snyk Container API Rules
  rule_count: 9
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 3
  slug: snyk-container-rules
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.81
  coverage:
    artifact_dirs: 27
    catalog_earned: 76.0
    catalog_earned_first_party: 12.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 27.3
    contract_quality: 70.7
    developer_ergonomics: 59.3
    discoverability: 64.3
    operational_transparency: 35.7
  previous_composite: 57.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/snyk-container/snyk-container-2026-06-20T194116.png
security:
- kind: authentication
  name: Snyk Container Authentication
  slug: snyk-container-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Snyk Container Domain Security
  slug: snyk-container-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Snyk Container Vulnerability Disclosure
  slug: snyk-container-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Snyk Container Trust Center
  slug: snyk-container-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: snyk-container
tags:
- Container Images
- Containers
- Kubernetes
- Security
- Vulnerability Management
- DevSecOps
- Open Source
website: https://snyk.io/
---
