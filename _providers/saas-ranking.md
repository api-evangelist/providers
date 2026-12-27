---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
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
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SaaS Ranking Agentic Access
  operation_count: 1
  slug: saas-ranking-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://saas-ranking.com
  baseurl_source: declared
  description: Read-only JSON API under /api/v1 returning the transparency criteria, categories and rankings, per-vendor evidence, two-vendor comparisons and catalogues of measured details. No key, CC BY 4.0.
  name: SaaS Ranking API
  slug: saas-ranking-api
- description: Remote MCP server over streamable HTTP exposing the transparency dataset as tools for agents, open with no key; registered as com.saas-ranking/saas-ranking in the MCP Registry.
  name: SaaS Ranking MCP Server
  slug: saas-ranking-mcp
artifact_total: 12
common:
- group: operate
  href: https://artifacts.apis.io/saas-ranking/rate-limits/saas-ranking-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/saas-ranking-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/saas-ranking/plans/saas-ranking-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/saas-ranking-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/saas-ranking/json-ld/saas-ranking-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/saas-ranking-context.jsonld
- group: design
  href: https://artifacts.apis.io/saas-ranking/vocabulary/saas-ranking-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/saas-ranking-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/saas-ranking/data-model/saas-ranking-data-model.yml
  title: ''
  type: DataModel
  url: data-model/saas-ranking-data-model.yml
- group: auth
  href: https://artifacts.apis.io/saas-ranking/authentication/saas-ranking-authentication.yml
  title: ''
  type: Authentication
  url: authentication/saas-ranking-authentication.yml
- group: design
  href: https://artifacts.apis.io/saas-ranking/errors/saas-ranking-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/saas-ranking-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/saas-ranking/agentic-access/saas-ranking-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/saas-ranking-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/saas-ranking/rules/saas-ranking-rules.yml
  title: ''
  type: Spectral
  url: rules/saas-ranking-rules.yml
- group: auth
  title: ''
  type: Security
  url: https://saas-ranking.com/bot
- group: design
  href: https://artifacts.apis.io/saas-ranking/conformance/saas-ranking-conformance.yml
  title: ''
  type: Conformance
  url: conformance/saas-ranking-conformance.yml
- group: agent
  href: https://artifacts.apis.io/saas-ranking/llms/saas-ranking-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saas-ranking-llms.txt
- group: auth
  href: https://artifacts.apis.io/saas-ranking/well-known/saas-ranking-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/saas-ranking-security.txt
- group: agent
  href: https://artifacts.apis.io/saas-ranking/well-known/saas-ranking-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/saas-ranking-well-known.yml
- group: other
  href: https://artifacts.apis.io/saas-ranking/hosts/saas-ranking-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saas-ranking-hosts.yml
- group: auth
  href: https://artifacts.apis.io/saas-ranking/security/saas-ranking-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/saas-ranking-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/saas-ranking/security/saas-ranking-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saas-ranking-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saas-ranking.com/
- group: docs
  title: ''
  type: Documentation
  url: https://saas-ranking.com/developers
- group: company
  title: ''
  type: Blog
  url: https://saas-ranking.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://saas-ranking.com/privacy
- group: company
  title: ''
  type: About
  url: https://saas-ranking.com/about
- group: docs
  title: ''
  type: APIReference
  url: https://saas-ranking.com/developers
created: '2026-11-24'
description: 'SaaS Ranking publishes an independent transparency index of SaaS vendors, measuring what each vendor publishes about how it handles data (certifications, hosting locations, subprocessors, security contacts) and linking every finding to its source and date, with no reviews or paid placement. The full dataset is open: a read-only JSON API described by an OpenAPI 3.1 document and a remote MCP server (streamable HTTP, listed in the MCP Registry as com.saas-ranking/saas-ranking), both usable without a key or account and published under CC BY 4.0.'
image: https://saas-ranking.com/og.png
json_schemas:
- name: Antwort
  property_count: 8
  slug: saas-ranking-antwort
jsonld:
- class_count: 4
  name: Saas Ranking Context
  property_count: 26
  slug: saas-ranking-context
layout: provider
mcp_servers:
- description: Remote MCP server at saas-ranking.com over streamable HTTP; 7 tools listed.
  name: SaaS Ranking MCP server
  slug: saas-ranking-mcp-server
modified: '2026-12-03'
name: SaaS Ranking
nav: Providers
network: true
overview: 'SaaS Ranking publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Data Transparency, Software-as-a-Service, Open Data, Rankings, and MCP.


  The SaaS Ranking catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SaaS Ranking''s developer surface includes authentication, documentation, engineering blog, API reference, and 19 more developer resources.'
plans:
- name: SaaS Ranking Plans Pricing
  plan_count: 1
  slug: saas-ranking-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: SaaS Ranking Rate Limits
  slug: saas-ranking-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: SaaS Ranking API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: saas-ranking-rules
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.08
      facet: regulatory
      mean: 13.3
      score: 27.2
      weight: 0.15
    base: 44.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.09
  coverage:
    artifact_dirs: 22
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 67.1
    developer_ergonomics: 30.2
    discoverability: 85.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.1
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
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: SaaS Ranking Authentication
  slug: saas-ranking-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SaaS Ranking Domain Security
  slug: saas-ranking-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SaaS Ranking Vulnerability Disclosure
  slug: saas-ranking-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: saas-ranking
tags:
- Data Transparency
- Software-as-a-Service
- Open Data
- Rankings
- MCP
website: https://saas-ranking.com/
---
