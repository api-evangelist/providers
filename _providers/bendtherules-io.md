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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote and local MCP server for understanding JavaScript internals from the ECMAScript specification. Tools search spec sections by semantic query, return full section content, and evaluate JavaScript
  name: Ask262 MCP Server
  slug: ask262-mcp
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/bendtherules-io/conventions/bendtherules-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bendtherules-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bendtherules-io/authentication/bendtherules-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bendtherules-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/bendtherules-io/lifecycle/bendtherules-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bendtherules-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bendtherules-io/conformance/bendtherules-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bendtherules-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bendtherules-io/mcp/bendtherules-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bendtherules-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/bendtherules-io/hosts/bendtherules-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bendtherules-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/bendtherules-io/vendors/bendtherules-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bendtherules-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/bendtherules-io/packages/bendtherules-io-packages.yml
  title: ''
  type: SDKs
  url: packages/bendtherules-io-packages.yml
- group: build
  href: https://artifacts.apis.io/bendtherules-io/packages/bendtherules-io-packages.yml
  title: ''
  type: Packages
  url: packages/bendtherules-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/bendtherules-io/security/bendtherules-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bendtherules-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bendtherules.in/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bendtherules
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/bendtherules/ask262#readme
- group: operate
  title: ''
  type: Support
  url: mailto:corp@bendtherules.in
- group: start
  title: ''
  type: SignUp
  url: http://chat.ask262.bendtherules.in/
created: '2026-12-24'
description: 'Bendtherules Technologies (OPC) Private Limited is an independent AI product company based in India that builds agent loops, context systems and on-device inference. Its public developer surface is Ask262, an open-source Model Context Protocol server for exploring the ECMAScript (ECMA-262) specification: semantic search over spec sections, retrieval of full section text, and execution of JavaScript in the engine262 reference implementation to show which spec steps run. Ask262 is offered as a free hosted remote MCP endpoint and as the npm package ask262 for local stdio use. The bendtherules.io domain advertised in the MCP registry no longer serves the project; the company site is bendtherules.in.'
layout: provider
mcp_servers:
- description: Remote MCP server at ask262.bendtherules.in over streamable HTTP; 3 tools listed.
  name: Bendtherules MCP Server
  slug: ask262-server
modified: '2026-12-24'
name: Bendtherules
nav: Providers
network: true
overview: 'Bendtherules is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, ECMAScript, JavaScript, and Specification.


  Bendtherules'' developer surface includes authentication, documentation, support, signup flow, and 11 more developer resources.'
plans:
- name: Bendtherules Plans Pricing
  plan_count: 0
  slug: bendtherules-io-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Bendtherules Rate Limits
  slug: bendtherules-io-rate-limits
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 19.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.76
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 65.0
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Bendtherules Authentication
  slug: bendtherules-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Bendtherules Domain Security
  slug: bendtherules-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bendtherules-io
tags:
- Company
- MCP
- ECMAScript
- JavaScript
- Specification
- Developer Tools
- AI Agents
- Open Source
website: https://bendtherules.in/
---
