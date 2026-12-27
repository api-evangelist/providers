---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: The Future Studio Agentic Access
  operation_count: 2
  slug: thefuturestudio-online-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Stateless, read-only Streamable HTTP MCP server with no authentication, exposing search_site and get_site_context tools over the public site content.
  name: The Future Studio Public MCP Server
  slug: public-mcp-server
- baseURL: https://thefuturestudio.online
  baseurl_source: declared
  description: The Public site context API from The Future Studio, for public site context.
  name: The Future Studio Public site context API
  slug: thefuturestudio-online-public-site-context-api
- baseURL: https://thefuturestudio.online
  baseurl_source: declared
  description: The Search for Agents API from The Future Studio, for search for agents.
  name: The Future Studio Search for Agents API
  slug: thefuturestudio-online-search-for-agents-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/thefuturestudio-online/agentic-access/thefuturestudio-online-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thefuturestudio-online-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/thefuturestudio-online/rate-limits/thefuturestudio-online-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thefuturestudio-online-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/thefuturestudio-online/plans/thefuturestudio-online-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thefuturestudio-online-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/thefuturestudio-online/rules/thefuturestudio-online-rules.yml
  title: ''
  type: Spectral
  url: rules/thefuturestudio-online-rules.yml
- group: design
  href: https://artifacts.apis.io/thefuturestudio-online/json-ld/thefuturestudio-online-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thefuturestudio-online-context.jsonld
- group: design
  href: https://artifacts.apis.io/thefuturestudio-online/vocabulary/thefuturestudio-online-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thefuturestudio-online-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/thefuturestudio-online/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/thefuturestudio-online/data-model/thefuturestudio-online-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thefuturestudio-online-data-model.yml
- group: design
  href: https://artifacts.apis.io/thefuturestudio-online/conventions/thefuturestudio-online-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thefuturestudio-online-conventions.yml
- group: auth
  href: https://artifacts.apis.io/thefuturestudio-online/authentication/thefuturestudio-online-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thefuturestudio-online-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://thefuturestudio.online/developers/
- group: design
  href: https://artifacts.apis.io/thefuturestudio-online/lifecycle/thefuturestudio-online-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/thefuturestudio-online-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/thefuturestudio-online/errors/thefuturestudio-online-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thefuturestudio-online-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thefuturestudio-online/conformance/thefuturestudio-online-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thefuturestudio-online-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thefuturestudio-online/llms/thefuturestudio-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thefuturestudio-online-llms.txt
- group: other
  href: https://artifacts.apis.io/thefuturestudio-online/a2a/thefuturestudio-online-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/thefuturestudio-online-a2a.yml
- group: build
  href: https://artifacts.apis.io/thefuturestudio-online/mcp/thefuturestudio-online-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/thefuturestudio-online-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/thefuturestudio-online/mcp/thefuturestudio-online-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thefuturestudio-online-mcp.yml
- group: agent
  href: https://artifacts.apis.io/thefuturestudio-online/well-known/thefuturestudio-online-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thefuturestudio-online-well-known.yml
- group: other
  href: https://artifacts.apis.io/thefuturestudio-online/hosts/thefuturestudio-online-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/thefuturestudio-online-hosts.yml
- group: other
  href: https://artifacts.apis.io/thefuturestudio-online/vendors/thefuturestudio-online-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/thefuturestudio-online-vendors.yml
- group: auth
  href: https://artifacts.apis.io/thefuturestudio-online/security/thefuturestudio-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thefuturestudio-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thefuturestudio.online/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://thefuturestudio.online/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://thefuturestudio.online/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://thefuturestudio.online/tfs-pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thefuturestudio.online/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thefuturestudio.online/terms/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Thefuturestudio
- group: other
  title: ''
  type: APICatalog
  url: https://thefuturestudio.online/.well-known/api-catalog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://thefuturestudio.online/privacy/
created: '2026-12-24'
description: 'The Future Studio (The Future Studio Agency, LLC) is a Panama City-based studio that builds AI front-office systems for service businesses in Panama and internationally: AI voice reception, WhatsApp automation, booking and lead follow-up, websites, and SEO and AI-search (GEO) optimization, in English and Spanish. It publishes a deliberately narrow, read-only, unauthenticated public surface for agents: a versioned site-context JSON API and a Markdown site search described in OpenAPI 3.1, a public Streamable HTTP MCP server, an A2A agent, an RFC 9727 API catalog and an Agent Skills index.'
image: https://thefuturestudio.online/assets/homepage-20261109/homepage-share-logo-v1.png
json_schemas:
- name: SiteContextResponse
  property_count: 3
  slug: thefuturestudio-online-site-context-response
jsonld:
- class_count: 3
  name: Thefuturestudio Online Context
  property_count: 22
  slug: thefuturestudio-online-context
layout: provider
mcp_servers:
- description: Remote MCP server at thefuturestudio.online; 2 tools listed.
  name: The Future Studio Public MCP Server
  slug: the-future-studio-public-mcp
modified: '2026-12-24'
name: The Future Studio
nav: Providers
network: true
overview: 'The Future Studio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Public site context API, Search for Agents API, and 1 more. Tagged areas include Company, AI Automation, WhatsApp Automation, Voice Agents, and SEO.


  The The Future Studio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  The Future Studio''s developer surface includes authentication, documentation, pricing, and 28 more developer resources.'
plans:
- name: The Future Studio Plans Pricing
  plan_count: 3
  slug: thefuturestudio-online-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: The Future Studio Rate Limits
  slug: thefuturestudio-online-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: The Future Studio API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: thefuturestudio-online-rules
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 17.9
      score: 25.7
      weight: 0.15
    base: 48.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.89
  coverage:
    artifact_dirs: 26
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 67.7
    developer_ergonomics: 32.0
    discoverability: 85.0
    operational_transparency: 31.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: The Future Studio Authentication
  slug: thefuturestudio-online-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: The Future Studio Domain Security
  slug: thefuturestudio-online-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: get-site-context
  slug: thefuturestudio-online-get-site-context
  url: https://artifacts.apis.io/thefuturestudio-online/skills/thefuturestudio-online-get-site-context.md
- name: search-site
  slug: thefuturestudio-online-search-site
  url: https://artifacts.apis.io/thefuturestudio-online/skills/thefuturestudio-online-search-site.md
slug: thefuturestudio-online
tags:
- Company
- AI Automation
- WhatsApp Automation
- Voice Agents
- SEO
- MCP
- A2A
- Panama
website: https://thefuturestudio.online/
---
