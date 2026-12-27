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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 72.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Momentic Agentic Access
  operation_count: 2
  slug: momentic-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://api.momentic.ai
  baseurl_source: declared
  description: The Analytics API from Momentic, for analytics.
  name: Momentic Analytics API
  slug: momentic-analytics-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/momentic/agentic-access/momentic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/momentic-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/momentic/rate-limits/momentic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/momentic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/momentic/plans/momentic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/momentic-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/momentic/rules/momentic-rules.yml
  title: ''
  type: Spectral
  url: rules/momentic-rules.yml
- group: design
  href: https://artifacts.apis.io/momentic/json-ld/momentic-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/momentic-context.jsonld
- group: design
  href: https://artifacts.apis.io/momentic/vocabulary/momentic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/momentic-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/momentic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/momentic/data-model/momentic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/momentic-data-model.yml
- group: build
  href: https://artifacts.apis.io/momentic/cli/momentic-cli.yml
  title: ''
  type: CLI
  url: cli/momentic-cli.yml
- group: operate
  href: https://artifacts.apis.io/momentic/changelog/momentic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/momentic-changelog.yml
- group: design
  href: https://artifacts.apis.io/momentic/conventions/momentic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/momentic-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://momentic.ai/security
- group: operate
  href: https://artifacts.apis.io/momentic/lifecycle/momentic-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/momentic-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/momentic/lifecycle/momentic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/momentic-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/momentic/errors/momentic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/momentic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/momentic/conformance/momentic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/momentic-conformance.yml
- group: other
  href: https://artifacts.apis.io/momentic/overlays/momentic-analytics-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/momentic-analytics-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/momentic/llms/momentic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/momentic-llms.txt
- group: other
  href: https://artifacts.apis.io/momentic/a2a/momentic-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/momentic-a2a.yml
- group: build
  href: https://artifacts.apis.io/momentic/mcp/momentic-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/momentic-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/momentic/mcp/momentic-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/momentic-mcp.yml
- group: auth
  href: https://artifacts.apis.io/momentic/well-known/momentic-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/momentic-security.txt
- group: agent
  href: https://artifacts.apis.io/momentic/well-known/momentic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/momentic-well-known.yml
- group: other
  href: https://artifacts.apis.io/momentic/hosts/momentic-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/momentic-hosts.yml
- group: build
  href: https://artifacts.apis.io/momentic/integrations/momentic-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/momentic-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/momentic/vendors/momentic-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/momentic-vendors.yml
- group: build
  href: https://artifacts.apis.io/momentic/packages/momentic-packages.yml
  title: ''
  type: SDKs
  url: packages/momentic-packages.yml
- group: build
  href: https://artifacts.apis.io/momentic/packages/momentic-packages.yml
  title: ''
  type: Packages
  url: packages/momentic-packages.yml
- group: auth
  href: https://artifacts.apis.io/momentic/authentication/momentic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/momentic-authentication.yml
- group: auth
  href: https://artifacts.apis.io/momentic/security/momentic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/momentic-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/momentic/security/momentic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/momentic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/momentic/security/momentic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/momentic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://momentic.ai
- group: docs
  title: ''
  type: Documentation
  url: https://momentic.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://momentic.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://momentic.ai/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://momentic.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://momentic.ai/docs/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://momentic.ai/docs/mo/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://momentic.ai/docs/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/momentic-ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.momentic.ai/
- group: auth
  title: ''
  type: Security
  url: https://momentic.ai/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://momentic.ai/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://momentic.ai/privacy
created: '2026-12-22'
description: Momentic provides an AI‑powered testing platform for web, iOS, Android, and macOS applications. Engineers can author, run, and maintain automated tests using a visual editor, code‑first approach, or AI‑generated test scripts. The platform supports mobile device testing, real‑device clouds, regression testing, PR testing, accessibility audits, and integrates with CI/CD pipelines. Momentic serves enterprises and developers, offering pricing plans, enterprise features, and a developer portal for API access and SDKs.
image: https://momentic.ai/images/og/home.png
json_schemas:
- name: ExternalRunGroupsResponse
  property_count: 2
  slug: momentic-external-run-groups-response
- name: ExternalRunsResponse
  property_count: 2
  slug: momentic-external-runs-response
jsonld:
- class_count: 2
  name: Momentic Context
  property_count: 2
  slug: momentic-context
layout: provider
mcp_servers:
- description: Momentic publishes BOTH a hosted remote MCP endpoint (mcp.momentic.ai, OAuth via auth.momentic.ai) and local stdio servers installed through the `momentic` (web) and `momentic-mobile` (iOS/Android) CL
  name: Momentic MCP Server
  slug: momentic-mcp-yml
modified: '2026-12-24'
name: Momentic
nav: Providers
network: true
overview: 'Momentic publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Analytics API. Tagged areas include Artificial Intelligence, Testing, Automation, QA, and Mobile Testing.


  The Momentic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Momentic''s developer surface includes CLI, changelog, authentication, documentation, pricing, engineering blog, API reference, and 38 more developer resources.'
plans:
- name: Momentic Plans Pricing
  plan_count: 3
  slug: momentic-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: Momentic Rate Limits
  slug: momentic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Momentic API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: momentic-rules
score:
  band: exemplar
  composite: 69.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    base: 66.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.13
  coverage:
    artifact_dirs: 29
    catalog_earned: 76.8
    catalog_earned_first_party: 20.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 71.1
    developer_ergonomics: 69.2
    discoverability: 85.0
    operational_transparency: 69.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Momentic Authentication
  slug: momentic-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Momentic Domain Security
  slug: momentic-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Momentic Vulnerability Disclosure
  slug: momentic-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Momentic Trust Center
  slug: momentic-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: momentic-list-completed-runs
  slug: momentic-list-completed-runs
  url: https://artifacts.apis.io/momentic/skills/momentic-list-completed-runs.md
- name: momentic-list-run-groups
  slug: momentic-list-run-groups
  url: https://artifacts.apis.io/momentic/skills/momentic-list-run-groups.md
slug: momentic
tags:
- Artificial Intelligence
- Testing
- Automation
- QA
- Mobile Testing
- CI/CD
- Developers
- Platform
website: https://momentic.ai
---
