---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Authenticated remote MCP server that lets authorized customer teams connect AI assistants to their Verdict Machine organization to explore the on-chain map, scope and follow external risk assessments,
  name: Verdict Machine MCP Server
  slug: verdict-machine-mcp-server
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/verdict-machine/security/verdict-machine-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/verdict-machine-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/verdict-machine/security/verdict-machine-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/verdict-machine-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/verdict-machine/scopes/verdict-machine-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/verdict-machine-scopes.yml
- group: design
  href: https://artifacts.apis.io/verdict-machine/errors/verdict-machine-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/verdict-machine-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/verdict-machine/llms/verdict-machine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verdict-machine-llms.txt
- group: auth
  href: https://artifacts.apis.io/verdict-machine/well-known/verdict-machine-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/verdict-machine-app-security.txt
- group: agent
  href: https://artifacts.apis.io/verdict-machine/well-known/verdict-machine-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verdict-machine-well-known.yml
- group: other
  href: https://artifacts.apis.io/verdict-machine/hosts/verdict-machine-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/verdict-machine-hosts.yml
- group: build
  href: https://artifacts.apis.io/verdict-machine/integrations/verdict-machine-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/verdict-machine-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/verdict-machine/vendors/verdict-machine-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/verdict-machine-vendors.yml
- group: auth
  href: https://artifacts.apis.io/verdict-machine/security/verdict-machine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verdict-machine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verdictmachine.com
- group: company
  title: ''
  type: Blog
  url: https://verdictmachine.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://verdictmachine.com/blog/rss.xml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://verdictmachine.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.verdictmachine.com
- group: operate
  title: ''
  type: FAQ
  url: https://verdictmachine.com/faq
- group: company
  title: ''
  type: About
  url: https://verdictmachine.com/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/verdict-machine/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/Verdict_Machine
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://verdictmachine.com/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://verdictmachine.com/privacy-policy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.verdictmachine.com/mcp
  - status: 401
    url: https://docs.verdictmachine.com/mcp
  - status: 200
    url: https://verdictmachine.com
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'Verdict Machine Inc. is a Y Combinator (S26) backed AI cybersecurity company founded by Check Point veterans, building a unified risk platform for financial institutions'' digital assets. It maps an organization''s wallets, smart contracts, roles and dependencies on-chain, runs evidence-backed risk assessments of external protocols, vaults, counterparties and vendors, and evaluates transactions in real time against organization-approved policies, co-signing on-chain or via API. Access is enterprise-onboarded: customer teams connect AI assistants over an OAuth-authenticated remote MCP server and integrate server-to-server with organization-scoped API keys; there is no public unauthenticated API, sandbox or published pricing.'
image: https://verdictmachine.com/og-social-20261112.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.verdictmachine.com over streamable HTTP requiring OAuth.
  name: Verdict Machine MCP Server
  slug: verdict-machine-mcp-server
modified: '2026-12-24'
name: Verdict Machine
nav: Providers
network: true
overview: 'Verdict Machine is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Digital Assets, Blockchain Security, and Risk Management.


  Verdict Machine''s developer surface includes engineering blog, documentation, FAQ, and 19 more developer resources.'
plans:
- name: Verdict Machine Plans Pricing
  plan_count: 0
  slug: verdict-machine-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Verdict Machine Rate Limits
  slug: verdict-machine-rate-limits
scopes:
- name: Verdict Machine Scopes
  scope_count: 1
  slug: verdict-machine-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    base: 15.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.47
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 9.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Verdict Machine Authentication
  slug: verdict-machine-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Verdict Machine Domain Security
  slug: verdict-machine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Verdict Machine Vulnerability Disclosure
  slug: verdict-machine-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: verdict-machine
tags:
- Company
- Cybersecurity
- Digital Assets
- Blockchain Security
- Risk Management
- Cryptocurrency
- Transaction Monitoring
- MCP
- Fintech
- Artificial Intelligence
website: https://verdictmachine.com
---
