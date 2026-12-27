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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
- baseURL: https://socialcasinoindex.com
  baseurl_source: declared
  description: 'Social Casino Index publishes one toplist of US social and sweepstakes casinos. It compares free signup Sweeps Coins, first-purchase offers, daily rewards, payout times and redemption minimums. Every '
  name: Social Casino Index API API
  slug: social-casino-index-api-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/socialcasinoindex-com/rules/socialcasinoindex-com-rules.yml
  title: ''
  type: Spectral
  url: rules/socialcasinoindex-com-rules.yml
- group: design
  href: https://artifacts.apis.io/socialcasinoindex-com/json-ld/socialcasinoindex-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/socialcasinoindex-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/socialcasinoindex-com/vocabulary/socialcasinoindex-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/socialcasinoindex-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/socialcasinoindex-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/socialcasinoindex-com/data-model/socialcasinoindex-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/socialcasinoindex-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/socialcasinoindex-com/conformance/socialcasinoindex-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/socialcasinoindex-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/socialcasinoindex-com/llms/socialcasinoindex-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/socialcasinoindex-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/socialcasinoindex-com/mcp/socialcasinoindex-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/socialcasinoindex-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/socialcasinoindex-com/hosts/socialcasinoindex-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/socialcasinoindex-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/socialcasinoindex-com/vendors/socialcasinoindex-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/socialcasinoindex-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/socialcasinoindex-com/security/socialcasinoindex-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socialcasinoindex-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://socialcasinoindex.com/
- group: other
  title: ''
  type: Description
  url: https://socialcasinoindex.com/about/
- group: docs
  title: ''
  type: Documentation
  url: https://socialcasinoindex.com/guides/
- group: docs
  title: ''
  type: APIReference
  url: https://socialcasinoindex.com/data/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://socialcasinoindex.com/privacy/
- group: other
  title: ''
  type: Disclaimer
  url: https://socialcasinoindex.com/disclaimer/
created: '2026-11-24'
description: Social Casino Index provides a comparison of social casino bonuses, free sweepstakes coins, purchase deals, cash‑out terms and redemption times for various social casino operators. It lists daily checks, state availability and details such as payout processing times for users in the United States.
image: https://socialcasinoindex.com/assets/social-card.jpg
json_schemas:
- name: Toplist
  property_count: 14
  slug: socialcasinoindex-com-toplist
jsonld:
- class_count: 4
  name: Socialcasinoindex Com Context
  property_count: 38
  slug: socialcasinoindex-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.socialcasinoindex.com.
  name: Social Casino Index MCP Server
  slug: socialcasinoindex-com-mcp-yml
modified: '2026-11-24'
name: Social Casino Index
nav: Providers
network: true
overview: 'Social Casino Index publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: API API. Tagged areas include Social Casino, Bonuses, Daily Rewards, Sweepstakes Coins, and Redemption Times.


  The Social Casino Index catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Social Casino Index''s developer surface includes documentation, API reference, and 15 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Social Casino Index API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: socialcasinoindex-com-rules
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 29.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.07
  coverage:
    artifact_dirs: 18
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 54.6
    developer_ergonomics: 18.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.1
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Social Casino Index Domain Security
  slug: socialcasinoindex-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: get-top-social-casinos
  slug: socialcasinoindex-com-get-top-social-casinos
  url: https://artifacts.apis.io/socialcasinoindex-com/skills/socialcasinoindex-com-get-top-social-casinos.md
slug: socialcasinoindex-com
tags:
- Social Casino
- Bonuses
- Daily Rewards
- Sweepstakes Coins
- Redemption Times
website: https://socialcasinoindex.com/
---
