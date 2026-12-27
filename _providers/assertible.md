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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Assertible Agentic Access
  operation_count: 3
  slug: assertible-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 1
apis:
- baseURL: https://assertible.com
  baseurl_source: spec
  description: 'Assertible''s public programmatic surface, used to drive test runs from a CI/CD pipeline. It consists of two documented POST operations on assertible.com: a trigger URL that runs a web service''s tests '
  name: Assertible API
  slug: assertible-api
- baseURL: https://assertible.com
  baseurl_source: spec
  description: Notify Assertible of deployments and trigger tests
  name: Assertible Deployments API
  slug: assertible-deployments-api
artifact_total: 27
collections:
- collection_type: open
  name: Assertible Deployments API
  slug: open-assertible-deployments-api
- collection_type: open
  name: Assertible API
  slug: open-assertible
common:
- group: operate
  href: https://artifacts.apis.io/assertible/rate-limits/assertible-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/assertible-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/assertible/finops/assertible-finops.yml
  title: ''
  type: FinOps
  url: finops/assertible-finops.yml
- group: company
  title: ''
  type: Website
  url: https://assertible.com/
- group: agent
  href: https://artifacts.apis.io/assertible/agentic-access/assertible-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/assertible-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/assertible/security/assertible-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assertible-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/assertible/authentication/assertible-authentication.yml
  title: ''
  type: Authentication
  url: authentication/assertible-authentication.yml
- group: design
  href: https://artifacts.apis.io/assertible/conventions/assertible-conventions.yml
  title: ''
  type: Conventions
  url: conventions/assertible-conventions.yml
- group: design
  href: https://artifacts.apis.io/assertible/conventions/assertible-conventions.yml
  title: Idempotency and reversibility semantics
  type: Idempotency
  url: conventions/assertible-conventions.yml
- group: design
  href: https://artifacts.apis.io/assertible/errors/assertible-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/assertible-problem-types.yml
- group: design
  href: https://artifacts.apis.io/assertible/lifecycle/assertible-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/assertible-lifecycle.yml
- group: operate
  title: Assertible Status
  type: StatusPage
  url: http://status.assertible.com
- group: design
  href: https://artifacts.apis.io/assertible/conformance/assertible-conformance.yml
  title: ''
  type: Conformance
  url: conformance/assertible-conformance.yml
- group: design
  href: https://artifacts.apis.io/assertible/data-model/assertible-data-model.yml
  title: ''
  type: DataModel
  url: data-model/assertible-data-model.yml
- group: build
  href: https://artifacts.apis.io/assertible/packages/assertible-packages.yml
  title: ''
  type: Packages
  url: packages/assertible-packages.yml
- group: agent
  href: https://artifacts.apis.io/assertible/llms/assertible-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/assertible-llms.txt
- group: agent
  href: https://artifacts.apis.io/assertible/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/assertible/mcp/assertible-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/assertible-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/assertible/plans/assertible-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/assertible-plans-pricing.yml
- group: commercial
  title: Plans and Pricing
  type: Pricing
  url: https://assertible.com/plans
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://assertible.com/termsofservice
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://assertible.com/privacypolicy
- group: operate
  title: Contact Assertible
  type: Support
  url: https://assertible.com/contact
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/AssertibleApp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/assertible
- group: start
  title: Assertible Website
  type: Portal
  url: https://assertible.com/
- group: docs
  title: Documentation
  type: Documentation
  url: https://assertible.com/docs
- group: company
  title: Blog
  type: Blog
  url: https://assertible.com/blog
- group: start
  title: Sign Up
  type: SignUp
  url: https://assertible.com/signup
- group: start
  title: Login
  type: Login
  url: https://assertible.com/login
- group: build
  title: Assertible GitHub Organization
  type: GitHubOrganization
  url: https://github.com/assertible
- group: commercial
  href: https://artifacts.apis.io/assertible/terms/assertible-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/assertible-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/assertible/privacy/assertible-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/assertible-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/assertible/eligibility/assertible-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/assertible-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/assertible/ai-preferences/assertible-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/assertible-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/assertible/data-license/assertible-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/assertible-data-license.yml
created: '2025-01-08'
description: Assertible provides a reliable first line of defense against web service failures by providing simple and powerful assertions to test and monitor APIs. It enables automated API testing with assertions on response status, headers, body content, and performance, with integrations for CI/CD pipelines and notifications. Assertible supports scheduled API monitoring, deployment testing triggered via webhooks, and team collaboration for API quality assurance workflows. The platform integrates with GitHub, Slack, PagerDuty, and other tools for seamless notification and incident management.
features:
- description: Define assertions on API response status codes, headers, response body content, JSON Schema compliance, and response time to validate API behavior.
  name: API Test Assertions
- description: Run API tests on a scheduled basis (hourly, daily, etc.) to continuously monitor production APIs for availability and correctness.
  name: Scheduled Monitoring
- description: Trigger Assertible test suites automatically after deployments via webhooks, ensuring API quality gates are enforced in CI/CD pipelines.
  name: Deployment Testing
- description: Validate API responses against JSON Schema definitions to ensure response payloads match expected data structures.
  name: JSON Schema Validation
- description: Share test suites and API monitoring configurations across teams with role-based access and shared notification channels.
  name: Team Collaboration
finops:
- has_sources: true
  method: derived
  name: Assertible Finops
  primary_unit: account
  service_category: ''
  slug: assertible-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/assertible.png
integrations:
- description: Integration with GitHub for triggering tests on pull requests and deployment events through GitHub Actions and webhooks.
  name: GitHub
- description: Slack notifications for test failures, alerts, and monitoring events from Assertible test runs.
  name: Slack
- description: PagerDuty integration for escalating API monitoring failures to on-call teams for incident response.
  name: PagerDuty
- description: Integration with CircleCI pipelines for running Assertible test suites as part of continuous integration workflows.
  name: CircleCI
layout: provider
modified: '2026-09-04'
name: Assertible
nav: Providers
network: true
overview: 'Assertible publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Deployments API, and 1 more. Tagged areas include API Testing, Monitoring, Quality Assurance, Testing, and CI/CD.


  The Assertible catalog on APIs.io includes 1 Spectral governance ruleset.


  Assertible''s developer surface includes authentication, pricing, support, developer portal, documentation, engineering blog, signup flow, and 28 more developer resources.'
plans:
- name: Assertible Plans Pricing
  plan_count: 4
  slug: assertible-plans-pricing
- name: Assertible Price Estimates
  plan_count: 0
  slug: assertible-price-estimates
random_paper: 30
rate_limits:
- limit_count: 0
  name: Assertible Rate Limits
  slug: assertible-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Assertible API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: assertible-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 48.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.65
  coverage:
    artifact_dirs: 37
    catalog_earned: 51.5
    catalog_earned_first_party: 12.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 30.8
    developer_ergonomics: 57.6
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 49.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 66.7
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/assertible/assertible-2026-06-20T172506.png
security:
- kind: authentication
  name: Assertible Authentication
  slug: assertible-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: Assertible Domain Security
  slug: assertible-domain-security
  summary_line: TLSv1.2 · DMARC
skill_count: 3
skills:
- name: assertible-deployment-test-gate
  slug: assertible-deployment-test-gate
  url: https://artifacts.apis.io/assertible/skills/assertible-deployment-test-gate.md
- name: assertible-sync-spec-tests
  slug: assertible-sync-spec-tests
  url: https://artifacts.apis.io/assertible/skills/assertible-sync-spec-tests.md
- name: assertible-trigger-test-run
  slug: assertible-trigger-test-run
  url: https://artifacts.apis.io/assertible/skills/assertible-trigger-test-run.md
slug: assertible
tags:
- API Testing
- Monitoring
- Quality Assurance
- Testing
- CI/CD
- Developer Tools
use_cases:
- description: Development teams trigger Assertible test suites after each deployment to verify APIs are functioning correctly before traffic shifts.
  name: Post-Deployment Validation
- description: Operations teams use scheduled Assertible tests to monitor API availability and receive alerts when endpoints fail.
  name: API Uptime Monitoring
- description: QA teams use JSON Schema assertions to validate that API responses match documented contracts and catch breaking changes.
  name: API Contract Testing
website: https://assertible.com/
---
