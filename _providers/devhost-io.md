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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Streamable HTTP MCP server for managing an existing devhost.io hosting account: websites and deploys, DNS zones and records, mailboxes and aliases, FTP logins, PHP and HTTPS settings, WordPress instal'
  name: Devhost Hosting Account MCP Server
  slug: devhost-account-mcp
- description: Open streamable HTTP MCP server that lets an AI agent sign a person up (SMS code plus email click), check and connect their own domain, and publish a static site for free; the same tool set is also ex
  name: Devhost Free Hosting for Agents MCP Server
  slug: devhost-public-mcp
- baseURL: https://devhost.io/api/dns/client/v4
  baseurl_source: declared
  description: 'Cloudflare v4-compatible REST API for DNS hosted on the ns1/ns2/ns3.devhost.io nameservers: verify a token, list, add, inspect and remove zones, re-check zone activation, and list, create, edit, repla'
  name: Devhost DNS API
  slug: devhost-dns-api
artifact_total: 13
common:
- group: operate
  href: https://artifacts.apis.io/devhost-io/rate-limits/devhost-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/devhost-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/devhost-io/plans/devhost-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/devhost-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/devhost-io/rules/devhost-io-rules.yml
  title: ''
  type: Spectral
  url: rules/devhost-io-rules.yml
- group: design
  href: https://artifacts.apis.io/devhost-io/json-ld/devhost-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/devhost-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/devhost-io/vocabulary/devhost-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/devhost-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/devhost-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/devhost-io/data-model/devhost-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/devhost-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/devhost-io/cli/devhost-io-cli.yml
  title: ''
  type: CLI
  url: cli/devhost-io-cli.yml
- group: design
  href: https://artifacts.apis.io/devhost-io/conventions/devhost-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/devhost-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://devhost.io/security
- group: auth
  href: https://artifacts.apis.io/devhost-io/authentication/devhost-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/devhost-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/devhost-io/scopes/devhost-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/devhost-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/devhost-io/conformance/devhost-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/devhost-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/devhost-io/llms/devhost-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/devhost-io-llms.txt
- group: build
  href: https://artifacts.apis.io/devhost-io/mcp/devhost-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/devhost-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/devhost-io/mcp/devhost-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/devhost-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/devhost-io/well-known/devhost-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/devhost-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/devhost-io/hosts/devhost-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/devhost-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/devhost-io/integrations/devhost-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/devhost-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/devhost-io/packages/devhost-io-packages.yml
  title: ''
  type: SDKs
  url: packages/devhost-io-packages.yml
- group: build
  href: https://artifacts.apis.io/devhost-io/packages/devhost-io-packages.yml
  title: ''
  type: Packages
  url: packages/devhost-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://devhost.io/
- group: docs
  title: ''
  type: Documentation
  url: https://devhost.io/agents.md
- group: start
  title: ''
  type: DeveloperPortal
  url: https://devhost.io/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://devhost.io/free-hosting
- group: start
  title: ''
  type: SignUp
  url: https://devhost.io/signup
- group: start
  title: ''
  type: Login
  url: https://devhost.io/portal/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://devhost.io/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://devhost.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://devhost.io/contactus
- group: auth
  title: ''
  type: Security
  url: https://devhost.io/security
- group: agent
  title: ''
  type: LLMsTxt
  url: https://devhost.io/llms.txt
- group: other
  title: ''
  type: APICatalog
  url: https://devhost.io/.well-known/api-catalog
- group: auth
  href: https://artifacts.apis.io/devhost-io/security/devhost-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/devhost-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/devhost-io/security/devhost-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/devhost-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://devhost.io/privacy
created: '2026-12-24'
description: 'Devhost.io is an owner-operated engineering and infrastructure company (in business since 2011) offering web hosting built to be run by AI agents: free static website hosting on a customer''s own domain, free DNS hosting on its own nameservers, email, FTP, PHP and WordPress hosting, container apps, plus managed cloud, security review and Odoo work. It exposes an open MCP server for signup and free hosting, an OAuth 2.1 protected MCP server for managing an existing hosting account, a Cloudflare v4-compatible DNS REST API, and a command-line tool. The MCP registry listing names the account server ''Devhost Hosting Account''.'
jsonld:
- class_count: 2
  name: Devhost Io Context
  property_count: 7
  slug: devhost-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at devhost.io requiring OAuth; 72 tools listed.
  name: Devhost.io MCP servers
  slug: devhost-io
modified: '2026-12-24'
name: Devhost.io
nav: Providers
network: true
overview: 'Devhost.io is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Devhost DNS API, and 2 more. Tagged areas include Company, Web Hosting, DNS, MCP, and Email Hosting.


  The Devhost.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Devhost.io''s developer surface includes CLI, authentication, documentation, getting-started guide, signup flow, support, and 30 more developer resources.'
plans:
- name: Devhost.io Plans Pricing
  plan_count: 2
  slug: devhost-io-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: Devhost.io Rate Limits
  slug: devhost-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Devhost.io API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: devhost-io-rules
scopes:
- name: Devhost.io Scopes
  scope_count: 3
  slug: devhost-io-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.68
      facet: regulatory
      mean: 15.1
      score: 46.3
      weight: 0.15
    base: 43.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.39
  coverage:
    artifact_dirs: 23
    catalog_earned: 64.8
    catalog_earned_first_party: 16.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 17.2
    developer_ergonomics: 64.5
    discoverability: 86.7
    operational_transparency: 28.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Devhost.io Authentication
  slug: devhost-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Devhost.io Domain Security
  slug: devhost-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Devhost.io Trust Center
  slug: devhost-io-trust-center
  summary_line: SOC 2
skill_count: 1
skills:
- name: devhost-io-create-zone-with-record
  slug: devhost-io-create-zone-with-record
  url: https://artifacts.apis.io/devhost-io/skills/devhost-io-create-zone-with-record.md
slug: devhost-io
tags:
- Company
- Web Hosting
- DNS
- MCP
- Email Hosting
- WordPress
- Static Sites
- AI Agents
website: https://devhost.io/
---
