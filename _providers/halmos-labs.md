---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Halmos Labs Agentic Access
  operation_count: 31
  slug: halmos-labs-agentic-access
  summary_line: 31 operations · 12 acting
api_count: 3
apis:
- baseURL: https://physicalvalidation.com
  baseurl_source: declared
  description: The Catalogue API from Halmos Labs, for catalogue.
  name: Halmos Labs Catalogue API
  slug: halmos-labs-catalogue-api
- baseURL: https://physicalvalidation.com
  baseurl_source: declared
  description: The Companies API from Halmos Labs, for companies.
  name: Halmos Labs Companies API
  slug: halmos-labs-companies-api
- baseURL: https://physicalvalidation.com
  baseurl_source: declared
  description: The Facilities API from Halmos Labs, for facilities.
  name: Halmos Labs Facilities API
  slug: halmos-labs-facilities-api
- baseURL: https://physicalvalidation.com
  baseurl_source: declared
  description: The Requests API from Halmos Labs, for requests.
  name: Halmos Labs Requests API
  slug: halmos-labs-requests-api
- baseURL: https://physicalvalidation.com
  baseurl_source: declared
  description: The Vocabulary API from Halmos Labs, for vocabulary.
  name: Halmos Labs Vocabulary API
  slug: halmos-labs-vocabulary-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/halmos-labs/agentic-access/halmos-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/halmos-labs-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/halmos-labs/rate-limits/halmos-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/halmos-labs-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/halmos-labs/rules/halmos-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/halmos-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/halmos-labs/vocabulary/halmos-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/halmos-labs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/halmos-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/halmos-labs/cli/halmos-labs-cli.yml
  title: ''
  type: CLI
  url: cli/halmos-labs-cli.yml
- group: design
  href: https://artifacts.apis.io/halmos-labs/conventions/halmos-labs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/halmos-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/halmos-labs/conventions/halmos-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/halmos-labs-conventions.yml
- group: auth
  href: https://artifacts.apis.io/halmos-labs/scopes/halmos-labs-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/halmos-labs-scopes.yml
- group: operate
  href: https://artifacts.apis.io/halmos-labs/lifecycle/halmos-labs-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/halmos-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/halmos-labs/lifecycle/halmos-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/halmos-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/halmos-labs/errors/halmos-labs-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/halmos-labs-error-codes.yml
- group: design
  href: https://artifacts.apis.io/halmos-labs/errors/halmos-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/halmos-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/halmos-labs/conformance/halmos-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/halmos-labs-conformance.yml
- group: other
  href: https://artifacts.apis.io/halmos-labs/overlays/halmos-labs-mcp-tools-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/halmos-labs-mcp-tools-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/halmos-labs/llms/halmos-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/halmos-labs-llms.txt
- group: build
  href: https://artifacts.apis.io/halmos-labs/mcp/halmos-labs-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/halmos-labs-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/halmos-labs/mcp/halmos-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/halmos-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/halmos-labs/well-known/halmos-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/halmos-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/halmos-labs/hosts/halmos-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/halmos-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/halmos-labs/vendors/halmos-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/halmos-labs-vendors.yml
- group: build
  href: https://artifacts.apis.io/halmos-labs/packages/halmos-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/halmos-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/halmos-labs/packages/halmos-labs-packages.yml
  title: ''
  type: Packages
  url: packages/halmos-labs-packages.yml
- group: auth
  href: https://artifacts.apis.io/halmos-labs/authentication/halmos-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/halmos-labs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/halmos-labs/security/halmos-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/halmos-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://halmoslabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://physicalvalidation.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://physicalvalidation.com/docs/api
- group: operate
  title: ''
  type: Support
  url: https://physicalvalidation.com/support
- group: operate
  title: ''
  type: Contact
  url: https://halmoslabs.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://halmoslabs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://halmoslabs.com/privacy
created: '2026-12-16'
description: 'Halmos Labs is a Y Combinator-backed company rebuilding drug development for AI agents, describing itself as "the execution infrastructure for autonomous science". Its product, Physical Validation, is one API that lets research agents and pipelines run wet-lab experiments in real, vetted labs (accredited CROs and CDMOs): requesting peptides, genes, antibodies or sequencing over HTTP or MCP, with Halmos handling lab sourcing, NDAs, quotes and execution through to raw data and quality checks. The team also publishes research on agentic scientific discovery.'
image: https://halmoslabs.com/og.png?v=4
layout: provider
mcp_servers:
- description: Remote MCP server at physicalvalidation.com requiring OAuth; 15 tools listed.
  name: Physical Validation MCP server
  slug: physical-validation
modified: '2026-12-16'
name: Halmos Labs
nav: Providers
network: true
overview: 'Halmos Labs publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Catalogue API, Companies API, Facilities API, and 2 more. Tagged areas include Company, Drug Development, Life Sciences, Laboratory Automation, and AI Agents.


  The Halmos Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  Halmos Labs'' developer surface includes CLI, authentication, documentation, API reference, support, and 27 more developer resources.'
plans:
- name: Halmos Labs Plans Pricing
  plan_count: 0
  slug: halmos-labs-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 8
  name: Halmos Labs Rate Limits
  slug: halmos-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Halmos Labs API Rules
  rule_count: 55
  severity_counts:
    error: 42
    hint: 0
    info: 6
    warn: 7
  slug: halmos-labs-rules
scopes:
- name: Halmos Labs Scopes
  scope_count: 2
  slug: halmos-labs-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 12.1
      score: 23.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 45.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.54
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.7
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 59.3
    developer_ergonomics: 50.6
    discoverability: 80.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Halmos Labs Authentication
  slug: halmos-labs-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Halmos Labs Domain Security
  slug: halmos-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: halmos-labs-find-a-lab
  slug: halmos-labs-find-a-lab
  url: https://artifacts.apis.io/halmos-labs/skills/halmos-labs-find-a-lab.md
- name: physicalvalidation
  slug: halmos-labs-physicalvalidation
  url: https://artifacts.apis.io/halmos-labs/skills/halmos-labs-physicalvalidation.md
- name: halmos-labs-prepare-and-submit-a-request
  slug: halmos-labs-prepare-and-submit-a-request
  url: https://artifacts.apis.io/halmos-labs/skills/halmos-labs-prepare-and-submit-a-request.md
- name: halmos-labs-track-a-request
  slug: halmos-labs-track-a-request
  url: https://artifacts.apis.io/halmos-labs/skills/halmos-labs-track-a-request.md
slug: halmos-labs
tags:
- Company
- Drug Development
- Life Sciences
- Laboratory Automation
- AI Agents
- Biotechnology
- Scientific Research
- MCP
website: https://halmoslabs.com/
---
