---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
    consent_identity: signal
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
  score: 7.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Catena's banking and governance API for AI agents - agent identity, custodial and non-custodial accounts, fiat and stablecoin payments, yield, and policy-enforced spending controls. Currently in Priva
  name: Catena API
  slug: catena-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/catena/security/catena-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/catena-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://catena.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/catena/security/catena-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/catena-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://catena.com/
- group: company
  title: ''
  type: About
  url: https://catena.com/about
- group: company
  title: ''
  type: Blog
  url: https://catena.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.catena.com
- group: start
  title: ''
  type: Login
  url: https://app.catena.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://catena.com/legal/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://catena.com/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/catena-labs
- group: operate
  title: ''
  type: Support
  url: mailto:hello@catena.com
- group: agent
  href: https://artifacts.apis.io/catena/llms/catena-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/catena-llms.txt
- group: agent
  href: https://artifacts.apis.io/catena/well-known/catena-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/catena-well-known.yml
- group: auth
  href: https://artifacts.apis.io/catena/well-known/catena-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/catena-security.txt
- group: build
  href: https://artifacts.apis.io/catena/packages/catena-packages.yml
  title: ''
  type: Packages
  url: packages/catena-packages.yml
- group: build
  href: https://artifacts.apis.io/catena/packages/catena-packages.yml
  title: ''
  type: SDKs
  url: packages/catena-packages.yml
- group: build
  href: https://artifacts.apis.io/catena/cli/catena-cli.yml
  title: ''
  type: CLI
  url: cli/catena-cli.yml
- group: agent
  href: https://artifacts.apis.io/catena/mcp/catena-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/catena-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/catena/terms/catena-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/catena-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/catena/privacy/catena-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/catena-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/catena/eligibility/catena-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/catena-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/catena-labs/skills
created: '2026-07-17'
description: 'Catena (Catena Labs) is building a regulated banking and governance platform for AI agents. The platform gives agents verified identities, custodial and non-custodial accounts, fiat and stablecoin payment rails across ten chains, yield on idle assets, and policy-enforced spending controls. For the humans and businesses deploying those agents it is a control plane: set policy, cap spending, restrict counterparties, audit every movement, and halt activity when needed. Agents access the platform through an API, a CLI, an MCP server, and a Skills framework. Founded by Sean Neville (CEO) and Matt Venables (CTO) - both Circle co-founders and creators of USDC - Catena has filed for a National Trust Bank charter with the OCC and raised $48M total ($30M Series A co-led by a16z crypto and Acrew, with QED, Coinbase Ventures, General Catalyst, Breyer Capital, IDG Capital, Oak HC/FT, and Pillar).'
image: https://catena.com/images/og/pages/home.png
layout: provider
mcp_servers:
- description: ''
  name: Catena MCP Server
  slug: catena
modified: '2026-07-18'
name: Catena
nav: Providers
network: true
overview: 'Catena is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Agentic Finance, AI Agents, and Payments.


  Catena''s developer surface includes engineering blog, signup flow, support, CLI, and 19 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.13
      facet: regulatory
      mean: 20.4
      score: 19.5
      weight: 0.15
    base: 20.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.33
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 71.7
    operational_transparency: 14.3
  previous_composite: 20.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/catena/catena-2026-07-25T204808.png
security:
- kind: domain-security
  name: Catena Domain Security
  slug: catena-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Catena Vulnerability Disclosure
  slug: catena-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: catena
tags:
- Company
- Banking
- Agentic Finance
- AI Agents
- Payments
- Stablecoins
- Governance
- Fintech
website: https://catena.com/
---
