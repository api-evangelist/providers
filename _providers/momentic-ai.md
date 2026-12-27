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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 74.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Momentic Agentic Access
  operation_count: 2
  slug: momentic-ai-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Hosted MCP server at mcp.momentic.ai that connects MCP clients without shell access to Mo, protected by OAuth (metadata at /.well-known/oauth-protected-resource).
  name: Momentic Hosted MCP
  slug: hosted-mcp
- baseURL: https://api.momentic.ai
  baseurl_source: declared
  description: The Analytics API from Momentic, for analytics.
  name: Momentic Analytics API
  slug: momentic-ai-analytics-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/momentic-ai/agentic-access/momentic-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/momentic-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/momentic-ai/plans/momentic-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/momentic-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/momentic-ai/rules/momentic-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/momentic-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/momentic-ai/json-ld/momentic-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/momentic-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/momentic-ai/vocabulary/momentic-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/momentic-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/momentic-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/momentic-ai/data-model/momentic-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/momentic-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/momentic-ai/cli/momentic-ai-cli.yml
  title: ''
  type: CLI
  url: cli/momentic-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/momentic-ai/changelog/momentic-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/momentic-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/momentic-ai/conventions/momentic-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/momentic-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://momentic.ai/security
- group: auth
  href: https://artifacts.apis.io/momentic-ai/authentication/momentic-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/momentic-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/momentic-ai/errors/momentic-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/momentic-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/momentic-ai/conformance/momentic-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/momentic-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/momentic-ai/overlays/momentic-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/momentic-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/momentic-ai/llms/momentic-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/momentic-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/momentic-ai/a2a/momentic-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/momentic-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/momentic-ai/mcp/momentic-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/momentic-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/momentic-ai/mcp/momentic-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/momentic-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/momentic-ai/well-known/momentic-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/momentic-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/momentic-ai/well-known/momentic-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/momentic-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/momentic-ai/hosts/momentic-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/momentic-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/momentic-ai/vendors/momentic-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/momentic-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/momentic-ai/security/momentic-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/momentic-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/momentic-ai/security/momentic-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/momentic-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/momentic-ai/security/momentic-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/momentic-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://momentic.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://momentic.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://momentic.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://momentic.ai/docs/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://momentic.ai/docs/mo/quickstart
- group: company
  title: ''
  type: Blog
  url: https://momentic.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://momentic.ai/docs/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/momentic-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://momentic.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.momentic.ai/signup
- group: start
  title: ''
  type: Login
  url: https://app.momentic.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://momentic.ai/legal/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://momentic.ai/legal/privacy
- group: auth
  title: ''
  type: Security
  url: https://momentic.ai/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.momentic.ai/
- group: company
  title: ''
  type: About
  url: https://momentic.ai/about
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/momenticai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/momentic-ai/
created: '2026-12-24'
description: Momentic is an AI testing platform for web, iOS, Android and macOS desktop applications. Its agent, Mo, explores apps to find bugs and runs natural-language regression tests, with CI integrations such as GitHub Actions. Developers can pull finished test runs and run groups over a REST Analytics API using an API key, and Momentic publishes documentation, a changelog, a status page and a trust center for its agentic QA service.
image: https://momentic.ai/images/og/home.png
json_schemas:
- name: ExternalRunGroupsResponse
  property_count: 2
  slug: momentic-ai-external-run-groups-response
- name: ExternalRunsResponse
  property_count: 2
  slug: momentic-ai-external-runs-response
jsonld:
- class_count: 2
  name: Momentic Ai Context
  property_count: 2
  slug: momentic-ai-context
layout: provider
mcp_servers:
- description: 'Momentic publishes two MCP surfaces: a hosted remote server at https://mcp.momentic.ai (OAuth, for ChatGPT/Claude/Gemini/Replit and other remote clients) that runs Mo QA sessions plus three read-only '
  name: Momentic MCP servers
  slug: momentic-mcp-servers
modified: '2026-12-24'
name: Momentic
nav: Providers
network: true
overview: 'Momentic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Analytics API, and 1 more. Tagged areas include Company, Testing, QA, Artificial Intelligence, and Test Automation.


  The Momentic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Momentic''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 37 more developer resources.'
plans:
- name: Momentic Plans Pricing
  plan_count: 3
  slug: momentic-ai-plans-pricing
random_paper: 27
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
  slug: momentic-ai-rules
score:
  band: exemplar
  composite: 67.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    base: 64.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.52
  coverage:
    artifact_dirs: 26
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 71.1
    developer_ergonomics: 67.4
    discoverability: 85.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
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
  slug: momentic-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Momentic Domain Security
  slug: momentic-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Momentic Vulnerability Disclosure
  slug: momentic-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Momentic Trust Center
  slug: momentic-ai-trust-center
  summary_line: SOC 2
skill_count: 1
skills:
- name: review-ci-test-runs
  slug: momentic-ai-review-ci-test-runs
  url: https://artifacts.apis.io/momentic-ai/skills/momentic-ai-review-ci-test-runs.md
slug: momentic-ai
tags:
- Company
- Testing
- QA
- Artificial Intelligence
- Test Automation
- Mobile Testing
- Developer Tools
website: https://momentic.ai/
---
