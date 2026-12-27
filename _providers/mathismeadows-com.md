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
    agent_skills: partial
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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/mathismeadows-com/llms/mathismeadows-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mathismeadows-com-llms.txt
- group: other
  href: https://artifacts.apis.io/mathismeadows-com/hosts/mathismeadows-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mathismeadows-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mathismeadows-com/vendors/mathismeadows-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mathismeadows-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mathismeadows
- group: auth
  href: https://artifacts.apis.io/mathismeadows-com/security/mathismeadows-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mathismeadows-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mathismeadows.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mathismeadows.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mathismeadows.com/terms
- group: operate
  title: ''
  type: Contact
  url: https://mathismeadows.com/#contact
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mathismeadows/roamer-mcp-plugin
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on any discovered host.
  evidence:
  - status: 0
    url: https://api.mathismeadows.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Mathis Meadows is a boutique engineering, data, and application consultancy that helps teams navigate complex technical challenges. They offer high‑level engineering guidance, data insight services, and purpose‑driven application development, turning scattered data into clear insights and building small, focused tools. Their mission is to bring clarity to the terrain of technology, enabling clients to move forward with confidence and practical AI‑enhanced productivity.
layout: provider
modified: '2026-11-18'
name: Mathis Meadows
nav: Providers
network: true
overview: Mathis Meadows is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Engineering, Data, Consultancy, Application Development, and Artificial Intelligence.
random_paper: 2
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 10.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.7
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 51.8
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mathismeadows-com/mathismeadows-com-2026-12-08T230330.png
security:
- kind: domain-security
  name: Mathis Meadows Domain Security
  slug: mathismeadows-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: mathismeadows-com
tags:
- Engineering
- Data
- Consultancy
- Application Development
- Artificial Intelligence
website: https://mathismeadows.com/
---
