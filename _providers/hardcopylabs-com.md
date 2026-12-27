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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/hardcopylabs-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/hardcopylabs-com/hosts/hardcopylabs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hardcopylabs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hardcopylabs-com/vendors/hardcopylabs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hardcopylabs-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hardcopylabs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hardcopylabs.com/privacy
- group: auth
  href: https://artifacts.apis.io/hardcopylabs-com/security/hardcopylabs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hardcopylabs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hardcopylabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://hardcopylabs.com/#specs
- group: start
  title: ''
  type: GettingStarted
  url: https://hardcopylabs.com/#how
- group: commercial
  title: ''
  type: Pricing
  url: https://hardcopylabs.com/#pricing
- group: operate
  title: ''
  type: Support
  url: https://hardcopylabs.com/contact
coverage:
  checked: '2026-11-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found after probing known API hosts.
  evidence:
  - status: 0
    url: https://api.hardcopylabs.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: HardCopy Labs provides a small US‑based 3D‑print farm that can be accessed through AI assistants like Claude or ChatGPT. Users describe or upload a part, receive a price, and the service prints and ships the item via UPS. The platform connects to remote MCP servers and offers a free connector URL for integration.
image: https://hardcopylabs.com/og.png
layout: provider
modified: '2026-11-10'
name: HardCopy Labs
nav: Providers
network: true
overview: 'HardCopy Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include 3D Printing, AI Integration, Manufacturing, E-Commerce, and Small Business.


  HardCopy Labs'' developer surface includes documentation, getting-started guide, pricing, support, and 7 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.09
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 21.4
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.1
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hardcopylabs-com/hardcopylabs-com-2026-12-08T213917.png
security:
- kind: domain-security
  name: HardCopy Labs Domain Security
  slug: hardcopylabs-com-domain-security
  summary_line: TLSv1.3
slug: hardcopylabs-com
tags:
- 3D Printing
- AI Integration
- Manufacturing
- E-Commerce
- Small Business
website: https://hardcopylabs.com/
---
