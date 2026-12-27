---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 240
  human_in_the_loop: 5
  name: Codebahn Agentic Access
  operation_count: 492
  slug: codebahn-net-agentic-access
  summary_line: 492 operations · 240 acting · 5 human-in-the-loop
api_count: 2
apis:
- baseURL: https://codebahn.net/api/v1
  baseurl_source: declared
  description: The activitypub API from Codebahn — 11 operation(s) for activitypub.
  name: Codebahn Activitypub API
  slug: codebahn-net-activitypub-api
- baseURL: https://codebahn.net/api/v1
  baseurl_source: declared
  description: The admin API from Codebahn — 32 operation(s) for admin.
  name: Codebahn Admin API
  slug: codebahn-net-admin-api
- baseURL: https://codebahn.net/api/v1
  baseurl_source: declared
  description: The issue API from Codebahn — 33 operation(s) for issue.
  name: Codebahn Issue API
  slug: codebahn-net-issue-api
- baseURL: https://codebahn.net/api/v1
  baseurl_source: declared
  description: The miscellaneous API from Codebahn — 13 operation(s) for miscellaneous.
  name: Codebahn Miscellaneous API
  slug: codebahn-net-miscellaneous-api
- baseURL: https://codebahn.net/api/v1
  baseurl_source: declared
  description: The notification API from Codebahn — 4 operation(s) for notification.
  name: Codebahn Notification API
  slug: codebahn-net-notification-api
- baseURL: https://codebahn.net/api/v1
  baseurl_source: declared
  description: The organization API from Codebahn — 42 operation(s) for organization.
  name: Codebahn Organization API
  slug: codebahn-net-organization-api
- baseURL: https://codebahn.net/api/v1
  baseurl_source: declared
  description: The package API from Codebahn — 5 operation(s) for package.
  name: Codebahn Package API
  slug: codebahn-net-package-api
- baseURL: https://codebahn.net/api/v1
  baseurl_source: declared
  description: The repository API from Codebahn — 118 operation(s) for repository.
  name: Codebahn Repository API
  slug: codebahn-net-repository-api
- baseURL: https://codebahn.net/api/v1
  baseurl_source: declared
  description: The settings API from Codebahn — 4 operation(s) for settings.
  name: Codebahn Settings API
  slug: codebahn-net-settings-api
- baseURL: https://codebahn.net/api/v1
  baseurl_source: declared
  description: The user API from Codebahn — 53 operation(s) for user.
  name: Codebahn User API
  slug: codebahn-net-user-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/codebahn-net/capabilities/codebahn-net-capability-edges.yml
  title: Codebahn Business Capability Map
  type: CapabilityMap
  url: capabilities/codebahn-net-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/codebahn-net/agentic-access/codebahn-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/codebahn-net-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/codebahn-net/rate-limits/codebahn-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/codebahn-net-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/codebahn-net/plans/codebahn-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codebahn-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/codebahn-net/rules/codebahn-net-rules.yml
  title: ''
  type: Spectral
  url: rules/codebahn-net-rules.yml
- group: design
  href: https://artifacts.apis.io/codebahn-net/vocabulary/codebahn-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/codebahn-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/codebahn-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/codebahn-net/data-model/codebahn-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/codebahn-net-data-model.yml
- group: build
  href: https://artifacts.apis.io/codebahn-net/cli/codebahn-net-cli.yml
  title: ''
  type: CLI
  url: cli/codebahn-net-cli.yml
- group: operate
  href: https://artifacts.apis.io/codebahn-net/changelog/codebahn-net-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/codebahn-net-changelog.yml
- group: design
  href: https://artifacts.apis.io/codebahn-net/conventions/codebahn-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/codebahn-net-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://codebahn.net/security/
- group: auth
  href: https://artifacts.apis.io/codebahn-net/scopes/codebahn-net-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/codebahn-net-scopes.yml
- group: design
  href: https://artifacts.apis.io/codebahn-net/lifecycle/codebahn-net-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/codebahn-net-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/codebahn-net/errors/codebahn-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/codebahn-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/codebahn-net/conformance/codebahn-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codebahn-net-conformance.yml
- group: other
  href: https://artifacts.apis.io/codebahn-net/overlays/codebahn-net-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/codebahn-net-rest-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/codebahn-net/llms/codebahn-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codebahn-net-llms.txt
- group: build
  href: https://artifacts.apis.io/codebahn-net/mcp/codebahn-net-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/codebahn-net-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/codebahn-net/mcp/codebahn-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/codebahn-net-mcp.yml
- group: auth
  href: https://artifacts.apis.io/codebahn-net/well-known/codebahn-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codebahn-net-security.txt
- group: agent
  href: https://artifacts.apis.io/codebahn-net/well-known/codebahn-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codebahn-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/codebahn-net/hosts/codebahn-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codebahn-net-hosts.yml
- group: build
  href: https://artifacts.apis.io/codebahn-net/integrations/codebahn-net-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/codebahn-net-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/codebahn-net/packages/codebahn-net-packages.yml
  title: ''
  type: SDKs
  url: packages/codebahn-net-packages.yml
- group: build
  href: https://artifacts.apis.io/codebahn-net/packages/codebahn-net-packages.yml
  title: ''
  type: Packages
  url: packages/codebahn-net-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://codebahn.net/security/
- group: auth
  href: https://artifacts.apis.io/codebahn-net/authentication/codebahn-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codebahn-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/codebahn-net/security/codebahn-net-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/codebahn-net-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/codebahn-net/security/codebahn-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/codebahn-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/codebahn-net/security/codebahn-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codebahn-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codebahn.net/
- group: docs
  title: ''
  type: Documentation
  url: https://codebahn.net/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://codebahn.net/api/swagger
- group: start
  title: ''
  type: GettingStarted
  url: https://codebahn.net/docs/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://codebahn.net/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://codebahn.net/docs/changelog/
- group: commercial
  title: ''
  type: Pricing
  url: https://codebahn.net/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codebahn.net/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codebahn.net/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.codebahn.net/
- group: company
  title: ''
  type: Newsroom
  url: https://codebahn.net/press/
- group: company
  title: ''
  type: About
  url: https://codebahn.net/about/
- group: start
  title: ''
  type: SignUp
  url: https://codebahn.net/user/sign_up
- group: agent
  title: ''
  type: LLMsTxt
  url: https://codebahn.net/llms.txt
- group: commercial
  href: https://artifacts.apis.io/codebahn-net/terms/codebahn-net-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/codebahn-net-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/codebahn-net/privacy/codebahn-net-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codebahn-net-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/codebahn-net/compliance/codebahn-net-compliance.yml
  title: ''
  type: Attestations
  url: compliance/codebahn-net-compliance.yml
- group: other
  href: https://artifacts.apis.io/codebahn-net/eligibility/codebahn-net-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/codebahn-net-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/codebahn-net/ai-preferences/codebahn-net-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/codebahn-net-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/codebahn-net/data-license/codebahn-net-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/codebahn-net-data-license.yml
created: '2026-11-04'
description: Codebahn is a private, fast GitHub alternative offering managed Git hosting and CI for developers and teams, built on the open-source Forgejo forge. It is operated by Hackerman AB (Gothenburg, Sweden; Org. nr 559079-1918), runs on EU-only infrastructure with EU-incorporated sub-processors, and states that customer code is not scanned, used for AI training or tracked. It exposes the Forgejo-compatible REST API (Swagger at codebahn.net/api/swagger), webhooks, a container registry, a CLI and an MCP server; paid plans start at EUR 9/month with no free tier.
image: https://codebahn.net/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at codebahn.net over streamable HTTP requiring OAuth; 15 tools listed.
  name: Codebahn MCP server
  slug: codebahn
modified: '2026-11-04'
name: Codebahn
nav: Providers
network: true
overview: 'Codebahn publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Activitypub API, Admin API, Issue API, and 7 more. Tagged areas include Company, Git Hosting, Version Control, Continuous Integration, and Forgejo.


  The Codebahn catalog on APIs.io includes 1 Spectral governance ruleset.


  Codebahn''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 44 more developer resources.'
plans:
- name: Codebahn Plans Pricing
  plan_count: 5
  slug: codebahn-net-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 4
  name: Codebahn Rate Limits
  slug: codebahn-net-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Codebahn API Rules
  rule_count: 34
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 10
  slug: codebahn-net-rules
scopes:
- name: Codebahn Scopes
  scope_count: 3
  slug: codebahn-net-scopes
  summary_line: 3 scopes
score:
  band: exemplar
  composite: 70.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.95
      facet: regulatory
      mean: 15.1
      score: 48.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 64.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.93
  coverage:
    artifact_dirs: 37
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 35.6
    contract_quality: 48.6
    developer_ergonomics: 59.9
    discoverability: 86.7
    operational_transparency: 66.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 70.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 48.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Codebahn Authentication
  slug: codebahn-net-authentication
  summary_line: apiKey/http · 5 schemes
- kind: domain-security
  name: Codebahn Domain Security
  slug: codebahn-net-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Codebahn Vulnerability Disclosure
  slug: codebahn-net-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Codebahn Trust Center
  slug: codebahn-net-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 4
skills:
- name: open-a-pull-request
  slug: codebahn-net-open-a-pull-request
  url: https://artifacts.apis.io/codebahn-net/skills/codebahn-net-open-a-pull-request.md
- name: publish-a-release
  slug: codebahn-net-publish-a-release
  url: https://artifacts.apis.io/codebahn-net/skills/codebahn-net-publish-a-release.md
- name: run-ci-workflow
  slug: codebahn-net-run-ci-workflow
  url: https://artifacts.apis.io/codebahn-net/skills/codebahn-net-run-ci-workflow.md
- name: triage-an-issue
  slug: codebahn-net-triage-an-issue
  url: https://artifacts.apis.io/codebahn-net/skills/codebahn-net-triage-an-issue.md
slug: codebahn-net
tags:
- Company
- Git Hosting
- Version Control
- Continuous Integration
- Forgejo
- Developer Tools
- EU-hosted
- Data Sovereignty
- MCP
website: https://codebahn.net/
---
