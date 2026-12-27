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
    cli: half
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
    mcp_server: documented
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
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Jenkins Agentic Access
  operation_count: 8
  slug: jenkins-agentic-access
  summary_line: 8 operations · 2 acting
api_count: 4
apis:
- baseURL_template: https://{jenkinsHost}
  baseurl_source: spec_template
  description: Connected build agents.
  name: Jenkins Computer API
  slug: jenkins-computer-api
- baseURL_template: https://{jenkinsHost}
  baseurl_source: spec_template
  description: Jenkins jobs and their builds.
  name: Jenkins Jobs API
  slug: jenkins-jobs-api
- baseURL_template: https://{jenkinsHost}
  baseurl_source: spec_template
  description: The build queue.
  name: Jenkins Queue API
  slug: jenkins-queue-api
- baseURL_template: https://{jenkinsHost}
  baseurl_source: spec_template
  description: Information about the Jenkins instance.
  name: Jenkins Server API
  slug: jenkins-server-api
arazzos:
- description: Enumerate the jobs on an instance, drill into one job, and read the detail of its most recent build.
  name: Jenkins Discover Jobs and Inspect the Latest Build
  slug: jenkins-inspect-job-latest-build-workflow
- description: Read instance mode and executor count, check agents are online, and measure queue depth.
  name: Jenkins Instance Health and Capacity Check
  slug: jenkins-instance-health-check-workflow
- description: Trigger a parameterless job, watch it leave the queue, and poll the build until it finishes.
  name: Jenkins Trigger a Build and Await the Result
  slug: jenkins-trigger-build-and-await-result-workflow
- description: Submit build parameters to a parameterized job, confirm it queued, and poll until it finishes.
  name: Jenkins Trigger a Parameterized Build and Await the Result
  slug: jenkins-trigger-parameterized-build-workflow
artifact_total: 22
collections:
- collection_type: open
  name: Jenkins Remote Access Computer API
  slug: open-jenkins-computer-api
- collection_type: open
  name: Jenkins Remote Access Computer Jobs API
  slug: open-jenkins-jobs-api
- collection_type: open
  name: Jenkins Remote Access Computer Queue API
  slug: open-jenkins-queue-api
- collection_type: open
  name: Jenkins Remote Access Computer Server API
  slug: open-jenkins-server-api
- collection_type: open
  name: Jenkins Remote Access API
  slug: open-jenkins
common:
- group: commercial
  href: https://artifacts.apis.io/jenkins/plans/jenkins-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jenkins-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jenkins/rate-limits/jenkins-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jenkins-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jenkins/finops/jenkins-finops.yml
  title: ''
  type: FinOps
  url: finops/jenkins-finops.yml
- group: other
  href: https://artifacts.apis.io/jenkins/capabilities/jenkins-capability-edges.yml
  title: Jenkins Business Capability Map
  type: CapabilityMap
  url: capabilities/jenkins-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/jenkins/arazzo/jenkins-trigger-build-and-await-result-workflow.yml
  title: Jenkins Trigger a Build and Await the Result
  type: Arazzo
  url: arazzo/jenkins-trigger-build-and-await-result-workflow.yml
- group: design
  href: https://artifacts.apis.io/jenkins/arazzo/jenkins-trigger-parameterized-build-workflow.yml
  title: Jenkins Trigger a Parameterized Build and Await the Result
  type: Arazzo
  url: arazzo/jenkins-trigger-parameterized-build-workflow.yml
- group: design
  href: https://artifacts.apis.io/jenkins/arazzo/jenkins-inspect-job-latest-build-workflow.yml
  title: Jenkins Discover Jobs and Inspect the Latest Build
  type: Arazzo
  url: arazzo/jenkins-inspect-job-latest-build-workflow.yml
- group: design
  href: https://artifacts.apis.io/jenkins/arazzo/jenkins-instance-health-check-workflow.yml
  title: Jenkins Instance Health and Capacity Check
  type: Arazzo
  url: arazzo/jenkins-instance-health-check-workflow.yml
- group: agent
  href: https://artifacts.apis.io/jenkins/agentic-access/jenkins-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jenkins-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jenkins/security/jenkins-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jenkins-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jenkins/security/jenkins-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jenkins-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/jenkins/authentication/jenkins-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jenkins-authentication.yml
- group: build
  href: https://artifacts.apis.io/jenkins/packages/jenkins-packages.yml
  title: ''
  type: Packages
  url: packages/jenkins-packages.yml
- group: agent
  href: https://artifacts.apis.io/jenkins/well-known/jenkins-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jenkins-well-known.yml
- group: auth
  href: https://artifacts.apis.io/jenkins/well-known/jenkins-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jenkins-security.txt
- group: agent
  href: https://artifacts.apis.io/jenkins/mcp/jenkins-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jenkins-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jenkins/llms/jenkins-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jenkins-llms.txt
- group: other
  href: https://artifacts.apis.io/jenkins/overlays/jenkins-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/jenkins-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/jenkins/conformance/jenkins-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jenkins-conformance.yml
- group: design
  href: https://artifacts.apis.io/jenkins/lifecycle/jenkins-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jenkins-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jenkins/conventions/jenkins-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jenkins-conventions.yml
- group: operate
  href: https://artifacts.apis.io/jenkins/changelog/jenkins-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/jenkins-changelog.yml
- group: build
  href: https://artifacts.apis.io/jenkins/cli/jenkins-cli.yml
  title: ''
  type: CLI
  url: cli/jenkins-cli.yml
- group: design
  href: https://artifacts.apis.io/jenkins/data-model/jenkins-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jenkins-data-model.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jenkinsio
- group: company
  title: ''
  type: Website
  url: https://www.jenkins.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.jenkins.io/doc/pipeline/tour/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://www.jenkins.io/doc/
- group: other
  title: ''
  type: Installation
  url: https://www.jenkins.io/doc/book/installing/
- group: build
  title: ''
  type: Plugins
  url: https://plugins.jenkins.io/
- group: learn
  title: ''
  type: Tutorials
  url: https://www.jenkins.io/doc/tutorials/
- group: company
  title: ''
  type: Blog
  url: https://www.jenkins.io/node/
- group: operate
  title: ''
  type: Community
  url: https://www.jenkins.io/participate/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jenkinsci
- group: auth
  title: ''
  type: SecurityAdvisories
  url: https://www.jenkins.io/security/advisories/
- group: other
  title: ''
  type: Governance
  url: https://www.jenkins.io/project/governance/
- group: operate
  title: ''
  type: RoadMap
  url: https://www.jenkins.io/project/roadmap/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jenkins.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jenkins.io/project/conduct/
- group: commercial
  href: https://artifacts.apis.io/jenkins/terms/jenkins-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jenkins-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jenkins/eligibility/jenkins-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jenkins-eligibility.yml
created: '2024-01-01'
description: Jenkins is the leading open source automation server that enables developers to reliably build, test, and deploy software. Jenkins exposes a machine-consumable Remote Access API for nearly every resource it manages, available in XML (with XPath filtering), JSON (with JSONP), and a Python-compatible variant, and supports HTTP Basic auth with API tokens for scripted clients.
finops:
- has_sources: false
  method: generated
  name: Jenkins Finops
  primary_unit: request
  service_category: API
  slug: jenkins-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jenkins.png
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP; 18 tools listed.
  name: Jenkins MCP Server
  slug: jenkins-mcp-server
modified: '2026-06-20'
name: Jenkins
nav: Providers
network: true
overview: 'Jenkins is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Computer API, Jobs API, Queue API, and 1 more. Tagged areas include Automation, Build Server, CI/CD, Continuous Delivery, and Continuous Integration.


  The Jenkins catalog on APIs.io includes 1 Spectral governance ruleset.


  Jenkins'' developer surface includes authentication, changelog, CLI, getting-started guide, documentation, engineering blog, and 35 more developer resources.'
plans:
- name: Jenkins Plans Pricing
  plan_count: 3
  slug: jenkins-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Jenkins Rate Limits
  slug: jenkins-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Jenkins API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: jenkins-rules
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 15.1
      score: 29.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.9
  coverage:
    artifact_dirs: 31
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 51.3
    developer_ergonomics: 48.8
    discoverability: 61.7
    operational_transparency: 40.5
  previous_composite: 41.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jenkins/jenkins-2026-06-20T183720.png
security:
- kind: authentication
  name: Jenkins Authentication
  slug: jenkins-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Jenkins Domain Security
  slug: jenkins-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Jenkins Vulnerability Disclosure
  slug: jenkins-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jenkins
tags:
- Automation
- Build Server
- CI/CD
- Continuous Delivery
- Continuous Integration
- DevOps
- Open Source
- Remote Access API
website: https://www.jenkins.io/
---
