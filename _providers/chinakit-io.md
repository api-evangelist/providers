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
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: ChinaKit Agentic Access
  operation_count: 9
  slug: chinakit-io-agentic-access
  summary_line: 9 operations · 5 acting
api_count: 1
apis:
- description: Stateless, zero-authentication remote Model Context Protocol server (streamable HTTP) exposing the same ChinaKit compliance engines as read-only MCP tools, published in the official MCP Registry as io
  name: ChinaKit MCP Server
  slug: chinakit-mcp-server
- baseURL: https://chinakit.io
  baseurl_source: declared
  description: The Me API from ChinaKit, for me.
  name: ChinaKit Me API
  slug: chinakit-io-me-api
- baseURL: https://chinakit.io
  baseurl_source: declared
  description: The Tools API from ChinaKit, for tools.
  name: ChinaKit Tools API
  slug: chinakit-io-tools-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/chinakit-io/agentic-access/chinakit-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chinakit-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/chinakit-io/rules/chinakit-io-rules.yml
  title: ''
  type: Spectral
  url: rules/chinakit-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/chinakit-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/chinakit-io/cli/chinakit-io-cli.yml
  title: ''
  type: CLI
  url: cli/chinakit-io-cli.yml
- group: design
  href: https://artifacts.apis.io/chinakit-io/conventions/chinakit-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chinakit-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/chinakit-io/lifecycle/chinakit-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chinakit-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chinakit-io/conformance/chinakit-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chinakit-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chinakit-io/llms/chinakit-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chinakit-io-llms.txt
- group: build
  href: https://artifacts.apis.io/chinakit-io/mcp/chinakit-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/chinakit-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/chinakit-io/hosts/chinakit-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/chinakit-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/chinakit-io/vendors/chinakit-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/chinakit-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/chinakit-io/packages/chinakit-io-packages.yml
  title: ''
  type: SDKs
  url: packages/chinakit-io-packages.yml
- group: build
  href: https://artifacts.apis.io/chinakit-io/packages/chinakit-io-packages.yml
  title: ''
  type: Packages
  url: packages/chinakit-io-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://chinakit.io/guides/alipay-setup-guide
- group: auth
  href: https://artifacts.apis.io/chinakit-io/authentication/chinakit-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chinakit-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chinakit-io/security/chinakit-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chinakit-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chinakit.io/
- group: docs
  title: ''
  type: Documentation
  url: https://chinakit.io/guides
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chinakit.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chinakit.io/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://chinakit.io/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://chinakit.io/faqs
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/AbigailDavised/chinakit-mcp
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://chinakit.io/privacy-policy
created: '2026-12-24'
description: ChinaKit (chinakit.io) is an inbound China travel and statutory compliance kit for international travelers, business executives and expats. Alongside free web tools and setup guides, it publishes a public REST API (OpenAPI 3.0.3) and a zero-authentication remote MCP server (streamable HTTP, listed in the official MCP Registry as io.chinakit/mcp) that expose deterministic engines for visa-free transit (TWOV) eligibility, customs medication legality, Z-visa work permit points, expatriate individual income tax, Hague Apostille document workflows, CAAC power bank limits and Alipay fee splitting, and destination readiness guides.
image: https://chinakit.io/icon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at chinakit.io over streamable HTTP; 8 tools listed.
  name: ChinaKit MCP Server
  slug: chinakit-mcp-server
modified: '2026-12-24'
name: ChinaKit
nav: Providers
network: true
overview: 'ChinaKit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Me API, Tools API, and 1 more. Tagged areas include Company, Travel, Visa, Immigration, and Compliance.


  The ChinaKit catalog on APIs.io includes 1 Spectral governance ruleset.


  ChinaKit''s developer surface includes CLI, getting-started guide, authentication, documentation, support, and 19 more developer resources.'
plans:
- name: ChinaKit Plans Pricing
  plan_count: 0
  slug: chinakit-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: ChinaKit Rate Limits
  slug: chinakit-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: ChinaKit API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 1
  slug: chinakit-io-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 19.5
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.43
  coverage:
    artifact_dirs: 21
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 56.7
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ChinaKit Authentication
  slug: chinakit-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: ChinaKit Domain Security
  slug: chinakit-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: chinakit
  slug: chinakit-io-chinakit-provider-skill
  url: https://artifacts.apis.io/chinakit-io/skills/chinakit-io-chinakit-provider-skill.md
slug: chinakit-io
tags:
- Company
- Travel
- Visa
- Immigration
- Compliance
- Tax
- Payments
- China
- MCP
website: https://chinakit.io/
---
