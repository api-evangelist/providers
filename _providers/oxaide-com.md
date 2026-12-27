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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to Oxaide's public data guides and tools listed under the Guides section.
  name: Oxaide Guides API
  slug: oxaide-guides-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/oxaide-com/llms/oxaide-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oxaide-com-llms.txt
- group: other
  href: https://artifacts.apis.io/oxaide-com/hosts/oxaide-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oxaide-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/oxaide-com/vendors/oxaide-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oxaide-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://oxaide.com/guides
- group: auth
  href: https://artifacts.apis.io/oxaide-com/security/oxaide-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oxaide-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oxaide.com/
- group: build
  title: ''
  type: Tools
  url: https://oxaide.com/tools/
- group: docs
  title: ''
  type: Guides
  url: https://oxaide.com/guides/
coverage:
  checked: '2026-11-20'
  detail: Documentation pages are public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://oxaide.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Oxaide Research provides free Singapore company verification tools and data guides. It offers UEN checks, GST verification, trademark searches, and various transport and business datasets, all without signup or payment. The site aggregates public register information to help users assess company legitimacy and access public data.
image: https://oxaide.com/og-research.jpg
layout: provider
modified: '2026-11-20'
name: Oxaide Research
nav: Providers
network: true
overview: 'Oxaide Research is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company Verification, Singapore registers, Transport data, Guides, and AI Desk.


  Oxaide Research''s developer surface includes documentation, tooling, and 6 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oxaide Research Domain Security
  slug: oxaide-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oxaide-com
tags:
- Company Verification
- Singapore registers
- Transport data
- Guides
- AI Desk
website: https://oxaide.com/
---
