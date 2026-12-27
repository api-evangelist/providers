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
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Legesher Agentic Access
  operation_count: 12
  slug: legesher-io-agentic-access
  summary_line: 12 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'The Legesher MCP server exposes the Legesher translation engine to MCP-capable AI assistants as six task-shaped, read-only tools: translate to and from a natural language, explain code in a language, '
  name: Legesher MCP Server
  slug: legesher-mcp-server
- baseURL: https://api.legesher.io
  baseurl_source: declared
  description: The explain API from Legesher, for explain.
  name: Legesher Explain API
  slug: legesher-io-explain-api
- baseURL: https://api.legesher.io
  baseurl_source: declared
  description: Public liveness and per-component dependency status.
  name: Legesher Health API
  slug: legesher-io-health-api
- baseURL: https://api.legesher.io
  baseurl_source: declared
  description: Public language catalog and per-language term dictionaries.
  name: Legesher Languages API
  slug: legesher-io-languages-api
- baseURL: https://api.legesher.io
  baseurl_source: declared
  description: The map API from Legesher, for map.
  name: Legesher Map API
  slug: legesher-io-map-api
- baseURL: https://api.legesher.io
  baseurl_source: declared
  description: The calling key's effective plan, month-to-date usage, and key metadata. Requires an API key.
  name: Legesher Me API
  slug: legesher-io-me-api
- baseURL: https://api.legesher.io
  baseurl_source: declared
  description: 'RFC 8628 device-authorization sign-in: obtain, redeem, and revoke an API key from a command line or editor. No key needed; rate-limited.'
  name: Legesher OAuth API
  slug: legesher-io-oauth-api
- baseURL: https://api.legesher.io
  baseurl_source: declared
  description: Translate Python source between natural languages (en→X, X→en, X→Y via the English pivot). Takes an API key or the anonymous trial.
  name: Legesher Translate API
  slug: legesher-io-translate-api
- baseURL: https://api.legesher.io
  baseurl_source: declared
  description: Static, compile-only syntax check of a (possibly translated) file; the code is never executed. Takes an API key or the anonymous trial.
  name: Legesher Validate API
  slug: legesher-io-validate-api
artifact_total: 27
common:
- group: agent
  href: https://artifacts.apis.io/legesher-io/agentic-access/legesher-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/legesher-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/legesher-io/rate-limits/legesher-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/legesher-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/legesher-io/plans/legesher-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/legesher-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/legesher-io/rules/legesher-io-rules.yml
  title: ''
  type: Spectral
  url: rules/legesher-io-rules.yml
- group: design
  href: https://artifacts.apis.io/legesher-io/json-ld/legesher-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/legesher-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/legesher-io/vocabulary/legesher-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/legesher-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/legesher-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/legesher-io/data-model/legesher-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/legesher-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/legesher-io/cli/legesher-io-cli.yml
  title: ''
  type: CLI
  url: cli/legesher-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/legesher-io/changelog/legesher-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/legesher-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/legesher-io/conventions/legesher-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/legesher-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/legesher/legesher-dot-io/security/policy
- group: auth
  href: https://artifacts.apis.io/legesher-io/authentication/legesher-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/legesher-io-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.legesher.io/api/versioning/
- group: design
  href: https://artifacts.apis.io/legesher-io/lifecycle/legesher-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/legesher-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/legesher-io/errors/legesher-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/legesher-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/legesher-io/errors/legesher-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/legesher-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/legesher-io/conformance/legesher-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/legesher-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/legesher-io/mcp/legesher-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/legesher-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/legesher-io/mcp/legesher-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/legesher-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/legesher-io/well-known/legesher-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/legesher-io-security.txt
- group: auth
  href: https://artifacts.apis.io/legesher-io/well-known/legesher-io-legesher-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/legesher-io-legesher-security.txt
- group: agent
  href: https://artifacts.apis.io/legesher-io/well-known/legesher-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/legesher-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/legesher-io/hosts/legesher-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/legesher-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/legesher-io/integrations/legesher-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/legesher-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/legesher-io/vendors/legesher-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/legesher-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/legesher-io/packages/legesher-io-packages.yml
  title: ''
  type: SDKs
  url: packages/legesher-io-packages.yml
- group: build
  href: https://artifacts.apis.io/legesher-io/packages/legesher-io-packages.yml
  title: ''
  type: Packages
  url: packages/legesher-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://legesher.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.legesher.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.legesher.io/api/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.legesher.io/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/legesher
- group: commercial
  title: ''
  type: Pricing
  url: https://www.legesher.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.legesher.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.legesher.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.legesher.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.legesher.io/privacy
- group: other
  title: ''
  type: Playground
  url: https://docs.legesher.io/playground/
- group: build
  title: ''
  type: CLI
  url: https://www.legesher.io/products/cli
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/legesher/legesher/blob/main/CHANGELOG.md
- group: operate
  title: ''
  type: Slack
  url: https://join.slack.com/t/legesher/shared_invite/zt-370xpp6b9-LYxWVIOF7ujVH5kYnwaGbQ
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/legesher
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/legesher
- group: auth
  href: https://artifacts.apis.io/legesher-io/security/legesher-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/legesher-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/legesher-io/security/legesher-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/legesher-io-domain-security.yml
created: '2026-12-25'
description: 'Legesher lets developers write Python in their own natural language: it localizes Python''s keywords, builtins, exceptions and (on paid plans) identifiers, comments and docstrings into 56 human languages while the code still runs as standard Python. It ships an open-source engine and language packs, a CLI, a VS Code extension, a local MCP server for AI assistants, and the hosted Legesher Bridge API, which translates, validates, explains and maps Python source between human languages over HTTP. The company is Legesher Global Tech Ltd (United Arab Emirates).'
image: https://www.legesher.io/og-card.png
json_schemas:
- name: CodebaseMapRequest
  property_count: 5
  slug: legesher-io-codebase-map-request
- name: DeviceAuthorizationResponse
  property_count: 6
  slug: legesher-io-device-authorization-response
- name: LanguageTermsResponse
  property_count: 6
  slug: legesher-io-language-terms-response
- name: TranslateFileRequest
  property_count: 5
  slug: legesher-io-translate-file-request
- name: TranslateResponse
  property_count: 9
  slug: legesher-io-translate-response
- name: TranslateSnippetRequest
  property_count: 5
  slug: legesher-io-translate-snippet-request
jsonld:
- class_count: 36
  name: Legesher Io Context
  property_count: 97
  slug: legesher-io-context
layout: provider
mcp_servers:
- description: MCP server; 6 tools listed.
  name: Legesher MCP Server
  slug: legesher-mcp-server
modified: '2026-12-25'
name: Legesher
nav: Providers
network: true
overview: 'Legesher publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Explain API, Health API, Languages API, and 6 more. Tagged areas include Company, Programming Language, Localization, Internationalization, and Python.


  The Legesher catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Legesher''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 39 more developer resources.'
plans:
- name: Legesher Plans Pricing
  plan_count: 3
  slug: legesher-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: Legesher Rate Limits
  slug: legesher-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Legesher API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 3
  slug: legesher-io-rules
score:
  band: strong
  composite: 65.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 18.4
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.71
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 72.9
    developer_ergonomics: 69.2
    discoverability: 75.0
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Legesher Authentication
  slug: legesher-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Legesher Domain Security
  slug: legesher-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Legesher Vulnerability Disclosure
  slug: legesher-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: legesher-localized-code
  slug: legesher-io-legesher-localized-code
  url: https://artifacts.apis.io/legesher-io/skills/legesher-io-legesher-localized-code.md
- name: legesher-map-codebase
  slug: legesher-io-map-codebase
  url: https://artifacts.apis.io/legesher-io/skills/legesher-io-map-codebase.md
- name: legesher-translate-python-source
  slug: legesher-io-translate-python-source
  url: https://artifacts.apis.io/legesher-io/skills/legesher-io-translate-python-source.md
slug: legesher-io
tags:
- Company
- Programming Language
- Localization
- Internationalization
- Python
- Developer Tools
- Education
- MCP
- Translation
website: https://legesher.io/
---
