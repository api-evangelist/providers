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
    error_semantics: derived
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
    oss_agent_tooling: true
    oss_license_coverage: full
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
  score: 24.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: 42Crunch Agentic Access
  operation_count: 6
  slug: 42crunch-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 6
apis:
- description: 'The 42Crunch API Security Audit performs automated static analysis of API definitions (OpenAPI 2, 3.0, 3.1 and GraphQL), running over 200 checks across format validation, data definition quality, and '
  name: 42Crunch API Security Audit
  slug: 42crunch-api-security-audit
- description: 42Crunch API Scan performs dynamic API security testing (DAST) that evaluates runtime API behavior against its OpenAPI specification. It tests how well an API adheres to its contract and identifies vu
  name: 42Crunch API Scan
  slug: 42crunch-api-scan
- description: 42Crunch API Protection deploys an API-native micro firewall (API Firewall) that provides runtime defense against API attacks. The firewall is tailor-made for each API based on its OpenAPI specificati
  name: 42Crunch API Protection
  slug: 42crunch-api-protection
- baseURL: http://localhost:8090/
  baseurl_source: spec
  description: Service health check
  name: 42Crunch Health API
  slug: 42crunch-health-api
- baseURL: http://localhost:8090/
  baseurl_source: spec
  description: Manage API conformance scan jobs on Kubernetes
  name: 42Crunch Jobs API
  slug: 42crunch-jobs-api
- baseURL: http://localhost:8090/
  baseurl_source: spec
  description: Access job execution logs
  name: 42Crunch Logs API
  slug: 42crunch-logs-api
artifact_total: 56
collections:
- collection_type: open
  name: 42Crunch API Conformance Scan Jobs Manager Health API
  slug: open-42crunch-health-api
- collection_type: open
  name: 42Crunch API Conformance Scan Manager Health Jobs API
  slug: open-42crunch-jobs-api
- collection_type: open
  name: 42Crunch API Conformance Scan Jobs Manager Health Logs API
  slug: open-42crunch-logs-api
common:
- group: commercial
  href: https://artifacts.apis.io/42crunch/plans/42crunch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/42crunch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/42crunch/rate-limits/42crunch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/42crunch-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/42crunch/finops/42crunch-finops.yml
  title: ''
  type: FinOps
  url: finops/42crunch-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/42Crunch/vscode-openapi/issues
- group: commercial
  title: AGPL-3.0
  type: License
  url: https://github.com/42Crunch/vscode-openapi/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/42crunch/agentic-access/42crunch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/42crunch-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/42crunch/security/42crunch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/42crunch-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/42crunch
- group: company
  title: ''
  type: Website
  url: https://42crunch.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.42crunch.com/latest/content/home.htm
- group: company
  title: ''
  type: Blog
  url: https://42crunch.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.42crunch.com/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://42crunch.com/pricing/
- group: learn
  title: ''
  type: Tutorials
  url: https://42crunch.com/tutorials/
- group: learn
  title: ''
  type: Webinars
  url: https://42crunch.com/webinars/
- group: company
  title: ''
  type: Partners
  url: https://42crunch.com/partners/
- group: start
  title: ''
  type: Login
  url: https://platform.42crunch.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/42Crunch
- group: operate
  title: ''
  type: IDESupport
  url: https://marketplace.visualstudio.com/items?itemName=42Crunch.vscode-openapi
- group: operate
  title: ''
  type: IDESupport
  url: https://plugins.jetbrains.com/plugin/14837-openapi-swagger-editor
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/42Crunch/vscode-openapi
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/42Crunch/api-security-audit-action
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/42Crunch/api-security-audit-action-freemium
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/42Crunch/api-security-scan-action-freemium
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/42Crunch/cicd-github-actions
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/42Crunch/scand-manager
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/42Crunch/resources
- group: design
  href: https://artifacts.apis.io/42crunch/rules/42crunch-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/42crunch-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/42crunch/vocabulary/42crunch-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/42crunch-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/42crunch/json-ld/42crunch-scand-manager-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/42crunch-scand-manager-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://42crunch.com/partners/
created: '2025-01-08'
description: 42Crunch is a leading API security company that specializes in protecting and securing APIs. They provide innovative solutions that help organizations safeguard their sensitive data and critical assets from potential cyber threats. With their comprehensive API security platform, 42Crunch offers a range of services such as API scanning, traffic monitoring, and runtime protection to ensure that APIs are secure and compliant with industry standards. Their platform covers the full API security lifecycle from design and audit through dynamic testing and runtime firewall protection.
examples:
- key_count: 1
  name: Scand Manager Error Example
  slug: scand-manager-error-example
- key_count: 0
  name: Scand Manager Job Name Example
  slug: scand-manager-job-name-example
- key_count: 5
  name: Scand Manager Job Spec Example
  slug: scand-manager-job-spec-example
- key_count: 1
  name: Scand Manager Job Status Example
  slug: scand-manager-job-status-example
- key_count: 1
  name: Scand Manager Jobs Example
  slug: scand-manager-jobs-example
features:
- description: Automated static analysis of OpenAPI and GraphQL definitions running over 200 security checks, scoring APIs 0-100 for vulnerability and compliance issues.
  name: API Security Audit
- description: Dynamic API Security Testing that evaluates runtime API behavior against its OpenAPI contract, identifying vulnerabilities that appear only at runtime.
  name: API Scan (DAST)
- description: API-native micro firewall that enforces OpenAPI contract compliance at runtime, blocking malformed requests, unauthorized access, and API attacks.
  name: API Firewall
- description: Identifies and catalogs APIs across environments to provide full visibility into the API attack surface.
  name: API Discovery
- description: GitHub Actions and other CI/CD pipeline integrations for automated security scanning in deployment workflows.
  name: CI/CD Integration
- description: Plugins for VS Code and IntelliJ/JetBrains IDEs that provide real-time OpenAPI editing, validation, and security feedback during API design.
  name: IDE Integration
- description: Enforces security best practices in OpenAPI specifications covering authentication, data validation, input/output schemas, and transport security.
  name: OpenAPI Contract Security
- description: Scand Manager provides a Kubernetes wrapper for running 42Crunch API Scan in containerized environments.
  name: Kubernetes Support
finops:
- has_sources: true
  method: generated
  name: 42Crunch Finops
  primary_unit: seat-month
  service_category: API Security
  slug: 42crunch-finops
  template: false
image: /assets/icons/42crunch.png
integrations:
- description: Native GitHub Actions for API Security Audit and API Scan, enabling automated security checks in GitHub CI/CD workflows.
  name: GitHub Actions
- description: OpenAPI extension for Visual Studio Code providing real-time API editing, validation, and security feedback with 42Crunch integration.
  name: VS Code
- description: OpenAPI/Swagger Editor plugin for IntelliJ IDEA and other JetBrains IDEs.
  name: IntelliJ / JetBrains
- description: Scand Manager provides Kubernetes-native deployment of API Scan for containerized API security testing.
  name: Kubernetes
- description: Tekton Pipelines catalog integration for CI/CD security scanning tasks.
  name: Tekton
- description: SonarQube plugin that integrates 42Crunch API security audit results into code quality dashboards.
  name: SonarQube
- description: API Firewall integrates with API gateway infrastructure to enforce contract compliance at the network edge.
  name: API Gateways
- description: Runtime protection events can be forwarded to SIEM and SOC platforms for centralized threat monitoring and alerting.
  name: SIEM / SOC Systems
- description: Data Center App Performance Toolkit support for Atlassian platform integration.
  name: Atlassian
json_schemas:
- name: Error
  property_count: 1
  slug: scand-manager-error
- name: JobName
  property_count: 0
  slug: scand-manager-job-name
- name: JobSpec
  property_count: 6
  slug: scand-manager-job-spec
- name: JobStatus
  property_count: 2
  slug: scand-manager-job-status
- name: Jobs
  property_count: 1
  slug: scand-manager-jobs
json_structures:
- name: Scand Manager Error Structure
  property_count: 1
  slug: scand-manager-error-structure
- name: Scand Manager Job Name Structure
  property_count: 0
  slug: scand-manager-job-name-structure
- name: Scand Manager Job Spec Structure
  property_count: 6
  slug: scand-manager-job-spec-structure
- name: Scand Manager Job Status Structure
  property_count: 2
  slug: scand-manager-job-status-structure
- name: Scand Manager Jobs Structure
  property_count: 1
  slug: scand-manager-jobs-structure
jsonld:
- class_count: 5
  name: 42Crunch Scand Manager Context
  property_count: 8
  slug: 42crunch-scand-manager-context
layout: provider
modified: '2026-05-19'
name: 42Crunch
nav: Providers
network: true
overview: '42Crunch is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Health API, Jobs API, Logs API, and 3 more. Tagged areas include API Security, Platform, Scanning, Security, and OpenAPI.


  The 42Crunch catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  42Crunch''s developer surface includes documentation, engineering blog, support, pricing, and 27 more developer resources.'
plans:
- name: 42Crunch Plans Pricing
  plan_count: 4
  slug: 42crunch-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 3
  name: 42Crunch Rate Limits
  slug: 42crunch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: 42Crunch — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: 42crunch-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: 42Crunch API Rules
  rule_count: 47
  severity_counts:
    error: 12
    hint: 0
    info: 11
    warn: 24
  slug: 42crunch-spectral-rules
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    - against: base
      contribution: -0.66
      facet: open_source
      score: 22.7
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.04
  coverage:
    artifact_dirs: 20
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 27.3
    contract_quality: 30.7
    developer_ergonomics: 20.9
    discoverability: 62.5
    operational_transparency: 11.9
  open_source:
    applies: true
    score: 22.7
  previous_composite: 27.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 4
      marker_coverage: 100.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/42crunch/42crunch-2026-06-20T162707.png
security:
- kind: domain-security
  name: 42Crunch Domain Security
  slug: 42crunch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 42crunch
tags:
- API Security
- Platform
- Scanning
- Security
- OpenAPI
- DevSecOps
use_cases:
- description: Embed automated API security scanning into CI/CD pipelines via GitHub Actions to catch vulnerabilities before they reach production.
  name: API Security Testing in CI/CD
- description: Audit OpenAPI definitions for security flaws, missing authentication, weak data validation, and schema gaps before API deployment.
  name: OpenAPI Specification Review
- description: Deploy the API Firewall in front of production APIs to enforce contract compliance and block attacks in real time.
  name: Runtime API Protection
- description: Provide development, security, and operations teams with shared visibility into API security posture throughout the API lifecycle.
  name: DevSecOps API Governance
- description: Systematically identify and remediate OWASP API Security Top 10 vulnerabilities in API definitions and runtime behavior.
  name: OWASP API Top 10 Compliance
- description: Address regulatory and compliance requirements for API security in banking, financial services, and insurance sectors.
  name: API Security for Financial Services
- description: Secure healthcare APIs handling sensitive patient data against unauthorized access and data exposure vulnerabilities.
  name: Healthcare API Security
website: https://42crunch.com/
---
