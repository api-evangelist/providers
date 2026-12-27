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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The protocol's read/write boundary — a caching and relay layer between protocol participants and the Vana L1 covering the onchain primitives (identity, permissions, fees, PGE, schemas, files, DLP cont
  name: Vana Data Portability RPC
  slug: vana-data-portability-rpc
- description: 'Standard Ethereum JSON-RPC for the EVM-compatible Vana L1 blockchain, which records registrations, grants, file records, and schemas. Mainnet at rpc.vana.org (explorer vanascan.io); Moksha testnet at '
  name: Vana L1 JSON-RPC
  slug: vana-l1-json-rpc
artifact_total: 9
common:
- group: company
  title: ''
  type: Website
  url: https://www.vana.org
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.vana.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vana.org
- group: docs
  title: ''
  type: APIReference
  url: https://docs.vana.org/protocol-reference/full-specification
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vana.org/build-a-vana-app
- group: operate
  title: ''
  type: Support
  url: https://docs.vana.org/resources/community-discord
- group: company
  title: ''
  type: Blog
  url: https://vana.org/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vana-com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vana.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vana.org/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.vana.org
- group: other
  title: ''
  type: Whitepaper
  url: https://docs.vana.org/resources/whitepaper
- group: build
  href: https://artifacts.apis.io/vana/packages/vana-packages.yml
  title: ''
  type: Packages
  url: packages/vana-packages.yml
- group: build
  href: https://artifacts.apis.io/vana/packages/vana-packages.yml
  title: ''
  type: SDKs
  url: packages/vana-packages.yml
- group: agent
  href: https://artifacts.apis.io/vana/well-known/vana-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vana-well-known.yml
- group: agent
  href: https://artifacts.apis.io/vana/mcp/vana-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vana-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vana/llms/vana-llms.txt
  title: docs.vana.org/llms.txt
  type: LLMsTxt
  url: llms/vana-llms.txt
- group: agent
  href: https://artifacts.apis.io/vana/llms/vana-website-llms.txt
  title: vana.org/llms.txt
  type: LLMsTxt
  url: llms/vana-website-llms.txt
- group: design
  href: https://artifacts.apis.io/vana/conformance/vana-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vana-conformance.yml
- group: design
  href: https://artifacts.apis.io/vana/errors/vana-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vana-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vana/lifecycle/vana-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vana-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/vana/authentication/vana-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vana-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vana/security/vana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vana-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vana/security/vana-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vana-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.vana.org/resources/security
- group: start
  href: https://artifacts.apis.io/vana/sandbox/vana-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/vana-sandbox.yml
- group: design
  href: https://artifacts.apis.io/vana/conventions/vana-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vana-conventions.yml
- group: build
  href: https://artifacts.apis.io/vana/cli/vana-cli.yml
  title: ''
  type: CLI
  url: cli/vana-cli.yml
- group: design
  href: https://artifacts.apis.io/vana/components/vana-components.yml
  title: ''
  type: Components
  url: components/vana-components.yml
- group: agent
  href: https://artifacts.apis.io/vana/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/vana/terms/vana-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vana-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vana/privacy/vana-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vana-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vana/eligibility/vana-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vana-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vana/ai-preferences/vana-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vana-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vana/data-license/vana-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vana-data-license.yml
created: '2026-07-17'
description: Vana is an open protocol for user-owned, portable personal data — sovereign data infrastructure for the AI economy. Users store personal data in Personal Servers, grant builders access via signed, scope-native EIP-712 permissions, pay protocol fees from an onchain escrow, and revoke access at any time, with all consent recorded on the EVM-compatible Vana L1. Builders integrate through the @opendatalabs/vana-sdk, the Data Portability RPC, a local-first data-collection CLI, and an MCP interface on every Personal Server. Stewarded by the Vana Foundation and developed by Open Data Labs; backed by Paradigm.
image: https://vana.org/assets/logos/vana-asterisk-data-signal.svg
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP.
  name: Vana MCP Server
  slug: vana-personal-server
modified: '2026-07-21'
name: Vana
nav: Providers
network: true
overview: 'Vana is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Crypto Ai, Data Portability, Personal Data, and Data Sovereignty.


  Vana''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 28 more developer resources.'
random_paper: 22
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 36.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.3
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 86.0
    discoverability: 71.7
    operational_transparency: 14.3
  previous_composite: 39.3
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vana/vana-2026-09-02T165348.png
security:
- kind: authentication
  name: Vana Authentication
  slug: vana-authentication
  summary_line: web3-signed/eip712-grants/oauth2-oidc · 4 schemes
- kind: domain-security
  name: Vana Domain Security
  slug: vana-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Vana Vulnerability Disclosure
  slug: vana-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: connect-data
  slug: vana-connect-data
  url: https://artifacts.apis.io/vana/skills/vana-connect-data.md
- name: create-connector
  slug: vana-create-connector
  url: https://artifacts.apis.io/vana/skills/vana-create-connector.md
- name: next-prompt
  slug: vana-next-prompt
  url: https://artifacts.apis.io/vana/skills/vana-next-prompt.md
slug: vana
tags:
- Company
- Crypto Ai
- Data Portability
- Personal Data
- Data Sovereignty
- Blockchain
- Web3
- Agents
- Artificial Intelligence
website: https://www.vana.org
---
