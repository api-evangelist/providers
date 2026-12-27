---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://public.sofy.ai
  baseurl_source: declared
  description: Upload and manage application builds under test.
  name: SOFY Applications API
  phrasing_intents:
  - id: uploadApplication
    intent: Upload an app build for testing
    question: How do I upload an APK or IPA for testing?
  phrasing_ops: 1
  slug: sofy-applications-api
- baseURL: https://public.sofy.ai
  baseurl_source: declared
  description: Trigger, monitor, and abort scheduled test runs.
  name: SOFY Scheduled Runs API
  phrasing_intents:
  - id: triggerScheduledRun
    intent: Queue a scheduled run for a build
    question: How do I kick off a scheduled run against a specific build and device list?
  - id: getScheduledRunStatus
    intent: Get a scheduled run's group status
    question: Has a particular test run group in my scheduled run finished yet?
  - id: fetchTestRunGroupIds
    intent: List a scheduled run's test run groups
    question: Which test run groups does a scheduled run contain?
  - id: abortScheduledRun
    intent: Abort a scheduled run
    question: How do I stop a scheduled run that is still running?
  phrasing_ops: 4
  slug: sofy-scheduled-runs-api
artifact_total: 13
asyncapis:
- description: ''
  name: Sofy Webhooks
  slug: sofy-webhooks
collections:
- collection_type: open
  name: SOFY Public Applications API
  slug: open-sofy-applications-api
- collection_type: open
  name: SOFY Public Applications Scheduled Runs API
  slug: open-sofy-scheduled-runs-api
common:
- group: commercial
  href: https://artifacts.apis.io/sofy/plans/sofy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sofy-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/sofy/capabilities/sofy-capability-edges.yml
  title: SOFY Business Capability Map
  type: CapabilityMap
  url: capabilities/sofy-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/sofy/security/sofy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sofy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sofy.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sofy.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sofy.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sofy.ai/schedule-runs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sofy.ai/getting-started
- group: docs
  href: https://artifacts.apis.io/sofy/openapi/_original/sofy-public-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/sofy-public-api-openapi.yml
- group: auth
  href: https://artifacts.apis.io/sofy/authentication/sofy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sofy-authentication.yml
- group: design
  href: https://artifacts.apis.io/sofy/conventions/sofy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sofy-conventions.yml
- group: design
  href: https://artifacts.apis.io/sofy/errors/sofy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sofy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sofy/asyncapi/sofy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sofy-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/sofy/changelog/sofy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sofy-changelog.yml
- group: design
  href: https://artifacts.apis.io/sofy/lifecycle/sofy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sofy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sofy/conformance/sofy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sofy-conformance.yml
- group: design
  href: https://artifacts.apis.io/sofy/data-model/sofy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sofy-data-model.yml
- group: agent
  href: https://artifacts.apis.io/sofy/mcp/sofy-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/sofy-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sofy/skills/sofy-upload-and-run-tests.md
  title: ''
  type: AgentSkill
  url: skills/sofy-upload-and-run-tests.md
- group: agent
  href: https://artifacts.apis.io/sofy/skills/sofy-monitor-and-abort-run.md
  title: ''
  type: AgentSkill
  url: skills/sofy-monitor-and-abort-run.md
- group: other
  href: https://artifacts.apis.io/sofy/overlays/sofy-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sofy-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sofy/llms/sofy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sofy-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://sofy.ai/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://sofy.ai/blog/
- group: build
  title: ''
  type: Integrations
  url: https://sofy.ai/integrations/
- group: commercial
  title: ''
  type: Pricing
  url: https://sofy.ai/Pricing/
- group: start
  title: ''
  type: SignUp
  url: https://web.sofy.ai/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sofy.ai/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sofy.ai/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/sofy/terms/sofy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sofy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sofy/privacy/sofy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sofy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sofy/eligibility/sofy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sofy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sofy/ai-preferences/sofy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sofy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sofy/data-license/sofy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sofy-data-license.yml
created: '2026-07-17'
description: 'SOFY is an AI-powered software testing platform that autonomously writes, executes, and maintains no-code tests across mobile, web, API, and enterprise applications. Testers describe intent in natural language and SOFY''s AI agents generate and self-heal the automation as the app changes, running against 2,000+ real devices in the cloud plus web and ERP surfaces (SAP, Dynamics 365). SOFY exposes a public REST API at https://public.sofy.ai for CI/CD automation (GitHub Actions, GitLab, Jenkins, Azure DevOps): upload application builds, trigger scheduled test runs, poll status, and abort runs, with outbound webhooks on run completion. SOFY is a portfolio company of 500 Global.'
finops:
- has_sources: true
  method: derived
  name: SOFY Finops
  primary_unit: subscription
  service_category: ''
  slug: sofy-finops
  template: false
image: https://web.sofy.ai/assets/icons/sofy-icon.svg
layout: provider
modified: '2026-07-21'
name: SOFY
nav: Providers
network: true
overview: 'SOFY publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Applications API and Scheduled Runs API. Tagged areas include Company, AI Testing, Test Automation, Mobile Testing, and QA.


  The SOFY catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  SOFY''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, support, engineering blog, and 27 more developer resources.'
plans:
- name: SOFY Plans Pricing
  plan_count: 6
  slug: sofy-plans-pricing
- name: SOFY Price Estimates
  plan_count: 0
  slug: sofy-price-estimates
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: SOFY API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: sofy-rules
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.88
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 67.1
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 54.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sofy/sofy-2026-08-17T081948.png
security:
- kind: authentication
  name: SOFY Authentication
  slug: sofy-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SOFY Domain Security
  slug: sofy-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Monitor and abort a scheduled run
  slug: sofy-monitor-and-abort-run
  url: https://artifacts.apis.io/sofy/skills/sofy-monitor-and-abort-run.md
- name: Upload a build and run scheduled tests
  slug: sofy-upload-and-run-tests
  url: https://artifacts.apis.io/sofy/skills/sofy-upload-and-run-tests.md
slug: sofy
tags:
- Company
- AI Testing
- Test Automation
- Mobile Testing
- QA
- No-Code
- Continuous Testing
- DevOps
website: https://sofy.ai
---
