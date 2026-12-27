---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 28.7
  scored_at: '2026-12-26'
api_count: 5
apis:
- baseURL: https://app.pixee.ai/api/v1
  baseurl_source: declared
  description: The Findings API from Pixee — 2 operation(s) for findings.
  name: Pixee Findings API
  phrasing_intents:
  - id: listRepositoryFindings
    intent: List triaged findings for a repository
    question: Which findings have been triaged for a repository?
  - id: getFinding
    intent: Get a finding's details and triage
    question: What is the triage classification of a specific finding?
  phrasing_ops: 2
  slug: pixee-ai-findings-api
- baseURL: https://app.pixee.ai/api/v1
  baseurl_source: declared
  description: The Fixes API from Pixee — 2 operation(s) for fixes.
  name: Pixee Fixes API
  phrasing_intents:
  - id: listRepositoryFixes
    intent: List fix results for a repository
    question: Which fixes have been applied to a repository?
  - id: getFix
    intent: Get a fix's diff and rationale
    question: What does a particular fix change and why?
  phrasing_ops: 2
  slug: pixee-ai-fixes-api
- baseURL: https://app.pixee.ai/api/v1
  baseurl_source: declared
  description: The Repositories API from Pixee — 2 operation(s) for repositories.
  name: Pixee Repositories API
  phrasing_intents:
  - id: listRepositories
    intent: List connected repositories
    question: Which repositories are connected to my organization?
  - id: getRepository
    intent: Get a repository's configuration
    question: What settings and status does one repository have?
  - id: updateRepository
    intent: Update a repository's settings
    question: How do I change the settings of a connected repository?
  phrasing_ops: 3
  slug: pixee-ai-repositories-api
- baseURL: https://app.pixee.ai/api/v1
  baseurl_source: declared
  description: The Scans API from Pixee — 1 operation(s) for scans.
  name: Pixee Scans API
  phrasing_intents:
  - id: listRepositoryScans
    intent: List a repository's scan history
    question: What has been scanned on a repository over time?
  - id: triggerScan
    intent: Trigger a new scan on a repository
    question: How do I kick off a fresh scan of a repository?
  phrasing_ops: 2
  slug: pixee-ai-scans-api
- baseURL: https://app.pixee.ai/api/v1
  baseurl_source: declared
  description: The Webhooks API from Pixee — 2 operation(s) for webhooks.
  name: Pixee Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List registered webhooks
    question: Which webhook endpoints have I registered?
  - id: registerWebhook
    intent: Register a webhook endpoint
    question: How do I get vulnerability alerts sent to my own endpoint?
  - id: deleteWebhook
    intent: Remove a webhook
    question: How do I stop sending vulnerability alerts to an endpoint?
  phrasing_ops: 3
  slug: pixee-ai-webhooks-api
artifact_total: 27
asyncapis:
- description: Pixee webhooks deliver real-time HTTP POST notifications when remediation events occur. This AsyncAPI document is a faithful reconstruction of the event types and payload schemas documented at https:/
  name: Pixee Webhooks
  slug: pixee-ai-webhooks-asyncapi
collections:
- collection_type: open
  name: Pixee REST Findings API
  slug: open-pixee-ai-findings-api
- collection_type: open
  name: Pixee REST Findings Fixes API
  slug: open-pixee-ai-fixes-api
- collection_type: open
  name: Pixee REST Findings Repositories API
  slug: open-pixee-ai-repositories-api
- collection_type: open
  name: Pixee REST Findings Scans API
  slug: open-pixee-ai-scans-api
- collection_type: open
  name: Pixee REST Findings Webhooks API
  slug: open-pixee-ai-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/pixee-ai/plans/pixee-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pixee-ai-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.pixee.ai/rss.xml
- group: agent
  href: https://artifacts.apis.io/pixee-ai/mcp/pixee-ai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/pixee-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/pixee-ai/overlays/pixee-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pixee-ai-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.pixee.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.pixee.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pixee.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pixee.ai/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pixee.ai/getting-started/first-fix
- group: company
  title: ''
  type: Blog
  url: https://www.pixee.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pixee.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.pixee.ai/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pixee
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pixee.ai/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pixee.ai/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/pixee-ai/llms/pixee-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pixee-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/pixee-ai/packages/pixee-ai-packages.yml
  title: ''
  type: Packages
  url: packages/pixee-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/pixee-ai/packages/pixee-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/pixee-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/pixee-ai/cli/pixee-ai-cli.yml
  title: ''
  type: CLI
  url: cli/pixee-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/pixee-ai/changelog/pixee-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pixee-ai-changelog.yml
- group: agent
  href: https://artifacts.apis.io/pixee-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/pixee-ai/well-known/pixee-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pixee-ai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/pixee-ai/security/pixee-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pixee-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pixee-ai/security/pixee-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pixee-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pixee-ai/security/pixee-ai-trust-center.yml
  title: ''
  type: Compliance
  url: security/pixee-ai-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/pixee-ai/terms/pixee-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pixee-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pixee-ai/compliance/pixee-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pixee-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/pixee-ai/eligibility/pixee-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pixee-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/pixee-ai/data-license/pixee-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pixee-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pixee/pixee-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pixee/compaction-laundering
created: '2026-07-17'
description: Pixee is an agentic security engineering (AppSec) platform — "your automated product security engineer." It ingests findings from SAST, SCA, and IaC scanners as SARIF, runs a three-tier triage engine that classifies each vulnerability with auditable, timestamped evidence, and delivers remediations as native pull requests across GitHub, GitLab, Azure DevOps, and Bitbucket using deterministic codemods plus quality-evaluated AI fixes. Pixee exposes a HAL-based REST API (organization-scoped bearer tokens), documented webhooks, a first-party CLI with bundled agent skills, and the open-source Codemodder framework (Java and Python). It is backed by Wing Venture Capital.
finops:
- has_sources: true
  method: derived
  name: Pixee Finops
  primary_unit: ''
  service_category: ''
  slug: pixee-ai-finops
  template: true
image: https://cdn.prod.website-files.com/696822cb241ff5e67581075b/69b1a742e6436bad27408920_pixee%20agentic%20appsec%20image.png
layout: provider
modified: '2026-10-06'
name: Pixee
nav: Providers
network: true
overview: 'Pixee is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Findings API, Fixes API, Repositories API, and 2 more. Tagged areas include Company, Security, Application Security, AppSec, and Vulnerability-Remediation.


  The Pixee catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Pixee''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, CLI, and 24 more developer resources.'
plans:
- name: Pixee Plans Pricing
  plan_count: 1
  slug: pixee-ai-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Pixee API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: pixee-ai-rules
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.33
  coverage:
    artifact_dirs: 36
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 64.9
    contract_governance: 18.2
    contract_quality: 22.3
    developer_ergonomics: 74.4
    discoverability: 78.6
    operational_transparency: 26.2
  previous_composite: 47.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pixee-ai/pixee-ai-2026-08-17T081243.png
security:
- kind: authentication
  name: Pixee Authentication
  slug: pixee-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pixee Domain Security
  slug: pixee-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Pixee Trust Center
  slug: pixee-ai-trust-center
  summary_line: SOC 2, ISO 27001, CSA STAR
skill_count: 10
skills:
- name: pixee-analysis
  slug: pixee-analysis
- name: pixee-api
  slug: pixee-api
- name: pixee-auth
  slug: pixee-auth
- name: pixee-finding
  slug: pixee-finding
- name: pixee-integration
  slug: pixee-integration
- name: pixee-preferences
  slug: pixee-preferences
- name: pixee-repo
  slug: pixee-repo
- name: pixee-scan
  slug: pixee-scan
- name: pixee-shared
  slug: pixee-shared
- name: pixee-workflow
  slug: pixee-workflow
slug: pixee-ai
tags:
- Company
- Security
- Application Security
- AppSec
- Vulnerability-Remediation
- Static Analysis
- SARIF
- Code Security
- Artificial Intelligence
- Developer Tools
website: https://www.pixee.ai/
---
