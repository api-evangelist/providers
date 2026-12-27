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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 27.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Lunoo Agentic Access
  operation_count: 2
  slug: lunoo-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://lunoo.com
  baseurl_source: declared
  description: The Best API from Lunoo — 1 operation(s) for best.
  name: Lunoo Best API
  slug: lunoo-com-best-api
- baseURL: https://lunoo.com
  baseurl_source: declared
  description: The Niches API from Lunoo — 1 operation(s) for niches.
  name: Lunoo Niches API
  slug: lunoo-com-niches-api
artifact_total: 7
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lunoo.com/page/terms
- group: agent
  href: https://artifacts.apis.io/lunoo-com/agentic-access/lunoo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lunoo-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lunoo-com/rules/lunoo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lunoo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lunoo-com/vocabulary/lunoo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lunoo-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lunoo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lunoo-com/errors/lunoo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lunoo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lunoo-com/conformance/lunoo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lunoo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lunoo-com/llms/lunoo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lunoo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/lunoo-com/mcp/lunoo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lunoo-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/lunoo-com/hosts/lunoo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lunoo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lunoo-com/vendors/lunoo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lunoo-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://lunoo.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://lunoo.com/developers
- group: auth
  href: https://artifacts.apis.io/lunoo-com/security/lunoo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lunoo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lunoo.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lunoo.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://lunoo.com/about
created: '2026-11-17'
description: Lunoo is an AI‑powered product ranking platform that provides transparent, data‑driven comparisons across a wide range of categories, including software, hardware, services, entertainment, and more. Using an automated pipeline with a frontier LLM, Lunoo continuously runs head‑to‑head comparisons, aggregates results into Elo‑style scores, and ensures each item is verified for authenticity. The goal is to help users make informed choices without relying on advertising bias, offering clear methodology, privacy policies, and contact information on its site.
image: https://lunoo.com/og/home.jpg?v=jpeg-v1
layout: provider
mcp_servers:
- description: Remote MCP server at lunoo.com.
  name: Lunoo MCP Server
  slug: lunoo-com-mcp-yml
modified: '2026-11-17'
name: Lunoo
nav: Providers
network: true
overview: 'Lunoo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Best API and Niches API. Tagged areas include Artificial Intelligence, Rankings, Comparison, Product, and Transparency.


  The Lunoo catalog on APIs.io includes 1 Spectral governance ruleset.


  Lunoo''s developer surface includes documentation and 16 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Lunoo API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: lunoo-com-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 35.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.89
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 56.0
    developer_ergonomics: 20.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/lunoo-com/lunoo-com-2026-12-08T225541.png
security:
- kind: domain-security
  name: Lunoo Domain Security
  slug: lunoo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: search
  slug: lunoo-com-search
  url: https://artifacts.apis.io/lunoo-com/skills/lunoo-com-search.md
slug: lunoo-com
tags:
- Artificial Intelligence
- Rankings
- Comparison
- Product
- Transparency
website: https://lunoo.com/
---
