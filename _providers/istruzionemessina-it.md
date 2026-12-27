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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 13.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Istruzione Messina Agentic Access
  operation_count: 1
  slug: istruzionemessina-it-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Read-only discovery and analysis of published posts, pages, and products.
  name: Public Content API
  slug: public-content
artifact_total: 5
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://istruzionemessina.it/en/terms-and-conditions/
- group: agent
  href: https://artifacts.apis.io/istruzionemessina-it/agentic-access/istruzionemessina-it-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/istruzionemessina-it-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/istruzionemessina-it/rules/istruzionemessina-it-rules.yml
  title: ''
  type: Spectral
  url: rules/istruzionemessina-it-rules.yml
- group: design
  href: https://artifacts.apis.io/istruzionemessina-it/conformance/istruzionemessina-it-conformance.yml
  title: ''
  type: Conformance
  url: conformance/istruzionemessina-it-conformance.yml
- group: agent
  href: https://artifacts.apis.io/istruzionemessina-it/llms/istruzionemessina-it-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/istruzionemessina-it-llms.txt
- group: agent
  href: https://artifacts.apis.io/istruzionemessina-it/mcp/istruzionemessina-it-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/istruzionemessina-it-mcp.yml
- group: agent
  href: https://artifacts.apis.io/istruzionemessina-it/well-known/istruzionemessina-it-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/istruzionemessina-it-well-known.yml
- group: other
  href: https://artifacts.apis.io/istruzionemessina-it/hosts/istruzionemessina-it-hosts.yml
  title: ''
  type: Hosts
  url: hosts/istruzionemessina-it-hosts.yml
- group: other
  href: https://artifacts.apis.io/istruzionemessina-it/vendors/istruzionemessina-it-vendors.yml
  title: ''
  type: Vendors
  url: vendors/istruzionemessina-it-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://istruzionemessina.it/blog/
- group: auth
  href: https://artifacts.apis.io/istruzionemessina-it/security/istruzionemessina-it-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/istruzionemessina-it-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://istruzionemessina.it/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://istruzionemessina.it/privacy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://istruzionemessina.it/.well-known/agent-skills/index.json
created: '2026-11-12'
description: Istruzione Messina offers a comprehensive suite of spiritual and numerology services, including dream interpretation, angel numbers, chakra guidance, and personalized matrix destiny readings. The Italian‑language site provides calculators, ebooks, and a shop for spiritual products, aiming to help users explore personal development through numerology, astrology, and esoteric traditions.
layout: provider
mcp_servers:
- description: Remote MCP server at istruzionemessina.it.
  name: Istruzione Messina MCP Server
  slug: istruzionemessina-it-mcp-yml
modified: '2026-11-12'
name: Istruzione Messina
nav: Providers
network: true
overview: 'Istruzione Messina is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Spirituality, Numerology, Astrology, Personal Development, and Italian.


  The Istruzione Messina catalog on APIs.io includes 1 Spectral governance ruleset.


  Istruzione Messina''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Istruzione Messina API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: istruzionemessina-it-rules
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 15.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.35
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 81.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/istruzionemessina-it/istruzionemessina-it-2026-12-08T221410.png
security:
- kind: domain-security
  name: Istruzione Messina Domain Security
  slug: istruzionemessina-it-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: istruzionemessina-it
tags:
- Spirituality
- Numerology
- Astrology
- Personal Development
- Italian
website: https://istruzionemessina.it/
---
