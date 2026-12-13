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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.1
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Jam Agentic Access
  operation_count: 14
  slug: jam-agentic-access
  summary_line: 14 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Hosted Model Context Protocol server that pipes a Jam's recording, console logs, network requests, user events, transcript, and metadata into AI coding tools (Claude, Cursor, VS Code). OAuth2 (PKCE) o
  name: Jam MCP Server
  slug: jam-mcp-server
- baseURL: https://api.jam.dev
  baseurl_source: declared
  description: The Discovery API from Jam, for discovery.
  name: Jam Discovery API
  slug: jam-discovery-api
- baseURL: https://api.jam.dev
  baseurl_source: declared
  description: The Health API from Jam, for health.
  name: Jam Health API
  slug: jam-health-api
- baseURL: https://api.jam.dev
  baseurl_source: declared
  description: The Identity API from Jam, for identity.
  name: Jam Identity API
  slug: jam-identity-api
- baseURL: https://api.jam.dev
  baseurl_source: declared
  description: The OAuth API from Jam, for oauth.
  name: Jam OAuth API
  slug: jam-oauth-api
- baseURL: https://api.jam.dev
  baseurl_source: declared
  description: The Openapi.json API from Jam, for openapi.json.
  name: Jam Openapi.json API
  slug: jam-openapi-json-api
artifact_total: 20
asyncapis:
- description: ''
  name: Jam Webhooks
  slug: jam-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/jam/agentic-access/jam-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jam-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/jam/finops/jam-finops.yml
  title: ''
  type: FinOps
  url: finops/jam-finops.yml
- group: design
  href: https://artifacts.apis.io/jam/rules/jam-rules.yml
  title: ''
  type: Spectral
  url: rules/jam-rules.yml
- group: design
  href: https://artifacts.apis.io/jam/vocabulary/jam-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jam-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jam/errors/jam-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jam-problem-types.yml
- group: other
  href: https://artifacts.apis.io/jam/hosts/jam-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jam-hosts.yml
- group: build
  href: https://artifacts.apis.io/jam/integrations/jam-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/jam-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/jam/vendors/jam-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jam-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/jam/plans/jam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jam-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://strawberryjam.substack.com/feed
- group: company
  title: ''
  type: Website
  url: https://jam.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://jam.dev/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://jam.dev/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://jam.dev/docs/cli
- group: start
  title: ''
  type: GettingStarted
  url: https://jam.dev/docs/introduction
- group: operate
  title: ''
  type: Support
  url: https://jam.dev/help
- group: company
  title: ''
  type: Blog
  url: https://jam.dev/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jamdotdev
- group: commercial
  title: ''
  type: Pricing
  url: https://jam.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://jam.dev/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jam.dev/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jam.dev/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://jam.instatus.com/
- group: auth
  title: ''
  type: Security
  url: https://jam.dev/docs/security
- group: auth
  href: https://artifacts.apis.io/jam/security/jam-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jam-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.jam.dev/
- group: agent
  href: https://artifacts.apis.io/jam/mcp/jam-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jam-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jam/llms/jam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jam-llms.txt
- group: agent
  href: https://artifacts.apis.io/jam/well-known/jam-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jam-well-known.yml
- group: build
  href: https://artifacts.apis.io/jam/packages/jam-packages.yml
  title: ''
  type: Packages
  url: packages/jam-packages.yml
- group: build
  href: https://artifacts.apis.io/jam/packages/jam-packages.yml
  title: ''
  type: SDKs
  url: packages/jam-packages.yml
- group: build
  href: https://artifacts.apis.io/jam/cli/jam-cli.yml
  title: ''
  type: CLI
  url: cli/jam-cli.yml
- group: auth
  href: https://artifacts.apis.io/jam/authentication/jam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jam-authentication.yml
- group: auth
  href: https://artifacts.apis.io/jam/scopes/jam-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/jam-scopes.yml
- group: design
  href: https://artifacts.apis.io/jam/conventions/jam-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jam-conventions.yml
- group: design
  href: https://artifacts.apis.io/jam/asyncapi/jam-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/jam-webhooks.yml
- group: design
  href: https://artifacts.apis.io/jam/conformance/jam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jam-conformance.yml
- group: design
  href: https://artifacts.apis.io/jam/lifecycle/jam-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jam-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/jam/security/jam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jam-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/jam/security/jam-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jam-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/jam/skills/jam-bug-to-fix.md
  title: ''
  type: AgentSkill
  url: skills/jam-bug-to-fix.md
- group: agent
  href: https://artifacts.apis.io/jam/skills/jam-collect-recordings.md
  title: ''
  type: AgentSkill
  url: skills/jam-collect-recordings.md
- group: commercial
  href: https://artifacts.apis.io/jam/terms/jam-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jam-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jam/privacy/jam-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jam-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jam/eligibility/jam-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jam-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jam/ai-preferences/jam-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jam-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jam/data-license/jam-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jam-data-license.yml
created: '2026-07-17'
description: Jam is a bug-reporting and debugging-telemetry tool for software teams. Its Chrome extension and iOS app capture one-click bug reports that bundle a screen recording or screenshot together with console logs, network requests, user events, and device metadata, so engineers can reproduce and fix issues without chasing repro steps. Jam adds Instant Replay (the last two minutes of activity), Recording Links for collecting captures from anyone with no install, and routes reports into GitHub, GitLab, Jira, Linear, Slack, Notion, Sentry and other tools. For developers and AI agents Jam exposes a hosted MCP server, a first-party CLI, a JavaScript SDK (jam.metadata()), and Standard Webhooks. Used by 200,000+ people across QA, product, engineering, and support.
finops:
- has_sources: true
  method: derived
  name: Jam Finops
  primary_unit: creator
  service_category: ''
  slug: jam-finops
  template: false
image: https://storage.googleapis.com/jam-assets/jam-og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.jam.dev over HTTP; 22 tools listed.
  name: Jam
  slug: jam
modified: '2026-10-06'
name: Jam
nav: Providers
network: true
overview: 'Jam publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Discovery API, Health API, Identity API, and 3 more. Tagged areas include Company, Developer Tools, Bug Reporting, Debugging, and Quality Assurance.


  The Jam catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Jam''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, CLI, and 40 more developer resources.'
plans:
- name: Jam Plans Pricing
  plan_count: 3
  slug: jam-plans-pricing
- name: Jam Price Estimates
  plan_count: 0
  slug: jam-price-estimates
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Jam API Rules
  rule_count: 38
  severity_counts:
    error: 30
    hint: 0
    info: 3
    warn: 5
  slug: jam-rules
scopes:
- name: Jam Scopes
  scope_count: 2
  slug: jam-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.5
      facet: regulatory
      mean: 15.1
      score: 45.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.5
  coverage:
    artifact_dirs: 38
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.4
  facets:
    access_clarity: 95.7
    contract_governance: 35.6
    contract_quality: 54.5
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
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
    score: 45.1
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jam/jam-2026-07-25T223045.png
security:
- kind: authentication
  name: Jam Authentication
  slug: jam-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Jam Domain Security
  slug: jam-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Jam Vulnerability Disclosure
  slug: jam-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Jam Trust Center
  slug: jam-trust-center
  summary_line: SOC 2, GDPR
skill_count: 2
skills:
- name: triage-a-jam-bug-report-into-a-fix
  slug: jam-bug-to-fix
- name: collect-customer-screen-recordings-with-recording-links
  slug: jam-collect-recordings
slug: jam
tags:
- Company
- Developer Tools
- Bug Reporting
- Debugging
- Quality Assurance
- Observability
- Screen Recording
- MCP
website: https://jam.dev/
---
