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
    agent_skills: verified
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 0
  name: capawesome-io Agentic Access
  operation_count: 76
  slug: capawesome-io-agentic-access
  summary_line: 76 operations · 41 acting
api_count: 1
apis:
- baseURL: https://api.cloud.capawesome.io
  baseurl_source: declared
  description: The App Build Shares API from capawesome-io — 1 operation(s) for app build shares.
  name: capawesome-io App Build Shares API
  phrasing_intents:
  - id: getV1AppBuildSharesByShareId
    intent: Get a public app build share
    question: How do I fetch the public app build share a user shared with me?
  phrasing_ops: 1
  slug: capawesome-io-app-build-shares-api
- baseURL: https://api.cloud.capawesome.io
  baseurl_source: declared
  description: The Apps API from capawesome-io — 38 operation(s) for apps.
  name: capawesome-io Apps API
  phrasing_intents:
  - id: postV1AppsByAppIdAutomations
    intent: Create an app automation
    question: How do I set up a new build automation for an app?
  - id: getV1AppsByAppIdAutomations
    intent: List an app's automations
    question: Which build automations are set up for my app?
  - id: getV1AppsByAppIdAutomationsByAutomationId
    intent: Get an app automation
    question: What trigger and destination does a specific app automation use?
  - id: patchV1AppsByAppIdAutomationsByAutomationId
    intent: Update an app automation
    question: Can I change the trigger pattern of an existing app automation?
  - id: deleteV1AppsByAppIdAutomationsByAutomationId
    intent: Delete an app automation
    question: How do I remove a build automation from an app?
  - id: getV1AppsByAppIdBuildSourcesByBuildSourceIdDownload
    intent: Download an app build source
    question: How do I download the source code used to build an app?
  - id: postV1AppsByAppIdBuildSources
    intent: Create an app build source
    question: How do I upload a new build source for an app?
  - id: getV1AppsByAppIdBuildsByBuildIdArtifactsByArtifactIdDownload
    intent: Download an app build artifact
    question: How do I download a specific artifact from an app build?
  phrasing_ops: 72
  slug: capawesome-io-apps-api
- baseURL: https://api.cloud.capawesome.io
  baseurl_source: declared
  description: The Jobs API from capawesome-io — 3 operation(s) for jobs.
  name: capawesome-io Jobs API
  phrasing_intents:
  - id: getV1JobsByJobIdLogs
    intent: Get a job's logs
    question: How do I see the logs for a job that failed?
  - id: getV1Jobs
    intent: List jobs in an organization
    question: Which jobs have run in my organization?
  - id: getV1JobsByJobId
    intent: Get a job
    question: What is the status of a specific job?
  phrasing_ops: 3
  slug: capawesome-io-jobs-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/capawesome-io/capabilities/capawesome-io-capability-edges.yml
  title: capawesome-io Business Capability Map
  type: CapabilityMap
  url: capabilities/capawesome-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/capawesome-io/mcp/capawesome-io-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/capawesome-io-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/capawesome-io/agentic-access/capawesome-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/capawesome-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/capawesome-io/plans/capawesome-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/capawesome-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/capawesome-io/rules/capawesome-io-rules.yml
  title: ''
  type: Spectral
  url: rules/capawesome-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/capawesome-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/capawesome-io/cli/capawesome-io-cli.yml
  title: ''
  type: CLI
  url: cli/capawesome-io-cli.yml
- group: design
  href: https://artifacts.apis.io/capawesome-io/conventions/capawesome-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/capawesome-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://capawesome.io/security/
- group: auth
  href: https://artifacts.apis.io/capawesome-io/authentication/capawesome-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/capawesome-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/capawesome-io/lifecycle/capawesome-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/capawesome-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/capawesome-io/conformance/capawesome-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/capawesome-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/capawesome-io/llms/capawesome-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/capawesome-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/capawesome-io/well-known/capawesome-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/capawesome-io-security.txt
- group: auth
  href: https://artifacts.apis.io/capawesome-io/well-known/capawesome-io-console-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/capawesome-io-console-security.txt
- group: auth
  href: https://artifacts.apis.io/capawesome-io/well-known/capawesome-io-cloud-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/capawesome-io-cloud-security.txt
- group: auth
  href: https://artifacts.apis.io/capawesome-io/well-known/capawesome-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/capawesome-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/capawesome-io/well-known/capawesome-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/capawesome-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/capawesome-io/hosts/capawesome-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/capawesome-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/capawesome-io/vendors/capawesome-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/capawesome-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/capawesome-io/packages/capawesome-io-packages.yml
  title: ''
  type: Packages
  url: packages/capawesome-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.capawesome.io/
- group: auth
  title: ''
  type: Security
  url: https://capawesome.io/security/
- group: build
  title: ''
  type: SDKs
  url: https://capawesome.io/sdks/
- group: operate
  title: ''
  type: ChangeLog
  url: https://capawesome.io/docs/cloud/app-store-publishing/release-notes/
- group: docs
  title: ''
  type: APIReference
  url: https://capawesome.io/docs/cloud/automations/reference/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.cloud.capawesome.io`
- group: auth
  href: https://artifacts.apis.io/capawesome-io/security/capawesome-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/capawesome-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/capawesome-io/security/capawesome-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/capawesome-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/capawesome-io/security/capawesome-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capawesome-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://capawesome.io/
- group: docs
  title: ''
  type: Documentation
  url: https://capawesome.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://capawesome.io/docs/
- group: operate
  title: ''
  type: Support
  url: https://capawesome.io/contact/
- group: company
  title: ''
  type: Blog
  url: https://capawesome.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/capawesome-team
- group: commercial
  title: ''
  type: Pricing
  url: https://capawesome.io/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://capawesome.io/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://capawesome.io/legal/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/capawesome-io/terms/capawesome-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/capawesome-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/capawesome-io/privacy/capawesome-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/capawesome-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/capawesome-io/compliance/capawesome-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/capawesome-io-compliance.yml
- group: other
  href: https://artifacts.apis.io/capawesome-io/eligibility/capawesome-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/capawesome-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/capawesome-io/ai-preferences/capawesome-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/capawesome-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/capawesome-io/data-license/capawesome-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/capawesome-io-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/capawesome-team/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/capawesome-team/capacitor-firebase
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/capawesome-team/capacitor-plugins
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://capawesome.io/.well-known/agent-skills/index.json
created: '2026-10-29'
description: Capawesome offers a mobile app platform for Capacitor, Ionic, and Cordova, delivering cloud CI/CD, OTA live updates, app store publishing, and nearly 200 native plugins. It is the officially recommended migration partner for Ionic Appflow and the Ionic Enterprise SDKs, providing a comprehensive DevOps solution for modern mobile teams with cloud builds, instant updates, automated store submissions, and a rich plugin ecosystem across iOS and Android.
finops:
- has_sources: true
  method: derived
  name: capawesome-io Finops
  primary_unit: subscription
  service_category: ''
  slug: capawesome-io-finops
  template: false
image: https://capawesome.io/assets/images/logo.webp
layout: provider
modified: '2026-10-29'
name: capawesome-io
nav: Providers
network: true
overview: 'capawesome-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: App Build Shares API, Apps API, and Jobs API. Tagged areas include Mobile, DevOps, CI/CD, OTA, and Capacitor.


  The capawesome-io catalog on APIs.io includes 1 Spectral governance ruleset.


  capawesome-io''s developer surface includes CLI, authentication, changelog, API reference, documentation, getting-started guide, support, and 42 more developer resources.'
plans:
- name: capawesome-io Plans Pricing
  plan_count: 4
  slug: capawesome-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: capawesome-io Rate Limits
  slug: capawesome-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: capawesome-io API Rules
  rule_count: 10
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 2
  slug: capawesome-io-rules
score:
  band: strong
  composite: 64.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.5
  coverage:
    artifact_dirs: 42
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 53.0
    developer_ergonomics: 73.7
    discoverability: 85.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/capawesome-io/capawesome-io-2026-11-03T123200.png
security:
- kind: authentication
  name: capawesome-io Authentication
  slug: capawesome-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: capawesome-io Domain Security
  slug: capawesome-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: capawesome-io Vulnerability Disclosure
  slug: capawesome-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: capawesome-io Trust Center
  slug: capawesome-io-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 1
skills:
- name: create-app-automation
  slug: capawesome-io-create-app-automation
  url: https://artifacts.apis.io/capawesome-io/skills/capawesome-io-create-app-automation.md
slug: capawesome-io
tags:
- Mobile
- DevOps
- CI/CD
- OTA
- Capacitor
- Ionic
website: https://capawesome.io/
---
