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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_registry_listing: na
    mcp_server: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://mcp.invokary.com
  baseurl_source: declared
  description: 'Invokary API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Invokary API
  slug: invokary-com-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/invokary-com/plans/invokary-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/invokary-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/invokary-com/rules/invokary-com-rules.yml
  title: ''
  type: Spectral
  url: rules/invokary-com-rules.yml
- group: design
  href: https://artifacts.apis.io/invokary-com/json-ld/invokary-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/invokary-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/invokary-com/vocabulary/invokary-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/invokary-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/invokary-com/data-model/invokary-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/invokary-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/invokary-com/authentication/invokary-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/invokary-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/invokary-com/errors/invokary-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/invokary-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/invokary-com/conformance/invokary-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/invokary-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/invokary-com/llms/invokary-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/invokary-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/invokary-com/well-known/invokary-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/invokary-com-security.txt
- group: agent
  href: https://artifacts.apis.io/invokary-com/well-known/invokary-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/invokary-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/invokary-com/hosts/invokary-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/invokary-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/invokary-com/vendors/invokary-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/invokary-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://invokary.com/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://invokary.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://invokary.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://invokary.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Invokary
- group: docs
  title: ''
  type: Documentation
  url: https://invokary.com/guides
- group: auth
  href: https://artifacts.apis.io/invokary-com/security/invokary-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/invokary-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/invokary-com/security/invokary-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invokary-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://invokary.com/
coverage:
  checked: '2026-11-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite accessible markdown documentation.
  evidence:
  - status: 0
    url: https://api.invokary.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Invokary is an independent studio that helps SaaS companies get listed and chosen in AI agent platforms such as Claude, ChatGPT, and Cursor. They provide services like agent distribution audits, connector launch sprints, upgrades, trust packs, and ongoing care, offering fixed‑price engagements and a free listing check. The company also maintains an open‑source MCP server and publishes guides, pricing, and platform‑specific documentation.
image: https://invokary.com/og/index.png
json_schemas:
- name: PostMcpRequest
  property_count: 4
  slug: invokary-com-post-mcp-request
jsonld:
- class_count: 1
  name: Invokary Com Context
  property_count: 4
  slug: invokary-com-context
layout: provider
modified: '2026-11-12'
name: Invokary
nav: Providers
network: true
overview: 'Invokary is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, SaaS Connectors, MCP, Plugin Directories, and OAuth.


  The Invokary catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Invokary''s developer surface includes authentication, pricing, documentation, and 19 more developer resources.'
plans:
- name: Invokary Plans Pricing
  plan_count: 13
  slug: invokary-com-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Invokary API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: invokary-com-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 32.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.07
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 21.0
    developer_ergonomics: 20.9
    discoverability: 83.9
    operational_transparency: 14.3
  previous_composite: 35.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/invokary-com/invokary-com-2026-12-08T221126.png
security:
- kind: authentication
  name: Invokary Authentication
  slug: invokary-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Invokary Domain Security
  slug: invokary-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Invokary Vulnerability Disclosure
  slug: invokary-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: invokary-com
tags:
- AI Agents
- SaaS Connectors
- MCP
- Plugin Directories
- OAuth
website: https://invokary.com/
---
