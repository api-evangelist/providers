---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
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
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Merit Systems Agentic Access
  operation_count: 9
  slug: merit-systems-agentic-access
  summary_line: 9 operations · 2 acting
api_count: 2
apis:
- baseURL: https://api.merit.systems/v1
  baseurl_source: declared
  description: The Balances API from Merit Systems — 4 operation(s) for balances.
  name: Merit Systems Balances API
  slug: merit-systems-balances-api
- baseURL: https://agentcash.dev
  baseurl_source: declared
  description: The Invite Codes API from Merit Systems — 1 operation(s) for invite codes.
  name: Merit Systems Invite Codes API
  slug: merit-systems-invite-codes-api
- baseURL: https://agentcash.dev
  baseurl_source: declared
  description: The Organizations API from Merit Systems — 1 operation(s) for organizations.
  name: Merit Systems Organizations API
  slug: merit-systems-organizations-api
- baseURL: https://api.merit.systems/v1
  baseurl_source: declared
  description: The Payments API from Merit Systems — 1 operation(s) for payments.
  name: Merit Systems Payments API
  slug: merit-systems-payments-api
- baseURL: https://agentcash.dev
  baseurl_source: declared
  description: The Search API from Merit Systems — 1 operation(s) for search.
  name: Merit Systems Search API
  slug: merit-systems-search-api
- baseURL: https://agentcash.dev
  baseurl_source: declared
  description: The Send API from Merit Systems — 1 operation(s) for send.
  name: Merit Systems Send API
  slug: merit-systems-send-api
artifact_total: 19
collections:
- collection_type: open
  name: AgentCash Balances API
  slug: open-merit-systems-balances-api
- collection_type: open
  name: AgentCash Balances Invite Codes API
  slug: open-merit-systems-invite-codes-api
- collection_type: open
  name: AgentCash Balances Organizations API
  slug: open-merit-systems-organizations-api
- collection_type: open
  name: AgentCash Balances Payments API
  slug: open-merit-systems-payments-api
- collection_type: open
  name: AgentCash Balances Search API
  slug: open-merit-systems-search-api
- collection_type: open
  name: AgentCash Balances Send API
  slug: open-merit-systems-send-api
common:
- group: auth
  href: https://artifacts.apis.io/merit-systems/security/merit-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/merit-systems-domain-security.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://merit.systems/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://merit.systems
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agentcash.dev/docs
- group: docs
  title: ''
  type: Documentation
  url: https://agentcash.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/merit-systems/sdk/blob/master/api.md
- group: start
  title: ''
  type: GettingStarted
  url: https://agentcash.dev/install
- group: company
  title: ''
  type: Blog
  url: https://merit.systems/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/merit-systems
- group: operate
  title: ''
  type: Support
  url: https://github.com/merit-systems/help-us
- group: start
  title: ''
  type: SignUp
  url: https://agentcash.dev/onboard
- group: commercial
  title: ''
  type: TermsOfService
  url: https://merit.systems/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://merit.systems/privacy
- group: agent
  href: https://artifacts.apis.io/merit-systems/llms/merit-systems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/merit-systems-llms.txt
- group: build
  href: https://artifacts.apis.io/merit-systems/packages/merit-systems-packages.yml
  title: ''
  type: Packages
  url: packages/merit-systems-packages.yml
- group: build
  href: https://artifacts.apis.io/merit-systems/packages/merit-systems-packages.yml
  title: ''
  type: SDKs
  url: packages/merit-systems-packages.yml
- group: build
  href: https://artifacts.apis.io/merit-systems/cli/merit-systems-cli.yml
  title: ''
  type: CLI
  url: cli/merit-systems-cli.yml
- group: agent
  href: https://artifacts.apis.io/merit-systems/mcp/merit-systems-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/merit-systems-mcp.yml
- group: agent
  href: https://artifacts.apis.io/merit-systems/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/merit-systems/authentication/merit-systems-authentication.yml
  title: ''
  type: Authentication
  url: authentication/merit-systems-authentication.yml
- group: design
  href: https://artifacts.apis.io/merit-systems/conventions/merit-systems-conventions.yml
  title: ''
  type: Conventions
  url: conventions/merit-systems-conventions.yml
- group: design
  href: https://artifacts.apis.io/merit-systems/errors/merit-systems-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/merit-systems-problem-types.yml
- group: design
  href: https://artifacts.apis.io/merit-systems/data-model/merit-systems-data-model.yml
  title: ''
  type: DataModel
  url: data-model/merit-systems-data-model.yml
- group: design
  href: https://artifacts.apis.io/merit-systems/lifecycle/merit-systems-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/merit-systems-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/merit-systems/changelog/merit-systems-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/merit-systems-changelog.yml
- group: design
  href: https://artifacts.apis.io/merit-systems/conformance/merit-systems-conformance.yml
  title: ''
  type: Conformance
  url: conformance/merit-systems-conformance.yml
- group: agent
  href: https://artifacts.apis.io/merit-systems/agentic-access/merit-systems-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/merit-systems-agentic-access.yml
- group: start
  href: https://artifacts.apis.io/merit-systems/sandbox/merit-systems-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/merit-systems-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/merit-systems/security/merit-systems-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/merit-systems-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/merit-systems/agentcash-router/blob/main/SECURITY.md
- group: other
  href: https://artifacts.apis.io/merit-systems/overlays/merit-systems-agentcash-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/merit-systems-agentcash-overlay.yaml
- group: other
  href: https://artifacts.apis.io/merit-systems/overlays/merit-systems-merit-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/merit-systems-merit-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/merit-systems/terms/merit-systems-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/merit-systems-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/merit-systems/privacy/merit-systems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/merit-systems-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/merit-systems/eligibility/merit-systems-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/merit-systems-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/merit-systems/data-license/merit-systems-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/merit-systems-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/merit-systems/agentcash-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/merit-systems/x402scan-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/merit-systems/claudelines
created: '2026-07-17'
description: 'Merit Systems builds the infrastructure for open agentic commerce — the discovery and payment rails that let AI agents find and pay for the APIs, data, and services they need. Merit originated the "open agentic commerce" framing and the x402 ecosystem index (x402scan), and ships a developer stack for pay-per-call APIs: AgentCash (an MCP server, CLI, and USDC wallet that lets any agent call payment-protected APIs over x402/MPP micropayments), @agentcash/router (a framework for building x402/MPP-compatible endpoints), the Echo "User Pays" AI SDK, and the Merit Terminal financial stack for funding open-source contributors and repositories. Backed by a $10M seed round led by a16z and Blockchain Capital.'
image: https://agentcash.dev/logo-light-striped.svg
layout: provider
mcp_servers:
- description: Remote MCP server at x402scan.com.
  name: Merit Systems MCP Server
  slug: merit-systems-mcp-yml
modified: '2026-10-06'
name: Merit Systems
nav: Providers
network: true
overview: 'Merit Systems publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Balances API, Invite Codes API, Organizations API, and 3 more. Tagged areas include Company, Agentic Commerce, Payments, x402, and Micropayments.


  The Merit Systems catalog on APIs.io includes 1 Spectral governance ruleset.


  Merit Systems'' developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, CLI, and 32 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Merit Systems API Rules
  rule_count: 54
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 1
  slug: merit-systems-rules
score:
  band: developing
  composite: 50.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 19.5
      score: 27.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.32
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 44.7
    developer_ergonomics: 86.0
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 50.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/merit-systems/merit-systems-2026-08-07T172603.png
security:
- kind: authentication
  name: Merit Systems Authentication
  slug: merit-systems-authentication
  summary_line: apiKey/x402/mpp/siwx · 4 schemes
- kind: domain-security
  name: Merit Systems Domain Security
  slug: merit-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Merit Systems Vulnerability Disclosure
  slug: merit-systems-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: agentcash-onboarding
  slug: merit-systems-agentcash-onboarding
  url: https://artifacts.apis.io/merit-systems/skills/merit-systems-agentcash-onboarding.md
slug: merit-systems
tags:
- Company
- Agentic Commerce
- Payments
- x402
- Micropayments
- MCP
- Stablecoins
- API Discovery
- Open Source
- Developer Tools
- Fintech
website: https://merit.systems
---
