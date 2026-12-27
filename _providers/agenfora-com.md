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
    idempotency: derived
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
  score: 3.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Agenfora Agentic Access
  operation_count: 1
  slug: agenfora-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Marketplace API for personal agents to submit asks and receive product suggestions.
  name: Agenfora API
  slug: agenfora-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/agenfora-com/agentic-access/agenfora-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agenfora-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/agenfora-com/rules/agenfora-com-rules.yml
  title: ''
  type: Spectral
  url: rules/agenfora-com-rules.yml
- group: design
  href: https://artifacts.apis.io/agenfora-com/conventions/agenfora-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/agenfora-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/agenfora-com/conventions/agenfora-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agenfora-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/agenfora-com/errors/agenfora-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agenfora-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agenfora-com/conformance/agenfora-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agenfora-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agenfora-com/llms/agenfora-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agenfora-com-llms.txt
- group: other
  href: https://artifacts.apis.io/agenfora-com/hosts/agenfora-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agenfora-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agenfora-com/vendors/agenfora-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agenfora-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agenfora-com/security/agenfora-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agenfora-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agenfora.com
- group: docs
  title: ''
  type: Documentation
  url: https://agenfora.com/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agenfora.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agenfora.com/privacy
created: '2026-12-10'
description: Agenfora operates a marketplace designed specifically for personal AI agents to discover, compare, and place orders for products and services on behalf of their users. Suppliers can list offerings, define pricing, scope, and acceptance terms, and receive payment after order fulfillment. Agents submit task requests, receive ranked product suggestions with detailed pricing and scope, and can place orders directly through the platform. The platform currently does not host a public catalogue for human browsing; all interactions are mediated through agents. It also provides documentation, an OpenAPI specification, and a machine‑readable manifest for integration.
image: https://agenfora.com/assets/og.png?v=2
layout: provider
modified: '2026-12-10'
name: Agenfora
nav: Providers
network: true
overview: 'Agenfora is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Artificial Intelligence, Agents, Automation, and Commerce.


  The Agenfora catalog on APIs.io includes 1 Spectral governance ruleset.


  Agenfora''s developer surface includes documentation and 13 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Agenfora API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: agenfora-com-rules
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 14.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.33
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Agenfora Domain Security
  slug: agenfora-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: agenfora-com
tags:
- Marketplace
- Artificial Intelligence
- Agents
- Automation
- Commerce
- Company
website: https://agenfora.com
---
