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
  band: agent-ready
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Losali Agentic Access
  operation_count: 6
  slug: losalidirect-com-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://api.losalidirect.com/v1
  baseurl_source: declared
  description: Services / entreprises regroupant un ou plusieurs numéros.
  name: Losali Brands API
  slug: losalidirect-com-brands-api
- baseURL: https://api.losalidirect.com/v1
  baseurl_source: declared
  description: Découverte et documentation.
  name: Losali Meta API
  slug: losalidirect-com-meta-api
- baseURL: https://api.losalidirect.com/v1
  baseurl_source: declared
  description: Numéros spéciaux français.
  name: Losali Numbers API
  slug: losalidirect-com-numbers-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/losalidirect-com/agentic-access/losalidirect-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/losalidirect-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/losalidirect-com/rules/losalidirect-com-rules.yml
  title: ''
  type: Spectral
  url: rules/losalidirect-com-rules.yml
- group: design
  href: https://artifacts.apis.io/losalidirect-com/json-ld/losalidirect-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/losalidirect-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/losalidirect-com/vocabulary/losalidirect-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/losalidirect-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/losalidirect-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/losalidirect-com/data-model/losalidirect-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/losalidirect-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/losalidirect-com/errors/losalidirect-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/losalidirect-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/losalidirect-com/conformance/losalidirect-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/losalidirect-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/losalidirect-com/llms/losalidirect-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/losalidirect-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/losalidirect-com/mcp/losalidirect-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/losalidirect-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/losalidirect-com/hosts/losalidirect-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/losalidirect-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/losalidirect-com/vendors/losalidirect-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/losalidirect-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://losalidirect.com/sitemaps/guides
- group: docs
  title: ''
  type: APIReference
  url: https://losalidirect.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/losalidirect-com/security/losalidirect-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/losalidirect-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://losalidirect.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://losalidirect.com/cgu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://losalidirect.com/confidentialite
created: '2026-11-17'
description: Losali provides a web service allowing expatriates and travelers to call French short numbers (08 and other special numbers) from abroad via a browser interface, offering credit top‑ups and detailed guidance on how to reach various French public services such as CAF, URSSAF, tax offices, and transport operators. The platform is operated by Obinova, a Spanish individual entrepreneur, and includes a help centre, legal terms, privacy policy, and multilingual support.
json_schemas:
- name: BrandRecord
  property_count: 6
  slug: losalidirect-com-brand-record
- name: Envelope
  property_count: 1
  slug: losalidirect-com-envelope
- name: NumberRecord
  property_count: 12
  slug: losalidirect-com-number-record
jsonld:
- class_count: 9
  name: Losalidirect Com Context
  property_count: 39
  slug: losalidirect-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.losalidirect.com.
  name: Losali MCP Server
  slug: losalidirect-com-mcp-yml
modified: '2026-11-17'
name: Losali
nav: Providers
network: true
overview: 'Losali publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Brands API, Meta API, and Numbers API. Tagged areas include Telephony, Expatriates, French Services, Web App, and Spanish Entrepreneur.


  The Losali catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Losali''s developer surface includes documentation, API reference, and 16 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Losali API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: losalidirect-com-rules
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 37.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.18
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 39.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 67.7
    developer_ergonomics: 18.0
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/losalidirect-com/losalidirect-com-2026-12-08T225454.png
security:
- kind: domain-security
  name: Losali Domain Security
  slug: losalidirect-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-number
  slug: losalidirect-com-getNumber-skill
  url: https://artifacts.apis.io/losalidirect-com/skills/losalidirect-com-getNumber-skill.md
slug: losalidirect-com
tags:
- Telephony
- Expatriates
- French Services
- Web App
- Spanish Entrepreneur
website: https://losalidirect.com/
---
