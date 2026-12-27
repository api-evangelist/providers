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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.qawolf.com
  baseurl_source: declared
  description: Continuous integration triggers and pipeline gating
  name: QA Wolf CI API
  phrasing_intents:
  - id: notifyDeploySuccess
    intent: Notify QA Wolf of a successful deployment
    question: How do I trigger a test run after a successful deployment?
  - id: notifyEnvironmentTerminated
    intent: Notify QA Wolf an ephemeral environment closed
    question: What happens to runs when an ephemeral environment is torn down?
  - id: getCiGreenlight
    intent: Poll a run's outcome to gate a CI pipeline
    question: How do I pass or fail my CI pipeline based on a QA Wolf run?
  - id: getRunInputExecutableSignedUrl
    intent: Generate a signed URL to upload an executable
    question: How do I upload an executable file to QA Wolf for a run?
  - id: uploadRunInputExecutable
    intent: Upload an executable file to QA Wolf
    question: How do I upload an executable once I have a signed URL?
  phrasing_ops: 5
  slug: qa-wolf-ci-api
- baseURL: https://app.qawolf.com
  baseurl_source: declared
  description: Deployment and environment lifecycle notifications to QA Wolf
  name: QA Wolf Webhooks API
  phrasing_intents:
  - id: notifyDeploySuccess
    intent: Notify QA Wolf of a successful deployment
    question: How do I trigger a QA Wolf test run after a successful deployment?
  - id: notifyEnvironmentTerminated
    intent: Notify QA Wolf that an ephemeral environment was terminated
    question: How do I tell QA Wolf an ephemeral environment was torn down?
  phrasing_ops: 2
  slug: qa-wolf-webhooks-api
artifact_total: 13
asyncapis:
- description: ''
  name: Qa Wolf Webhooks
  slug: qa-wolf-webhooks
collections:
- collection_type: open
  name: QA Wolf REST CI API
  slug: open-qa-wolf-ci-api
- collection_type: open
  name: QA Wolf REST CI Webhooks API
  slug: open-qa-wolf-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/qa-wolf/plans/qa-wolf-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qa-wolf-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.qawolf.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/qa-wolf/overlays/qa-wolf-rest-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/qa-wolf-rest-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/qa-wolf/terms/qa-wolf-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qa-wolf-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qa-wolf/privacy/qa-wolf-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qa-wolf-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qa-wolf/eligibility/qa-wolf-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qa-wolf-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/qa-wolf/ai-preferences/qa-wolf-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/qa-wolf-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/qa-wolf/data-license/qa-wolf-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/qa-wolf-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/qawolf/agent-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/qawolf/cli
- group: company
  title: ''
  type: Website
  url: https://www.qawolf.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.qawolf.com/qawolf/Welcome-to-QA-Wolf
- group: docs
  title: ''
  type: Documentation
  url: https://docs.qawolf.com/qawolf/Welcome-to-QA-Wolf
- group: docs
  title: ''
  type: APIReference
  url: https://docs.qawolf.com/qawolf/rest-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.qawolf.com/qawolf/quick-start
- group: company
  title: ''
  type: Blog
  url: https://www.qawolf.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qawolf
- group: operate
  title: ''
  type: Support
  url: mailto:hello@qawolf.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.qawolf.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.qawolf.com/get-started
- group: start
  title: ''
  type: Login
  url: https://app.qawolf.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qawolf.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qawolf.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.qawolf.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.qawolf.com/
- group: auth
  href: https://artifacts.apis.io/qa-wolf/authentication/qa-wolf-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qa-wolf-authentication.yml
- group: auth
  href: https://artifacts.apis.io/qa-wolf/security/qa-wolf-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/qa-wolf-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/qa-wolf/security/qa-wolf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qa-wolf-domain-security.yml
- group: build
  href: https://artifacts.apis.io/qa-wolf/packages/qa-wolf-packages.yml
  title: ''
  type: Packages
  url: packages/qa-wolf-packages.yml
- group: build
  href: https://artifacts.apis.io/qa-wolf/packages/qa-wolf-packages.yml
  title: ''
  type: SDKs
  url: packages/qa-wolf-packages.yml
- group: build
  href: https://artifacts.apis.io/qa-wolf/cli/qa-wolf-cli.yml
  title: ''
  type: CLI
  url: cli/qa-wolf-cli.yml
- group: agent
  href: https://artifacts.apis.io/qa-wolf/llms/qa-wolf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qa-wolf-llms.txt
- group: design
  href: https://artifacts.apis.io/qa-wolf/asyncapi/qa-wolf-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/qa-wolf-webhooks.yml
- group: design
  href: https://artifacts.apis.io/qa-wolf/conventions/qa-wolf-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qa-wolf-conventions.yml
- group: design
  href: https://artifacts.apis.io/qa-wolf/errors/qa-wolf-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qa-wolf-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qa-wolf/lifecycle/qa-wolf-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qa-wolf-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/qa-wolf/conformance/qa-wolf-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qa-wolf-conformance.yml
- group: agent
  href: https://artifacts.apis.io/qa-wolf/mcp/qa-wolf-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/qa-wolf-mcp.yml
- group: design
  href: https://artifacts.apis.io/qa-wolf/data-model/qa-wolf-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qa-wolf-data-model.yml
- group: agent
  href: https://artifacts.apis.io/qa-wolf/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: 'QA Wolf is a hybrid platform and service that takes QA off software teams'' plates: AI maps an application''s user journeys, converts plain-language prompts into Playwright and Appium tests, and runs those flows in massively parallel cloud infrastructure across web, iOS, and Android. Alongside the platform QA Wolf offers coverage-as-a-service staffed by dedicated QA engineers. For developers it ships a first-party TypeScript toolchain — the qawolf CLI, a CI SDK, and the @qawolf/flows, @qawolf/emails, @qawolf/testkit, and @qawolf/pom libraries — plus a small v0 REST API and CI webhooks for triggering runs and gating deployment pipelines. This profile was enriched by the API Evangelist pipeline from QA Wolf''s public developer surface.'
finops:
- has_sources: true
  method: derived
  name: QA Wolf Finops
  primary_unit: test run
  service_category: ''
  slug: qa-wolf-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qa-wolf.png
layout: provider
modified: '2026-10-06'
name: QA Wolf
nav: Providers
network: true
overview: 'QA Wolf publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: CI API and Webhooks API. Tagged areas include Company, Developer Tools, Testing, Test Automation, and QA.


  The QA Wolf catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  QA Wolf''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 33 more developer resources.'
plans:
- name: QA Wolf Plans Pricing
  plan_count: 5
  slug: qa-wolf-plans-pricing
- name: QA Wolf Price Estimates
  plan_count: 0
  slug: qa-wolf-price-estimates
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: QA Wolf API Rules
  rule_count: 63
  severity_counts:
    error: 56
    hint: 0
    info: 6
    warn: 1
  slug: qa-wolf-rules
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.72
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 18.2
    contract_quality: 22.7
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 50.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/qa-wolf/qa-wolf-2026-08-17T081412.png
security:
- kind: authentication
  name: QA Wolf Authentication
  slug: qa-wolf-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: QA Wolf Domain Security
  slug: qa-wolf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: QA Wolf Trust Center
  slug: qa-wolf-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 1
skills:
- name: Trigger QA Wolf on deploy and gate the pipeline
  slug: qa-wolf-trigger-and-gate-ci
  url: https://artifacts.apis.io/qa-wolf/skills/qa-wolf-trigger-and-gate-ci.md
slug: qa-wolf
tags:
- Company
- Developer Tools
- Testing
- Test Automation
- QA
- CI/CD
- Playwright
website: https://www.qawolf.com/
---
