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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: false
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The ADIN API lets approved ADIN members submit deals, send company materials and start ADIN research from their own tools and workflows. The adin.online homepage shows one example call, POST https://a
  name: ADIN API
  slug: adin-api
- description: Remote MCP server for ADIN, which adin.online advertises with "Connect your AI tools. Research companies and review deals with ADIN in ChatGPT, Claude, Grok, and more." Its resource URL comes from htt
  name: ADIN MCP
  slug: adin-mcp
- baseURL: https://public-api.luma.com
  baseurl_source: declared
  description: Tribute Labs API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: Tribute Labs API
  slug: tribute-labs-api
artifact_total: 11
asyncapis:
- description: ''
  name: Tribute Labs Webhooks
  slug: tribute-labs-webhooks
common:
- group: design
  href: https://artifacts.apis.io/tribute-labs/rules/tribute-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/tribute-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/tribute-labs/vocabulary/tribute-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tribute-labs-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tribute-labs/asyncapi/tribute-labs-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tribute-labs-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tribute-labs/conventions/tribute-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tribute-labs-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tribute-labs/authentication/tribute-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tribute-labs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tribute-labs/scopes/tribute-labs-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tribute-labs-scopes.yml
- group: design
  href: https://artifacts.apis.io/tribute-labs/conformance/tribute-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tribute-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tribute-labs/well-known/tribute-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tribute-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/tribute-labs/hosts/tribute-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tribute-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/tribute-labs/integrations/tribute-labs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tribute-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tribute-labs/vendors/tribute-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tribute-labs-vendors.yml
- group: build
  href: https://artifacts.apis.io/tribute-labs/packages/tribute-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/tribute-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/tribute-labs/packages/tribute-labs-packages.yml
  title: ''
  type: Packages
  url: packages/tribute-labs-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.luma.com/reference/getting-started-with-your-api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.luma.com/
- group: auth
  href: https://artifacts.apis.io/tribute-labs/security/tribute-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tribute-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tributelabs.xyz
- group: company
  title: ''
  type: About
  url: https://tributelabs.xyz/about
- group: company
  title: ''
  type: Blog
  url: https://tributelabs.xyz/thoughts
- group: company
  title: ''
  type: Newsletter
  url: https://substack.com/@adinbytributelabs
- group: company
  title: ''
  type: Careers
  url: https://tributelabs.xyz/jobs
- group: other
  title: ''
  type: Events
  url: https://luma.com/tributelabs
- group: operate
  title: ''
  type: Contact
  url: mailto:hi@tributelabs.xyz
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tributelabs/
- group: other
  title: ''
  type: X
  url: https://x.com/tributelabsxyz
coverage:
  checked: '2026-12-25'
  detail: Tribute Labs' ADIN publishes no API reference or contract. adin.online shows only a single curl example for POST /api/external/submit, which needs an x-api-key issued to approved members. Its advertised MCP server at adin.online/api/mcp/mcp answers an anonymous tools/list with 401 invalid_token (OAuth scope mcp:access).
  evidence:
  - status: 200
    url: https://adin.online/
  - status: 200
    url: https://adin.online/.well-known/oauth-protected-resource
  - status: 401
    url: https://adin.online/api/mcp/mcp
  - status: 404
    url: https://adin.online/openapi.json
  - status: 200
    url: https://tributelabs.xyz
  reason: auth-required
  state: gated
created: '2026-12-23'
description: Tribute Labs is a New York company building DAOs, automated organizations and AI agents. Founded in 2017 as OpenLaw, a blockchain protocol for creating and executing legal agreements, it launched The LAO (the first for-profit, limited-liability DAO in the United States) and Flamingo DAO, and rebranded as Tribute Labs in 2022. It now builds ADIN (Autonomous Deal Infrastructure Network), an AI-native venture platform where agents help communities source, analyze and deploy capital. Its website does not advertise a public developer API, documentation portal or developer program.
image: https://tributelabs.xyz/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server for ADIN, Tribute Labs' AI-native venture platform. The adin.online homepage advertises it with "Connect your AI tools. Research companies and review deals with ADIN in ChatGPT, Clau
  name: ADIN MCP
  slug: adin-mcp
modified: '2026-12-25'
name: Tribute Labs
nav: Providers
network: true
overview: 'Tribute Labs is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DAOs, Decentralized Autonomous Organizations, AI Agents, and Venture Capital.


  The Tribute Labs catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Tribute Labs'' developer surface includes authentication, getting-started guide, documentation, engineering blog, and 21 more developer resources.'
plans:
- name: Tribute Labs Plans Pricing
  plan_count: 0
  slug: tribute-labs-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Tribute Labs Rate Limits
  slug: tribute-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Tribute Labs API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: tribute-labs-rules
scopes:
- name: Tribute Labs Scopes
  scope_count: 5
  slug: tribute-labs-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 15.1
      score: 25.0
      weight: 0.15
    base: 25.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.46
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 35.6
    contract_quality: 20.3
    developer_ergonomics: 41.9
    discoverability: 73.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tribute Labs Authentication
  slug: tribute-labs-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Tribute Labs Domain Security
  slug: tribute-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tribute-labs
tags:
- Company
- DAOs
- Decentralized Autonomous Organizations
- AI Agents
- Venture Capital
- Blockchain
- Web3
website: https://tributelabs.xyz
---
