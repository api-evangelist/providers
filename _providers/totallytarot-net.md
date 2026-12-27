---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Totally Tarot Agentic Access
  operation_count: 1
  slug: totallytarot-net-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Public calculation API providing birth charts, calendar conversion, panchang, moon phases, eclipses, retrogrades and tarot birth cards.
  name: Totally Tarot Public Calculation API
  slug: totally-tarot-public-calculation-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/totallytarot-net/agentic-access/totallytarot-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/totallytarot-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/totallytarot-net/rules/totallytarot-net-rules.yml
  title: ''
  type: Spectral
  url: rules/totallytarot-net-rules.yml
- group: agent
  href: https://artifacts.apis.io/totallytarot-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/totallytarot-net/authentication/totallytarot-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/totallytarot-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/totallytarot-net/conformance/totallytarot-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/totallytarot-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/totallytarot-net/llms/totallytarot-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/totallytarot-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/totallytarot-net/mcp/totallytarot-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/totallytarot-net-mcp.yml
- group: other
  href: https://artifacts.apis.io/totallytarot-net/hosts/totallytarot-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/totallytarot-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/totallytarot-net/vendors/totallytarot-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/totallytarot-net-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://totallytarot.net/app/login
- group: start
  title: ''
  type: GettingStarted
  url: https://totallytarot.net/library/developers/ai-assistant-setup
- group: docs
  title: ''
  type: APIReference
  url: https://totallytarot.net/library/developers/api-guide
- group: auth
  href: https://artifacts.apis.io/totallytarot-net/security/totallytarot-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/totallytarot-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://totallytarot.net/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://totallytarot.net/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://totallytarot.net/terms
- group: company
  title: ''
  type: Blog
  url: https://totallytarot.net/blog
- group: operate
  title: ''
  type: Support
  url: https://totallytarot.net/app/support
created: '2026-11-26'
description: Totally Tarot provides free tarot card readings and personalized birth charts across multiple traditions (Western, Vedic, Chinese, Maya). Users can draw cards, explore daily guidance, and generate detailed astrological charts powered by the Astronomy Engine, all for entertainment purposes without subscription requirements.
image: https://totallytarot.net/assets/images/header-banner-cropped.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at totallytarot.net.
  name: Totally Tarot MCP Server
  slug: totallytarot-net-mcp-yml
modified: '2026-11-26'
name: Totally Tarot
nav: Providers
network: true
overview: 'Totally Tarot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Tarot, Astrology, Birth Chart, and Entertainment.


  The Totally Tarot catalog on APIs.io includes 1 Spectral governance ruleset.


  Totally Tarot''s developer surface includes authentication, getting-started guide, API reference, engineering blog, support, and 13 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Totally Tarot API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: totallytarot-net-rules
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 22.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.06
  coverage:
    artifact_dirs: 15
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.0
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.1
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Totally Tarot Authentication
  slug: totallytarot-net-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Totally Tarot Domain Security
  slug: totallytarot-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: public-api
  slug: totallytarot-net-public-api
  url: https://artifacts.apis.io/totallytarot-net/skills/totallytarot-net-public-api.md
slug: totallytarot-net
tags:
- Tarot
- Astrology
- Birth Chart
- Entertainment
website: https://totallytarot.net/
---
