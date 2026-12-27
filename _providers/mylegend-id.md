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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: SR3H LTD Agentic Access
  operation_count: 5
  slug: mylegend-id-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://mylegend.id
  baseurl_source: declared
  description: The People API from SR3H LTD — 4 operation(s) for people.
  name: SR3H LTD People API
  slug: mylegend-id-people-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/mylegend-id/agentic-access/mylegend-id-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mylegend-id-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mylegend-id/rules/mylegend-id-rules.yml
  title: ''
  type: Spectral
  url: rules/mylegend-id-rules.yml
- group: agent
  href: https://artifacts.apis.io/mylegend-id/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mylegend-id/errors/mylegend-id-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mylegend-id-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mylegend-id/conformance/mylegend-id-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mylegend-id-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mylegend-id/llms/mylegend-id-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mylegend-id-llms.txt
- group: agent
  href: https://artifacts.apis.io/mylegend-id/mcp/mylegend-id-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mylegend-id-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mylegend-id/well-known/mylegend-id-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mylegend-id-well-known.yml
- group: other
  href: https://artifacts.apis.io/mylegend-id/hosts/mylegend-id-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mylegend-id-hosts.yml
- group: other
  href: https://artifacts.apis.io/mylegend-id/vendors/mylegend-id-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mylegend-id-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mylegend.id/terms
- group: operate
  title: ''
  type: Support
  url: https://mylegend.id/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mylegend.id/privacy
- group: auth
  href: https://artifacts.apis.io/mylegend-id/security/mylegend-id-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mylegend-id-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mylegend.id/
created: '2026-11-18'
description: MyLegend by SR3H LTD (sr3h.uk) provides personal profiles and rich cards powered by AI agents. Users can create and control their own legend, publish approved information, and interact via an agent that answers questions. The platform emphasizes privacy, owner‑approved content, and customizable rules, offering a social networking application for individuals and professionals to showcase their identity and automate responses.
image: https://mylegend.id/mylegend-wordmark-source.png
layout: provider
mcp_servers:
- description: Remote MCP server at mylegend.id.
  name: SR3H LTD MCP Server
  slug: mylegend-id-mcp-yml
modified: '2026-11-18'
name: SR3H LTD
nav: Providers
network: true
overview: 'SR3H LTD publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: People API. Tagged areas include Company.


  The SR3H LTD catalog on APIs.io includes 1 Spectral governance ruleset.


  SR3H LTD''s developer surface includes support and 14 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: SR3H LTD API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: mylegend-id-rules
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.93
  coverage:
    artifact_dirs: 16
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 49.3
    developer_ergonomics: 10.9
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: unknown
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
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: SR3H LTD Domain Security
  slug: mylegend-id-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-public-profile
  slug: mylegend-id-get-public-profile
  url: https://artifacts.apis.io/mylegend-id/skills/mylegend-id-get-public-profile.md
slug: mylegend-id
tags:
- Company
website: https://mylegend.id/
---
