---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Termalin provides a fast, cross‑platform SSH/terminal client for developers and AI agents. Documentation is at https://termal.in/docs/.
  name: Termalin API
  slug: termalin-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/termal-in/plans/termal-in-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/termal-in-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/termal-in/changelog/termal-in-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/termal-in-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://termal.in/security/
- group: design
  href: https://artifacts.apis.io/termal-in/conformance/termal-in-conformance.yml
  title: ''
  type: Conformance
  url: conformance/termal-in-conformance.yml
- group: agent
  href: https://artifacts.apis.io/termal-in/llms/termal-in-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/termal-in-llms.txt
- group: agent
  href: https://artifacts.apis.io/termal-in/mcp/termal-in-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/termal-in-mcp.yml
- group: auth
  href: https://artifacts.apis.io/termal-in/well-known/termal-in-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/termal-in-security.txt
- group: agent
  href: https://artifacts.apis.io/termal-in/well-known/termal-in-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/termal-in-well-known.yml
- group: other
  href: https://artifacts.apis.io/termal-in/hosts/termal-in-hosts.yml
  title: ''
  type: Hosts
  url: hosts/termal-in-hosts.yml
- group: other
  href: https://artifacts.apis.io/termal-in/vendors/termal-in-vendors.yml
  title: ''
  type: Vendors
  url: vendors/termal-in-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://termal.in/terms/
- group: auth
  title: ''
  type: Security
  url: https://termal.in/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://termal.in/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://termal.in/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/termalinapp
- group: operate
  title: ''
  type: ChangeLog
  url: https://termal.in/changelog/
- group: auth
  href: https://artifacts.apis.io/termal-in/security/termal-in-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/termal-in-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/termal-in/security/termal-in-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/termal-in-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/termal-in/security/termal-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/termal-in-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://termal.in/
- group: docs
  title: ''
  type: Documentation
  url: https://termal.in/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://termal.in/pricing/
- group: operate
  title: ''
  type: Support
  url: https://termal.in/support/
- group: company
  title: ''
  type: Blog
  url: https://termal.in/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.termal.in/
coverage:
  checked: '2026-11-27'
  detail: Docs are available at https://termal.in/docs/ but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec could be retrieved.
  evidence:
  - status: 0
    url: https://api.termal.in/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: 'termal-in is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://termal.in/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at termal.in.
  name: Termalin MCP Server
  slug: termal-in-mcp-yml
modified: '2026-11-26'
name: Termalin
nav: Providers
network: true
overview: 'Termalin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SSH, Remote Access, Database Client, Server Monitoring, and Remote Desktop.


  The Termalin catalog on APIs.io includes 1 Spectral governance ruleset.


  Termalin''s developer surface includes changelog, documentation, pricing, support, engineering blog, and 20 more developer resources.'
plans:
- name: Termalin Plans Pricing
  plan_count: 3
  slug: termal-in-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Termalin API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: termal-in-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 32.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.15
  coverage:
    artifact_dirs: 17
    catalog_earned: 43.5
    catalog_earned_first_party: 12.0
    catalog_gap: 71.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 2.0
    developer_ergonomics: 16.3
    discoverability: 70.0
    operational_transparency: 42.9
  previous_composite: 36.2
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
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Termalin Domain Security
  slug: termal-in-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Termalin Vulnerability Disclosure
  slug: termal-in-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Termalin Trust Center
  slug: termal-in-trust-center
  summary_line: GDPR
slug: termal-in
tags:
- SSH
- Remote Access
- Database Client
- Server Monitoring
- Remote Desktop
- Backup
website: https://termal.in/
---
