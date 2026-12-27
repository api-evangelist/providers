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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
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
    openapi_examples: partial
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
- baseURL: https://community.tracebit.com
  baseurl_source: declared
  description: The Alerts API from Tracebit — 2 operation(s) for alerts.
  name: Tracebit Alerts API
  phrasing_intents:
  - id: ListAlerts
    intent: List alert notifications
    question: Which alert notifications have been raised in Tracebit?
  - id: GetAlertLogs
    intent: Get the logs for an alert
    question: What happened in the logs for a specific alert?
  phrasing_ops: 2
  slug: tracebit-alerts-api
- baseURL: https://community.tracebit.com
  baseurl_source: declared
  description: The Canary Credentials API from Tracebit — 2 operation(s) for canary credentials.
  name: Tracebit Canary Credentials API
  phrasing_intents:
  - id: IssueCredentials
    intent: Issue canary credentials
    question: How do I issue AWS or SSH credentials for a canary?
  - id: ConfirmCredentials
    intent: Confirm canary credentials were deployed
    question: How do I confirm a canary credential was deployed?
  phrasing_ops: 2
  slug: tracebit-canary-credentials-api
artifact_total: 14
collections:
- collection_type: open
  name: Tracebit Alerts API
  slug: open-tracebit-alerts-api
- collection_type: open
  name: Tracebit Alerts Canary Credentials API
  slug: open-tracebit-canary-credentials-api
common:
- group: commercial
  href: https://artifacts.apis.io/tracebit/plans/tracebit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tracebit-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/tracebit/capabilities/tracebit-capability-edges.yml
  title: Tracebit Business Capability Map
  type: CapabilityMap
  url: capabilities/tracebit-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://tracebit.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://community.tracebit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://community.tracebit.com/api-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://community.tracebit.com/api-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/tracebit-com/tracebit-community-cli#getting-started
- group: operate
  title: ''
  type: Support
  url: https://tracebit.com/contact
- group: company
  title: ''
  type: Blog
  url: https://tracebit.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tracebit-com
- group: commercial
  title: ''
  type: Pricing
  url: https://tracebit.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://community.tracebit.com/join
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tracebit.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tracebit.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tracebit.com/
- group: auth
  href: https://artifacts.apis.io/tracebit/security/tracebit-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tracebit-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tracebit/security/tracebit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tracebit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tracebit/authentication/tracebit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tracebit-authentication.yml
- group: design
  href: https://artifacts.apis.io/tracebit/conventions/tracebit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tracebit-conventions.yml
- group: design
  href: https://artifacts.apis.io/tracebit/errors/tracebit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tracebit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tracebit/conformance/tracebit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tracebit-conformance.yml
- group: design
  href: https://artifacts.apis.io/tracebit/lifecycle/tracebit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tracebit-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/tracebit/changelog/tracebit-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tracebit-changelog.yml
- group: build
  href: https://artifacts.apis.io/tracebit/cli/tracebit-cli.yml
  title: ''
  type: CLI
  url: cli/tracebit-cli.yml
- group: build
  href: https://artifacts.apis.io/tracebit/packages/tracebit-packages.yml
  title: ''
  type: Packages
  url: packages/tracebit-packages.yml
- group: agent
  href: https://artifacts.apis.io/tracebit/well-known/tracebit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tracebit-well-known.yml
- group: design
  href: https://artifacts.apis.io/tracebit/data-model/tracebit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tracebit-data-model.yml
- group: other
  href: https://artifacts.apis.io/tracebit/overlays/tracebit-community-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tracebit-community-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tracebit/mcp/tracebit-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tracebit-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tracebit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/tracebit/llms/tracebit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tracebit-llms.txt
- group: commercial
  href: https://artifacts.apis.io/tracebit/terms/tracebit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tracebit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tracebit/privacy/tracebit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tracebit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tracebit/compliance/tracebit-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tracebit-compliance.yml
- group: other
  href: https://artifacts.apis.io/tracebit/eligibility/tracebit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tracebit-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tracebit-com/tracebit-canary-honeytokens-skill
created: '2026-07-17'
description: Tracebit is a security-canary (deception) platform backed by Accel. It deploys realistic decoy credentials, secrets, and identities — canaries — across AWS, Azure, Google Cloud, Okta, Kubernetes, CI/CD pipelines, and workstations, and raises high-fidelity alerts the moment an attacker touches one during lateral movement or credential access. The free Community Edition exposes a public REST API (OpenAPI 3.1) for issuing and confirming canary credentials and reading alerts and their logs, alongside an open-source CLI, a GitHub Action, and a provider-published Agent Skill.
finops:
- has_sources: true
  method: derived
  name: Tracebit Finops
  primary_unit: subscription
  service_category: ''
  slug: tracebit-finops
  template: false
image: https://cdn.prod.website-files.com/663e4960fd682070c6a1bfdc/6a16ecb79f26e0be2459ffbd_tracebit-opengraph-home.jpg
layout: provider
modified: '2026-07-21'
name: Tracebit
nav: Providers
network: true
overview: 'Tracebit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Alerts API and Canary Credentials API. Tagged areas include Company, Cloud Saas, Security, Deception, and Canary Tokens.


  The Tracebit catalog on APIs.io includes 1 Spectral governance ruleset.


  Tracebit''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 29 more developer resources.'
plans:
- name: Tracebit Plans Pricing
  plan_count: 3
  slug: tracebit-plans-pricing
- name: Tracebit Price Estimates
  plan_count: 0
  slug: tracebit-price-estimates
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Tracebit API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 2
  slug: tracebit-rules
score:
  band: strong
  composite: 58.2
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
    base: 57.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.18
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 64.4
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 58.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/tracebit/tracebit-2026-08-17T082426.png
security:
- kind: authentication
  name: Tracebit Authentication
  slug: tracebit-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tracebit Domain Security
  slug: tracebit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tracebit Trust Center
  slug: tracebit-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: tracebit-canaries
  slug: tracebit-canary-honeytokens-skill
  url: https://artifacts.apis.io/tracebit/skills/tracebit-canary-honeytokens-skill.md
- name: Deploy Tracebit canary credentials
  slug: tracebit-deploy-canary-credentials
  url: https://artifacts.apis.io/tracebit/skills/tracebit-deploy-canary-credentials.md
- name: Monitor Tracebit canary alerts
  slug: tracebit-monitor-canary-alerts
  url: https://artifacts.apis.io/tracebit/skills/tracebit-monitor-canary-alerts.md
slug: tracebit
tags:
- Company
- Cloud Saas
- Security
- Deception
- Canary Tokens
- Threat Detection
- Cloud Security
- Incident Response
website: https://tracebit.com/
---
