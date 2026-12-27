---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: TN3W Agentic Access
  operation_count: 50
  slug: tn3w-dev-agentic-access
  summary_line: 50 operations · 3 acting
api_count: 3
apis:
- baseURL: https://ip.tn3w.dev
  baseurl_source: declared
  description: Facts about an address in the path
  name: TN3W Any address API
  slug: tn3w-dev-any-address-api
- baseURL: https://ip.tn3w.dev
  baseurl_source: declared
  description: Everything known about addresses, networks, companies, domains and places, and how they belong together. Every answer links to the next with kind and id.
  name: TN3W Connect the dots API
  slug: tn3w-dev-connect-the-dots-api
- baseURL: https://status.tn3w.dev
  baseurl_source: declared
  description: The Day API from TN3W, for day.
  name: TN3W Day API
  slug: tn3w-dev-day-api
- baseURL: https://status.tn3w.dev
  baseurl_source: declared
  description: The Hour API from TN3W, for hour.
  name: TN3W Hour API
  slug: tn3w-dev-hour-api
- baseURL: https://status.tn3w.dev
  baseurl_source: declared
  description: The Minute API from TN3W, for minute.
  name: TN3W Minute API
  slug: tn3w-dev-minute-api
- baseURL: https://status.tn3w.dev
  baseurl_source: declared
  description: The Probe API from TN3W, for probe.
  name: TN3W Probe API
  slug: tn3w-dev-probe-api
- baseURL: https://ua.tn3w.dev
  baseurl_source: declared
  description: The robots.txt API from TN3W, for robots.txt.
  name: TN3W Robots.txt API
  slug: tn3w-dev-robots-txt-api
- baseURL: https://status.tn3w.dev
  baseurl_source: declared
  description: The Status API from TN3W, for status.
  name: TN3W Status API
  slug: tn3w-dev-status-api
- baseURL: https://status.tn3w.dev
  baseurl_source: declared
  description: The Traffic Day API from TN3W, for traffic day.
  name: TN3W Traffic Day API
  slug: tn3w-dev-traffic-day-api
- baseURL: https://status.tn3w.dev
  baseurl_source: declared
  description: The Traffic Hour API from TN3W, for traffic hour.
  name: TN3W Traffic Hour API
  slug: tn3w-dev-traffic-hour-api
- baseURL: https://ua.tn3w.dev
  baseurl_source: declared
  description: The User agents API from TN3W, for user agents.
  name: TN3W User agents API
  slug: tn3w-dev-user-agents-api
- baseURL: https://status.tn3w.dev
  baseurl_source: declared
  description: The World API from TN3W, for world.
  name: TN3W World API
  slug: tn3w-dev-world-api
- baseURL: https://ip.tn3w.dev
  baseurl_source: declared
  description: Facts about the address the request comes from, never cached
  name: TN3W Your address API
  slug: tn3w-dev-your-address-api
artifact_total: 40
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://ip.tn3w.dev/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://ua.tn3w.dev/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://status.tn3w.dev/mcp
- group: agent
  href: https://artifacts.apis.io/tn3w-dev/agentic-access/tn3w-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tn3w-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tn3w-dev/rate-limits/tn3w-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tn3w-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tn3w-dev/plans/tn3w-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tn3w-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tn3w-dev/rules/tn3w-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/tn3w-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/tn3w-dev/json-ld/tn3w-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tn3w-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/tn3w-dev/vocabulary/tn3w-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tn3w-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tn3w-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tn3w-dev/data-model/tn3w-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tn3w-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/tn3w-dev/conventions/tn3w-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tn3w-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tn3w-dev/security/tn3w-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tn3w-dev-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://ip.tn3w.dev/terms
- group: design
  href: https://artifacts.apis.io/tn3w-dev/lifecycle/tn3w-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tn3w-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tn3w-dev/errors/tn3w-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tn3w-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tn3w-dev/conformance/tn3w-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tn3w-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tn3w-dev/llms/tn3w-dev-uaid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tn3w-dev-uaid-llms.txt
- group: agent
  href: https://artifacts.apis.io/tn3w-dev/llms/tn3w-dev-status-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tn3w-dev-status-llms.txt
- group: agent
  href: https://artifacts.apis.io/tn3w-dev/llms/tn3w-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tn3w-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/tn3w-dev/llms/tn3w-dev-iplore-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tn3w-dev-iplore-llms.txt
- group: build
  href: https://artifacts.apis.io/tn3w-dev/mcp/tn3w-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tn3w-dev-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/tn3w-dev/well-known/tn3w-dev-ua-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tn3w-dev-ua-security.txt
- group: auth
  href: https://artifacts.apis.io/tn3w-dev/well-known/tn3w-dev-tn3w-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tn3w-dev-tn3w-security.txt
- group: auth
  href: https://artifacts.apis.io/tn3w-dev/well-known/tn3w-dev-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tn3w-dev-status-security.txt
- group: auth
  href: https://artifacts.apis.io/tn3w-dev/well-known/tn3w-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tn3w-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/tn3w-dev/well-known/tn3w-dev-is-protonvpn-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tn3w-dev-is-protonvpn-security.txt
- group: auth
  href: https://artifacts.apis.io/tn3w-dev/well-known/tn3w-dev-ip-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tn3w-dev-ip-security.txt
- group: auth
  href: https://artifacts.apis.io/tn3w-dev/well-known/tn3w-dev-flask-vouch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tn3w-dev-flask-vouch-security.txt
- group: agent
  href: https://artifacts.apis.io/tn3w-dev/well-known/tn3w-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tn3w-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/tn3w-dev/hosts/tn3w-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tn3w-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/tn3w-dev/vendors/tn3w-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tn3w-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/tn3w-dev/packages/tn3w-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/tn3w-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/tn3w-dev/packages/tn3w-dev-packages.yml
  title: ''
  type: Packages
  url: packages/tn3w-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/tn3w-dev/security/tn3w-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tn3w-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tn3w-dev/security/tn3w-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tn3w-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tn3w.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tn3w
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tn3w.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://ip.tn3w.dev/docs
- group: operate
  title: ''
  type: Support
  url: https://www.tn3w.dev/#contact
- group: commercial
  title: ''
  type: Pricing
  url: https://ip.tn3w.dev/terms
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ip.tn3w.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ip.tn3w.dev/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ip.tn3w.dev/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://ip.tn3w.dev/terms
- group: operate
  title: ''
  type: SupportLifetime
  url: https://ip.tn3w.dev/terms
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/tn3w-dev/tn3w/collection/60993900-3bff541e-f669-4221-a410-90ee3b35fee1
created: '2026-12-24'
description: 'TN3W (tn3w.dev) is an independent open-source developer from Germany publishing free, keyless internet-intelligence services: iplore at ip.tn3w.dev connects IP addresses, networks, AS numbers, companies, domains, DNS, mail and places (location, VPN, proxy, Tor and risk of any address); uaid at ua.tn3w.dev parses user agents and verifies crawler IP addresses; and a public status API for tn3w.dev. Each service ships an OpenAPI 3.1 contract, an llms.txt, published Agent Skills and a remote streamable-HTTP MCP server with no login, alongside client libraries on PyPI, npm, crates.io and Go and open-source libraries for bot protection, Tor and geocoding. The MCP registry lists the iplore server under the title ''Internet research''.'
image: https://www.tn3w.dev/og.jpg
json_schemas:
- name: Analysis
  property_count: 29
  slug: tn3w-dev-analysis
- name: DomainPage
  property_count: 5
  slug: tn3w-dev-domain-page
- name: EmailsAnswer
  property_count: 0
  slug: tn3w-dev-emails-answer
- name: IpPage
  property_count: 19
  slug: tn3w-dev-ip-page
- name: Minute
  property_count: 0
  slug: tn3w-dev-minute
- name: NetworkPage
  property_count: 18
  slug: tn3w-dev-network-page
- name: OverviewPage
  property_count: 4
  slug: tn3w-dev-overview-page
- name: Probe
  property_count: 0
  slug: tn3w-dev-probe
- name: Status
  property_count: 5
  slug: tn3w-dev-status
- name: SummaryAnswer
  property_count: 13
  slug: tn3w-dev-summary-answer
- name: Summary
  property_count: 0
  slug: tn3w-dev-summary
- name: Traffic
  property_count: 11
  slug: tn3w-dev-traffic
- name: World
  property_count: 0
  slug: tn3w-dev-world
jsonld:
- class_count: 62
  name: Tn3W Dev Context
  property_count: 207
  slug: tn3w-dev-context
layout: provider
mcp_servers:
- description: ''
  name: TN3W MCP Server
  slug: mcp
- description: ''
  name: TN3W MCP Server
  slug: mcp-2
- description: ''
  name: TN3W MCP Server
  slug: mcp-3
modified: '2026-12-24'
name: TN3W
nav: Providers
network: true
overview: 'TN3W publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Any address API, Connect the dots API, Day API, and 10 more. Tagged areas include IP Intelligence, Geolocation, DNS, User Agents, and Bot Detection.


  The TN3W catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TN3W''s developer surface includes documentation, support, pricing, and 45 more developer resources.'
plans:
- name: TN3W Plans Pricing
  plan_count: 1
  slug: tn3w-dev-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: TN3W Rate Limits
  slug: tn3w-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: TN3W API Rules
  rule_count: 57
  severity_counts:
    error: 39
    hint: 0
    info: 6
    warn: 12
  slug: tn3w-dev-rules
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.54
      facet: regulatory
      mean: 15.1
      score: 38.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.85
  coverage:
    artifact_dirs: 24
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 67.9
    developer_ergonomics: 32.6
    discoverability: 90.0
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 23.1
      total: 13
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: TN3W Domain Security
  slug: tn3w-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: TN3W Vulnerability Disclosure
  slug: tn3w-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: internet-research
  slug: tn3w-dev-internet-research
  url: https://artifacts.apis.io/tn3w-dev/skills/tn3w-dev-internet-research.md
- name: ip-lookup
  slug: tn3w-dev-ip-lookup
  url: https://artifacts.apis.io/tn3w-dev/skills/tn3w-dev-ip-lookup.md
- name: status-check
  slug: tn3w-dev-status-check
  url: https://artifacts.apis.io/tn3w-dev/skills/tn3w-dev-status-check.md
- name: user-agent-check
  slug: tn3w-dev-user-agent-check
  url: https://artifacts.apis.io/tn3w-dev/skills/tn3w-dev-user-agent-check.md
slug: tn3w-dev
tags:
- IP Intelligence
- Geolocation
- DNS
- User Agents
- Bot Detection
- Threat Intelligence
- MCP
- Open Source
- Networking
website: https://www.tn3w.dev/
---
