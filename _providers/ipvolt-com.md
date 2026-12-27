---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 74.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 1
  name: ipvolt Agentic Access
  operation_count: 34
  slug: ipvolt-com-agentic-access
  summary_line: 34 operations · 13 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Free hosted MCP server with proxy setup guides, configuration templates and error diagnostics for HTTP proxies; no API key.
  name: ipvolt Proxy Toolkit MCP
  slug: ipvolt-proxy-toolkit-mcp
- description: Hosted MCP server for buying and managing ipvolt proxies; stock, how-to-buy and guest purchase tools need no credential, account tools take an ipvolt API key or agent access token as a Bearer token.
  name: ipvolt account MCP
  slug: ipvolt-account-mcp
- description: A2A agent advertised by the provider's agent card, served over JSON-RPC.
  name: ipvolt A2A agent
  slug: ipvolt-a2a
- baseURL: https://ipvolt.com
  baseurl_source: declared
  description: The Beta API from ipvolt, for beta.
  name: ipvolt Beta API
  slug: ipvolt-com-beta-api
artifact_total: 18
common:
- group: build
  href: https://artifacts.apis.io/ipvolt-com/mcp/ipvolt-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ipvolt-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ipvolt-com/agentic-access/ipvolt-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ipvolt-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ipvolt-com/conventions/ipvolt-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ipvolt-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/ipvolt-com/conventions/ipvolt-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ipvolt-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://ipvolt.com/abuse
- group: design
  href: https://artifacts.apis.io/ipvolt-com/errors/ipvolt-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ipvolt-com-problem-types.yml
- group: other
  href: https://artifacts.apis.io/ipvolt-com/a2a/ipvolt-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ipvolt-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/ipvolt-com/well-known/ipvolt-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ipvolt-com-security.txt
- group: agent
  href: https://artifacts.apis.io/ipvolt-com/well-known/ipvolt-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ipvolt-com-well-known.yml
- group: build
  href: https://artifacts.apis.io/ipvolt-com/integrations/ipvolt-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ipvolt-com-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/ipvolt-com/authentication/ipvolt-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ipvolt-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ipvolt-com/security/ipvolt-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ipvolt-com-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/ipvolt-com/plans/ipvolt-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ipvolt-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ipvolt-com/rules/ipvolt-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ipvolt-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ipvolt-com/json-ld/ipvolt-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ipvolt-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ipvolt-com/vocabulary/ipvolt-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ipvolt-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ipvolt-com/data-model/ipvolt-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ipvolt-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/ipvolt-com/conformance/ipvolt-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ipvolt-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ipvolt-com/llms/ipvolt-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ipvolt-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ipvolt-com/mcp/ipvolt-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ipvolt-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/ipvolt-com/hosts/ipvolt-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ipvolt-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ipvolt-com/vendors/ipvolt-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ipvolt-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/ipvolt-com/packages/ipvolt-com-packages.yml
  title: ''
  type: SDKs
  url: packages/ipvolt-com-packages.yml
- group: build
  href: https://artifacts.apis.io/ipvolt-com/packages/ipvolt-com-packages.yml
  title: ''
  type: Packages
  url: packages/ipvolt-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ipvolt.com/terms
- group: operate
  title: ''
  type: Support
  url: https://ipvolt.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ipvolt.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ipvolt
- group: start
  title: ''
  type: GettingStarted
  url: https://ipvolt.com/guides/curl-proxy-setup
- group: auth
  href: https://artifacts.apis.io/ipvolt-com/security/ipvolt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ipvolt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ipvolt.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ipvolt.com/guides
- group: company
  title: ''
  type: Blog
  url: https://ipvolt.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ipvolt.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://ipvolt.com/signup
- group: build
  title: ''
  type: Tools
  url: https://ipvolt.com/tools
- group: docs
  title: ''
  type: APIReference
  url: https://ipvolt.com/docs/api
- group: other
  title: ''
  type: APICatalog
  url: https://ipvolt.com/.well-known/api-catalog
- group: commercial
  href: https://artifacts.apis.io/ipvolt-com/terms/ipvolt-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ipvolt-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ipvolt-com/privacy/ipvolt-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ipvolt-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ipvolt-com/eligibility/ipvolt-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ipvolt-com-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://ipvolt.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://ipvolt.com/.well-known/skills/index.json
created: '2026-10-30'
description: ipvolt sells mobile and residential proxies for developers and data teams. Dedicated mobile proxies are one device on a carrier network, rented for 1 day, 7 days or 30 days from $9, and residential proxies are rotating or sticky IPs in prepaid per-GB packs from $0.60/GB. Payment is in crypto, API clients and AI agents can add balance with USDC on Base, and nothing renews automatically. ipvolt publishes an OpenAPI 3.1 customer API, two hosted MCP servers, an A2A agent card, Agent Skills and proxy setup guides.
image: https://ipvolt.com/brand/ipvolt.svg
json_schemas:
- name: GetDownloadsAcceptEncodingDefaultsHarnessSnippetsCurlVerifyS
  property_count: 1
  slug: ipvolt-com-get-downloads-accept-encoding-defaults-harness-snippets-curl-verify-s
jsonld:
- class_count: 1
  name: Ipvolt Com Context
  property_count: 0
  slug: ipvolt-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ipvolt.com over streamable HTTP; 9 tools listed.
  name: ipvolt MCP Server
  slug: io-github-ipvolt-proxy-toolkit
modified: '2026-12-02'
name: ipvolt
nav: Providers
network: true
overview: 'ipvolt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Beta API, and 3 more. Tagged areas include Proxy, Developer Tools, Infrastructure, Networking, and Data.


  The ipvolt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ipvolt''s developer surface includes authentication, support, getting-started guide, documentation, engineering blog, pricing, signup flow, and 36 more developer resources.'
plans:
- name: ipvolt Plans Pricing
  plan_count: 3
  slug: ipvolt-com-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: ipvolt Rate Limits
  slug: ipvolt-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: ipvolt API Rules
  rule_count: 63
  severity_counts:
    error: 51
    hint: 0
    info: 3
    warn: 9
  slug: ipvolt-com-rules
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.87
  coverage:
    artifact_dirs: 37
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 70.5
    developer_ergonomics: 59.8
    discoverability: 85.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ipvolt-com/ipvolt-com-2026-11-03T134032.png
security:
- kind: authentication
  name: ipvolt Authentication
  slug: ipvolt-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ipvolt Domain Security
  slug: ipvolt-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ipvolt Vulnerability Disclosure
  slug: ipvolt-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: ipvolt-customer-api
  slug: ipvolt-com-ipvolt-customer-api
  url: https://artifacts.apis.io/ipvolt-com/skills/ipvolt-com-ipvolt-customer-api.md
- name: ipvolt-docs-markdown
  slug: ipvolt-com-ipvolt-docs-markdown
  url: https://artifacts.apis.io/ipvolt-com/skills/ipvolt-com-ipvolt-docs-markdown.md
- name: ipvolt-proxy-toolkit-mcp
  slug: ipvolt-com-ipvolt-proxy-toolkit-mcp
  url: https://artifacts.apis.io/ipvolt-com/skills/ipvolt-com-ipvolt-proxy-toolkit-mcp.md
- name: proxy-client-setup
  slug: ipvolt-com-proxy-client-setup
  url: https://artifacts.apis.io/ipvolt-com/skills/ipvolt-com-proxy-client-setup.md
slug: ipvolt-com
tags:
- Proxy
- Developer Tools
- Infrastructure
- Networking
- Data
website: https://ipvolt.com/
---
