---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: open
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
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'A public remote Model Context Protocol server (streamable HTTP, JSON-RPC 2.0) giving AI assistants read-only lookup of the site published pages: find_games searches game, studio and collection page ti'
  name: Animal Slots MCP Server
  slug: animal-slots-mcp-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/animal-slots-uk/rate-limits/animal-slots-uk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/animal-slots-uk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/animal-slots-uk/plans/animal-slots-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/animal-slots-uk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/animal-slots-uk/conventions/animal-slots-uk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/animal-slots-uk-conventions.yml
- group: agent
  href: https://artifacts.apis.io/animal-slots-uk/llms/animal-slots-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/animal-slots-uk-llms.txt
- group: other
  href: https://artifacts.apis.io/animal-slots-uk/hosts/animal-slots-uk-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/animal-slots-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/animal-slots-uk/vendors/animal-slots-uk-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/animal-slots-uk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/animal-slots-uk/security/animal-slots-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/animal-slots-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://animal-slots.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://animal-slots.uk/mcp-server/
- group: operate
  title: ''
  type: Support
  url: https://animal-slots.uk/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://animal-slots.uk/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://animal-slots.uk/terms-of-service/
created: '2026-12-24'
description: Animal Slots (animal-slots.uk) is an independent UK-facing editorial reference site that reviews and compares animal-themed online slots and crash games by volatility, maximum win multiples, RTP, reels and bonus mechanics. It is not a casino and takes no bets or deposits; some casino links are paid partner links. It publishes an llms.txt index and a free, keyless, read-only remote MCP server that lets AI assistants search and retrieve its published game reviews and collections.
layout: provider
mcp_servers:
- description: Remote MCP server at animal-slots.uk over streamable HTTP; 3 tools listed.
  name: Animal Slots MCP server
  slug: animal-slots-uk
modified: '2026-12-24'
name: Animal Slots
nav: Providers
network: true
overview: 'Animal Slots is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Online Slots, Reviews, and MCP.


  Animal Slots'' developer surface includes documentation, support, and 10 more developer resources.'
plans:
- name: Animal Slots Plans Pricing
  plan_count: 1
  slug: animal-slots-uk-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Animal Slots Rate Limits
  slug: animal-slots-uk-rate-limits
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 19.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.09
  coverage:
    artifact_dirs: 12
    catalog_earned: 51.0
    catalog_earned_first_party: 16.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 71.7
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Animal Slots Authentication
  slug: animal-slots-uk-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Animal Slots Domain Security
  slug: animal-slots-uk-domain-security
  summary_line: TLSv1.3
slug: animal-slots-uk
tags:
- Company
- Gaming
- Online Slots
- Reviews
- MCP
- AI Agents
- Gambling
- Content
website: https://animal-slots.uk/
---
