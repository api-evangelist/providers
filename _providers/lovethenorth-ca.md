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
    agent_skills: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Love the North Agentic Access
  operation_count: 3
  slug: lovethenorth-ca-agentic-access
  summary_line: 3 operations
api_count: 0
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/lovethenorth-ca/agentic-access/lovethenorth-ca-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lovethenorth-ca-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lovethenorth-ca/rules/lovethenorth-ca-rules.yml
  title: ''
  type: Spectral
  url: rules/lovethenorth-ca-rules.yml
- group: design
  href: https://artifacts.apis.io/lovethenorth-ca/json-ld/lovethenorth-ca-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lovethenorth-ca-context.jsonld
- group: design
  href: https://artifacts.apis.io/lovethenorth-ca/vocabulary/lovethenorth-ca-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lovethenorth-ca-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lovethenorth-ca/data-model/lovethenorth-ca-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lovethenorth-ca-data-model.yml
- group: design
  href: https://artifacts.apis.io/lovethenorth-ca/errors/lovethenorth-ca-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lovethenorth-ca-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lovethenorth-ca/conformance/lovethenorth-ca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lovethenorth-ca-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lovethenorth-ca/llms/lovethenorth-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lovethenorth-ca-llms.txt
- group: agent
  href: https://artifacts.apis.io/lovethenorth-ca/mcp/lovethenorth-ca-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lovethenorth-ca-mcp.yml
- group: other
  href: https://artifacts.apis.io/lovethenorth-ca/hosts/lovethenorth-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lovethenorth-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/lovethenorth-ca/vendors/lovethenorth-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lovethenorth-ca-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lovethenorth.ca/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lovethenorth.ca/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://lovethenorth.ca/blog
- group: auth
  href: https://artifacts.apis.io/lovethenorth-ca/security/lovethenorth-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lovethenorth-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lovethenorth.ca/
coverage:
  checked: '2026-11-17'
  detail: The site provides media content but no developer API or documentation is available.
  evidence:
  - status: 200
    url: https://lovethenorth.ca/
  reason: tenant-only
  state: none
created: '2026-11-17'
description: Love the North is a community-driven media platform focused on Northern Ontario, offering video podcasts, local stories, and news. It provides a space for businesses, non‑profits, and individuals to share regional perspectives, fostering engagement and awareness across the North. The site hosts podcasts, articles, and community updates, emphasizing local voices and issues.
jsonld:
- class_count: 1
  name: Lovethenorth Ca Context
  property_count: 23
  slug: lovethenorth-ca-context
layout: provider
mcp_servers:
- description: Remote MCP server at lovethenorth.ca.
  name: Love the North MCP Server
  slug: lovethenorth-ca-mcp-yml
modified: '2026-11-17'
name: Love the North
nav: Providers
network: true
overview: 'Love the North is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Media, Community, Podcasts, Northern Ontario, and Local News.


  The Love the North catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Love the North''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Love the North API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: lovethenorth-ca-rules
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 15.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.22
  coverage:
    artifact_dirs: 17
    catalog_earned: 38.8
    catalog_earned_first_party: 0.0
    catalog_gap: 76.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 12.7
    developer_ergonomics: 2.3
    discoverability: 55.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lovethenorth-ca/lovethenorth-ca-2026-12-08T225418.png
security:
- kind: domain-security
  name: Love the North Domain Security
  slug: lovethenorth-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lovethenorth-ca
tags:
- Media
- Community
- Podcasts
- Northern Ontario
- Local News
website: https://lovethenorth.ca/
---
