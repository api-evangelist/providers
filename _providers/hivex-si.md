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
  band: human-only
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
    mcp_registry_listing: na
    mcp_server: false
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
  score: 2.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Hivex Agentic Access
  operation_count: 1
  slug: hivex-si-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Read‑only API for checking .si domain availability and listing premium domains.
  name: Hivex API
  slug: hivex-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/hivex-si/agentic-access/hivex-si-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hivex-si-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hivex-si/rules/hivex-si-rules.yml
  title: ''
  type: Spectral
  url: rules/hivex-si-rules.yml
- group: design
  href: https://artifacts.apis.io/hivex-si/errors/hivex-si-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hivex-si-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hivex-si/conformance/hivex-si-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hivex-si-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hivex-si/llms/hivex-si-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hivex-si-llms.txt
- group: other
  href: https://artifacts.apis.io/hivex-si/hosts/hivex-si-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hivex-si-hosts.yml
- group: other
  href: https://artifacts.apis.io/hivex-si/vendors/hivex-si-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hivex-si-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://hivex.si/guides/domain-scams
- group: auth
  href: https://artifacts.apis.io/hivex-si/security/hivex-si-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hivex-si-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hivex.si/
- group: docs
  title: ''
  type: APIReference
  url: https://hivex.si/api
- group: docs
  title: ''
  type: OpenAPI
  url: https://hivex.si/openapi.json
created: '2026-11-11'
description: Hivex provides a marketplace for premium .si domain names, focusing on short, brandable names ideal for AI and software projects. The site offers free tools to check domain availability, search short .si names, and purchase premium domains securely via AtomPay. It also supplies a free JSON API for domain availability checks without authentication, supporting developers and AI agents.
image: https://hivex.si/og/site.jpg
layout: provider
modified: '2026-11-11'
name: Hivex
nav: Providers
network: true
overview: 'Hivex is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Domain, Marketplace, Artificial Intelligence, Software, and Premium.


  The Hivex catalog on APIs.io includes 1 Spectral governance ruleset.


  Hivex''s developer surface includes documentation, API reference, and 10 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Hivex API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: hivex-si-rules
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 12.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.53
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hivex-si/hivex-si-2026-12-08T214815.png
security:
- kind: domain-security
  name: Hivex Domain Security
  slug: hivex-si-domain-security
  summary_line: DMARC
slug: hivex-si
tags:
- Domain
- Marketplace
- Artificial Intelligence
- Software
- Premium
website: https://hivex.si/
---
