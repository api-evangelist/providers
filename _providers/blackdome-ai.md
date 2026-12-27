---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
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
  score: 31.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: BlackDome Agentic Access
  operation_count: 73
  slug: blackdome-ai-agentic-access
  summary_line: 73 operations · 12 acting
api_count: 1
apis:
- description: Hosted, read-only Model Context Protocol server (streamable HTTP) that lets Claude, Cursor and other MCP clients look up attacker addresses, indicators, credential previews, payloads, detonation repor
  name: BlackDome MCP Server
  slug: blackdome-mcp-server
- baseURL: https://api.blackdome.ai
  baseurl_source: declared
  description: Core BlackDome telemetry, live-map, stats, and platform workflow endpoints.
  name: BlackDome Blackdome API
  slug: blackdome-ai-blackdome-api
- baseURL: https://api.blackdome.ai
  baseurl_source: declared
  description: Tenant profile, API key, and usage-management endpoints.
  name: BlackDome Blackdome Tenants API
  slug: blackdome-ai-blackdome-tenants-api
- baseURL: https://api.blackdome.ai
  baseurl_source: declared
  description: Real-time credential intelligence across 13 exposed protocols. An invalid `since` date or datetime returns HTTP 400.
  name: BlackDome Credentials API
  slug: blackdome-ai-credentials-api
- baseURL: https://api.blackdome.ai
  baseurl_source: declared
  description: The Customer Threat Intelligence API from BlackDome, for customer threat intelligence.
  name: BlackDome Customer Threat Intelligence API
  slug: blackdome-ai-customer-threat-intelligence-api
- baseURL: https://api.blackdome.ai
  baseurl_source: declared
  description: Indicators, attackers, payloads, sessions, the attacker blocklist and STIX export.
  name: BlackDome Threat Intel API
  slug: blackdome-ai-threat-intel-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/blackdome-ai/agentic-access/blackdome-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blackdome-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/blackdome-ai/rate-limits/blackdome-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blackdome-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/blackdome-ai/plans/blackdome-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blackdome-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/blackdome-ai/rules/blackdome-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/blackdome-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/blackdome-ai/json-ld/blackdome-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blackdome-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/blackdome-ai/vocabulary/blackdome-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blackdome-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/blackdome-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/blackdome-ai/data-model/blackdome-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blackdome-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/blackdome-ai/conventions/blackdome-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blackdome-ai-conventions.yml
- group: operate
  href: https://artifacts.apis.io/blackdome-ai/lifecycle/blackdome-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/blackdome-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/blackdome-ai/lifecycle/blackdome-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blackdome-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/blackdome-ai/errors/blackdome-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blackdome-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blackdome-ai/conformance/blackdome-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blackdome-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blackdome-ai/llms/blackdome-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blackdome-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/blackdome-ai/mcp/blackdome-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/blackdome-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/blackdome-ai/mcp/blackdome-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/blackdome-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/blackdome-ai/well-known/blackdome-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blackdome-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/blackdome-ai/well-known/blackdome-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blackdome-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/blackdome-ai/hosts/blackdome-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/blackdome-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/blackdome-ai/integrations/blackdome-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/blackdome-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/blackdome-ai/packages/blackdome-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/blackdome-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/blackdome-ai/packages/blackdome-ai-packages.yml
  title: ''
  type: Packages
  url: packages/blackdome-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/blackdome-ai/authentication/blackdome-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blackdome-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/blackdome-ai/security/blackdome-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blackdome-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blackdome-ai/security/blackdome-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blackdome-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blackdome.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://blackdome.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://blackdome.ai/api/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://blackdome.ai/docs/threat-intel
- group: company
  title: ''
  type: Blog
  url: https://blackdome.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blackdome-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://blackdome.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://blackdome.ai/signup
- group: start
  title: ''
  type: Login
  url: https://blackdome.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blackdome.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blackdome.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://blackdome.ai/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://blackdome.ai/status
- group: auth
  title: ''
  type: Security
  url: https://blackdome.ai/security
- group: company
  title: ''
  type: About
  url: https://blackdome.ai/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://blackdome.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://blackdome.ai/privacy
created: '2026-12-24'
description: 'BlackDome is a deception-native security and threat-intelligence platform from HIT Equipment International Pty Ltd (trading as Krystal Unity). It sells first-party intelligence observed on its own honeypot network: attacker IP addresses and a firewall-loadable blocklist, indicators of compromise with STIX 2.1 export, the credentials attackers type into its sensors, captured payloads and sandbox detonation reports, and a malware specimen catalogue. ThreatDrop analyses forwarded suspicious emails and reports harmful pages to hosting providers. Everything is available through a REST API keyed with bd_ bearer tokens and a hosted, read-only MCP server.'
image: https://blackdome.ai/images/share-1200x630.png
json_schemas:
- name: CredentialDashboardResponse
  property_count: 18
  slug: blackdome-ai-credential-dashboard-response
- name: CredentialStatsResponse
  property_count: 7
  slug: blackdome-ai-credential-stats-response
- name: TenantProfileResponse
  property_count: 15
  slug: blackdome-ai-tenant-profile-response
- name: ThreatDropCustomerDashboardResponse
  property_count: 18
  slug: blackdome-ai-threat-drop-customer-dashboard-response
- name: ThreatIntelCustomerDashboardResponse
  property_count: 19
  slug: blackdome-ai-threat-intel-customer-dashboard-response
- name: ThreatIntelFeedResponse
  property_count: 9
  slug: blackdome-ai-threat-intel-feed-response
jsonld:
- class_count: 21
  name: Blackdome Ai Context
  property_count: 100
  slug: blackdome-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.blackdome.ai over streamable HTTP requiring an API key; 29 tools listed.
  name: BlackDome MCP Server
  slug: blackdome
modified: '2026-12-24'
name: BlackDome
nav: Providers
network: true
overview: 'BlackDome publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Blackdome API, Blackdome Tenants API, Credentials API, and 3 more. Tagged areas include Company, Threat Intelligence, Cybersecurity, Honeypots, and Indicators of Compromise.


  The BlackDome catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BlackDome''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 35 more developer resources.'
plans:
- name: BlackDome Plans Pricing
  plan_count: 8
  slug: blackdome-ai-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 6
  name: BlackDome Rate Limits
  slug: blackdome-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: BlackDome API Rules
  rule_count: 60
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 7
  slug: blackdome-ai-rules
score:
  band: strong
  composite: 65.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.83
      facet: regulatory
      mean: 15.1
      score: 40.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.75
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 79.0
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: BlackDome Authentication
  slug: blackdome-ai-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: BlackDome Domain Security
  slug: blackdome-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BlackDome Vulnerability Disclosure
  slug: blackdome-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: blackdome-ai-block-attackers
  slug: blackdome-ai-block-attackers
  url: https://artifacts.apis.io/blackdome-ai/skills/blackdome-ai-block-attackers.md
- name: blackdome-ai-export-ioc-feed
  slug: blackdome-ai-export-ioc-feed
  url: https://artifacts.apis.io/blackdome-ai/skills/blackdome-ai-export-ioc-feed.md
- name: blackdome-ai-investigate-attacker-ip
  slug: blackdome-ai-investigate-attacker-ip
  url: https://artifacts.apis.io/blackdome-ai/skills/blackdome-ai-investigate-attacker-ip.md
- name: blackdome-ai-threatdrop-case-tracking
  slug: blackdome-ai-threatdrop-case-tracking
  url: https://artifacts.apis.io/blackdome-ai/skills/blackdome-ai-threatdrop-case-tracking.md
slug: blackdome-ai
tags:
- Company
- Threat Intelligence
- Cybersecurity
- Honeypots
- Indicators of Compromise
- STIX
- Phishing
- MCP
website: https://blackdome.ai/
---
