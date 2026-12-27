---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 25.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic access to trigger AI-driven incident investigations, poll investigation status and results, and read/update hierarchical team configuration. Authenticated with team or admin bearer tokens
  name: IncidentFox REST API
  slug: incidentfox-rest-api
artifact_total: 9
asyncapis:
- description: ''
  name: Brownie Webhooks
  slug: brownie-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.incidentfox.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.incidentfox.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.incidentfox.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.incidentfox.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.incidentfox.ai/quickstart
- group: start
  title: ''
  type: Quickstart
  url: https://docs.incidentfox.ai/quickstart
- group: operate
  title: ''
  type: Support
  url: mailto:support@incidentfox.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/incidentfox
- group: commercial
  title: ''
  type: TermsOfService
  url: https://incidentfox.ai/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://incidentfox.ai/privacy.html
- group: start
  title: ''
  type: SignUp
  url: https://slack.incidentfox.ai/slack/install
- group: agent
  href: https://artifacts.apis.io/brownie/llms/brownie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brownie-llms.txt
- group: auth
  href: https://artifacts.apis.io/brownie/authentication/brownie-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brownie-authentication.yml
- group: design
  href: https://artifacts.apis.io/brownie/conventions/brownie-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brownie-conventions.yml
- group: design
  href: https://artifacts.apis.io/brownie/errors/brownie-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/brownie-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/brownie/rate-limits/brownie-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brownie-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/brownie/lifecycle/brownie-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brownie-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/brownie/mcp/brownie-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/brownie-mcp.yml
- group: design
  href: https://artifacts.apis.io/brownie/data-model/brownie-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brownie-data-model.yml
- group: build
  href: https://artifacts.apis.io/brownie/packages/brownie-packages.yml
  title: ''
  type: Packages
  url: packages/brownie-packages.yml
- group: design
  href: https://artifacts.apis.io/brownie/asyncapi/brownie-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/brownie-webhooks.yml
- group: design
  href: https://artifacts.apis.io/brownie/conformance/brownie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brownie-conformance.yml
- group: auth
  href: https://artifacts.apis.io/brownie/security/brownie-trust-center.yml
  title: ''
  type: Compliance
  url: security/brownie-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/brownie/security/brownie-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/brownie-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/brownie/security/brownie-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/brownie-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://incidentfox.ai/vulnerability.html
- group: auth
  href: https://artifacts.apis.io/brownie/security/brownie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brownie-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/brownie/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/brownie/terms/brownie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brownie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brownie/eligibility/brownie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brownie-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brownie/ai-preferences/brownie-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brownie-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brownie/data-license/brownie-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brownie-data-license.yml
created: '2026-07-17'
description: IncidentFox (the company was surfaced in the API Evangelist network under its Y Combinator portfolio codename "Brownie") is an open-source, AI-powered SRE platform that automates production incident investigation and response. Its multi-agent system triages alerts, queries logs, metrics, traces and deployment history across 300+ integrations (Kubernetes, AWS, Datadog, Grafana, Prometheus, Sentry, Coralogix, and more), correlates signals, finds root causes, and proposes remediation - operating primarily from Slack, Microsoft Teams, or Google Chat with human approval gates on all write actions. IncidentFox exposes a REST API (base https://api.incidentfox.ai/api/v1) for triggering investigations, polling status, and managing hierarchical team configuration, authenticated with team/admin bearer tokens or OIDC/SSO. It ships as Apache-2.0 open source (with a Business Source License security layer) or as managed SaaS with self-hosted and on-premises options.
image: https://incidentfox.ai/public/logo.png
layout: provider
modified: '2026-07-18'
name: IncidentFox (Brownie)
nav: Providers
network: true
overview: 'IncidentFox (Brownie) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Incident Response, SRE, AIOps, and Observability.


  The IncidentFox (Brownie) catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  IncidentFox (Brownie)''s developer surface includes documentation, API reference, getting-started guide, quickstart, support, signup flow, authentication, and 25 more developer resources.'
random_paper: 38
rate_limits:
- limit_count: 3
  name: IncidentFox (Brownie) Rate Limits
  slug: brownie-rate-limits
score:
  band: developing
  composite: 48.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.39
      facet: regulatory
      mean: 15.1
      score: 31.0
      weight: 0.15
    base: 45.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.32
  coverage:
    artifact_dirs: 24
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 45.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 48.3
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brownie/brownie-2026-07-25T203958.png
security:
- kind: authentication
  name: IncidentFox (Brownie) Authentication
  slug: brownie-authentication
  summary_line: http/openIdConnect · 3 schemes
- kind: domain-security
  name: IncidentFox (Brownie) Domain Security
  slug: brownie-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: IncidentFox (Brownie) Vulnerability Disclosure
  slug: brownie-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: IncidentFox (Brownie) Trust Center
  slug: brownie-trust-center
  summary_line: SOC 2 Type II, GDPR
skill_count: 2
skills:
- name: Read and update IncidentFox team configuration
  slug: brownie-manage-team-config
  url: https://artifacts.apis.io/brownie/skills/brownie-manage-team-config.md
- name: Run an incident investigation and retrieve the result
  slug: brownie-run-investigation
  url: https://artifacts.apis.io/brownie/skills/brownie-run-investigation.md
slug: brownie
tags:
- Company
- Incident Response
- SRE
- AIOps
- Observability
- DevOps
- Artificial Intelligence
- Developer Tools
- Automation
- Open Source
- Incident Management
website: https://www.incidentfox.ai/
---
