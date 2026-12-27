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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
  score: 25.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Dashlane Agentic Access
  operation_count: 6
  slug: dashlane-agentic-access
  summary_line: 6 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.dashlane.com/public
  baseurl_source: declared
  description: The Teams API from Dashlane — 4 operation(s) for teams.
  name: Dashlane Teams API
  phrasing_intents:
  - id: teams-Members
    intent: List team members
    question: Who are the members of my team?
  - id: teams-MembersDeviceInformation
    intent: List team members' devices
    question: Which devices are activated by my team members?
  - id: teams-PasswordHealth
    intent: Get team password health
    question: How strong are my team's passwords?
  - id: teams-Status
    intent: Get team status
    question: Is my team active?
  phrasing_ops: 4
  slug: dashlane-teams-api
- baseURL: https://api.dashlane.com/public
  baseurl_source: declared
  conformant_ops: 1
  description: The Time API from Dashlane — 1 operation(s) for time.
  name: Dashlane Time API
  phrasing_intents:
  - id: GET-time-GetRemoteTime
    intent: Get the server time via GET
    question: What is the current time on the Dashlane servers?
  - id: time-GetRemoteTime
    intent: Get the server time via POST
    question: Is there a POST version of the server time call?
  phrasing_ops: 2
  slug: dashlane-time-api
artifact_total: 13
collections:
- collection_type: open
  name: Dashlane public API documentation Teams API
  slug: open-dashlane-teams-api
- collection_type: open
  name: Dashlane public API documentation Teams Time API
  slug: open-dashlane-time-api
common:
- group: commercial
  href: https://artifacts.apis.io/dashlane/plans/dashlane-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dashlane-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.dashlane.com/feed
- group: other
  href: https://artifacts.apis.io/dashlane/overlays/dashlane-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dashlane-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/dashlane/agentic-access/dashlane-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dashlane-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dashlane/authentication/dashlane-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dashlane-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dashlane/security/dashlane-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dashlane-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/dashlane?type=team
- group: auth
  href: https://artifacts.apis.io/dashlane/security/dashlane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dashlane-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/dashlane/well-known/dashlane-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dashlane-well-known.yml
- group: auth
  href: https://artifacts.apis.io/dashlane/well-known/dashlane-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dashlane-security.txt
- group: build
  href: https://artifacts.apis.io/dashlane/packages/dashlane-packages.yml
  title: ''
  type: Packages
  url: packages/dashlane-packages.yml
- group: build
  href: https://artifacts.apis.io/dashlane/packages/dashlane-packages.yml
  title: ''
  type: SDKs
  url: packages/dashlane-packages.yml
- group: build
  href: https://artifacts.apis.io/dashlane/cli/dashlane-cli.yml
  title: ''
  type: CLI
  url: cli/dashlane-cli.yml
- group: agent
  href: https://artifacts.apis.io/dashlane/mcp/dashlane-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/dashlane-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dashlane/llms/dashlane-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dashlane-llms.txt
- group: design
  href: https://artifacts.apis.io/dashlane/conformance/dashlane-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dashlane-conformance.yml
- group: design
  href: https://artifacts.apis.io/dashlane/errors/dashlane-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dashlane-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dashlane/lifecycle/dashlane-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dashlane-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dashlane.com
- group: design
  href: https://artifacts.apis.io/dashlane/conventions/dashlane-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dashlane-conventions.yml
- group: design
  href: https://artifacts.apis.io/dashlane/data-model/dashlane-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dashlane-data-model.yml
- group: agent
  href: https://artifacts.apis.io/dashlane/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cli.dashlane.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dashlane.github.io/public-api-documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://dashlane.github.io/public-api-documentation/
- group: start
  title: ''
  type: GettingStarted
  url: https://cli.dashlane.com/
- group: operate
  title: ''
  type: Support
  url: https://support.dashlane.com/
- group: company
  title: ''
  type: Blog
  url: https://www.dashlane.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Dashlane
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dashlane.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.dashlane.com/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dashlane.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dashlane.com/privacy
- group: company
  title: ''
  type: Website
  url: https://www.dashlane.com/
- group: commercial
  href: https://artifacts.apis.io/dashlane/terms/dashlane-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dashlane-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dashlane/privacy/dashlane-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dashlane-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dashlane/eligibility/dashlane-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dashlane-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dashlane/ai-preferences/dashlane-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dashlane-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dashlane/data-license/dashlane-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dashlane-data-license.yml
created: '2026-07-17'
description: Dashlane is a password manager and credential-security platform for individuals, families, and enterprises, protecting against credential reuse, phishing, and account takeover with zero-knowledge encryption, passkey support, and AI-powered phishing detection. For developers, Dashlane publishes a read-only Public API (OpenAPI 3.0) that returns real-time team data — member roles/status/usage metrics, activated devices, and password-health analytics (weak, reused, compromised credentials) — authenticated with a bearer DLP token. Dashlane also ships an open-source CLI (dcli), a GitHub Action for injecting vault secrets into CI/CD, SCIM provisioning, and SSO federation.
finops:
- has_sources: true
  method: derived
  name: Dashlane Finops
  primary_unit: ''
  service_category: ''
  slug: dashlane-finops
  template: true
image: https://www.dashlane.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Dashlane
nav: Providers
network: true
overview: 'Dashlane publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Teams API and Time API. Tagged areas include Company, Cybersecurity, Password Management, Identity, and Security.


  The Dashlane catalog on APIs.io includes 1 Spectral governance ruleset.


  Dashlane''s developer surface includes authentication, CLI, documentation, API reference, getting-started guide, support, engineering blog, and 32 more developer resources.'
plans:
- name: Dashlane Plans Pricing
  plan_count: 3
  slug: dashlane-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Dashlane API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: dashlane-rules
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.03
  coverage:
    artifact_dirs: 36
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 55.6
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 59.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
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
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dashlane/dashlane-2026-07-25T211226.png
security:
- kind: authentication
  name: Dashlane Authentication
  slug: dashlane-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Dashlane Domain Security
  slug: dashlane-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Dashlane Vulnerability Disclosure
  slug: dashlane-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 2
skills:
- name: List team members and their devices
  slug: dashlane-team-member-audit
  url: https://artifacts.apis.io/dashlane/skills/dashlane-team-member-audit.md
- name: Audit team password health
  slug: dashlane-team-password-health
  url: https://artifacts.apis.io/dashlane/skills/dashlane-team-password-health.md
slug: dashlane
tags:
- Company
- Cybersecurity
- Password Management
- Identity
- Security
- Credential Monitoring
- Secrets Management
website: https://www.dashlane.com/
---
