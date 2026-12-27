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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Tamgara Agentic Access
  operation_count: 35
  slug: tamgara-com-agentic-access
  summary_line: 35 operations · 26 acting
api_count: 1
apis:
- baseURL: https://api.tamgara.com/api/v1
  baseurl_source: declared
  description: The Account API from Tamgara, for account.
  name: Tamgara Account API
  slug: tamgara-com-account-api
- baseURL: https://api.tamgara.com/api/v1
  baseurl_source: declared
  description: The Categories API from Tamgara, for categories.
  name: Tamgara Categories API
  slug: tamgara-com-categories-api
- baseURL: https://api.tamgara.com/api/v1
  baseurl_source: declared
  description: The Info API from Tamgara, for info.
  name: Tamgara Info API
  slug: tamgara-com-info-api
- baseURL: https://api.tamgara.com/api/v1
  baseurl_source: declared
  description: The Languages API from Tamgara, for languages.
  name: Tamgara Languages API
  slug: tamgara-com-languages-api
- baseURL: https://api.tamgara.com/api/v1
  baseurl_source: declared
  description: The Locales API from Tamgara, for locales.
  name: Tamgara Locales API
  slug: tamgara-com-locales-api
- baseURL: https://api.tamgara.com/api/v1
  baseurl_source: declared
  description: The Providers API from Tamgara, for providers.
  name: Tamgara Providers API
  slug: tamgara-com-providers-api
- baseURL: https://api.tamgara.com/api/v1
  baseurl_source: declared
  description: The Templates API from Tamgara, for templates.
  name: Tamgara Templates API
  slug: tamgara-com-templates-api
- baseURL: https://api.tamgara.com/api/v1
  baseurl_source: declared
  description: The Tools API from Tamgara, for tools.
  name: Tamgara Tools API
  slug: tamgara-com-tools-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/tamgara-com/agentic-access/tamgara-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tamgara-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tamgara-com/rules/tamgara-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tamgara-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/tamgara-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tamgara-com/errors/tamgara-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tamgara-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tamgara-com/conformance/tamgara-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tamgara-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tamgara-com/llms/tamgara-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tamgara-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tamgara-com/mcp/tamgara-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tamgara-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/tamgara-com/hosts/tamgara-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tamgara-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tamgara-com/security/tamgara-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tamgara-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tamgara.com/
created: '2026-11-26'
description: Tamgara provides a free online service to fill in and sign PDF forms directly in the browser. Users can complete documents without creating an account, ensuring privacy as files never leave the device. The platform supports over 45 languages and offers a variety of legal templates, making it easy to create, edit, and sign PDFs for personal or business use. Tamgara emphasizes security, simplicity, and accessibility for a global audience.
layout: provider
mcp_servers:
- description: Remote MCP server at api.tamgara.com.
  name: Tamgara MCP Server
  slug: tamgara-com-mcp-yml
modified: '2026-11-26'
name: Tamgara
nav: Providers
network: true
overview: 'Tamgara publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Categories API, Info API, and 5 more. Tagged areas include PDF, E-Signature, Multilingual, and Privacy.


  The Tamgara catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Tamgara API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: tamgara-com-rules
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 20.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.99
  coverage:
    artifact_dirs: 15
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 45.0
    developer_ergonomics: 1.7
    discoverability: 63.3
    operational_transparency: 0.0
  previous_composite: 18.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Tamgara Domain Security
  slug: tamgara-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: tamgara-com-send-fax
  slug: tamgara-com-send-fax
  url: https://artifacts.apis.io/tamgara-com/skills/tamgara-com-send-fax.md
slug: tamgara-com
tags:
- PDF
- E-Signature
- Multilingual
- Privacy
website: https://tamgara.com/
---
