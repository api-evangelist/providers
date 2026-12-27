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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Kingan Logic Agentic Access
  operation_count: 1
  slug: kinganlogic-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://kinganlogic.com
  baseurl_source: declared
  description: The Research API from Kingan Logic — 1 operation(s) for research.
  name: Kingan Logic Research API
  slug: kinganlogic-com-research-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/kinganlogic-com/agentic-access/kinganlogic-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kinganlogic-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kinganlogic-com/rules/kinganlogic-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kinganlogic-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kinganlogic-com/conformance/kinganlogic-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kinganlogic-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kinganlogic-com/well-known/kinganlogic-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kinganlogic-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kinganlogic-com/hosts/kinganlogic-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kinganlogic-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kinganlogic-com/vendors/kinganlogic-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kinganlogic-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kinganlogic-com/security/kinganlogic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kinganlogic-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kinganlogic.com/
created: '2026-11-13'
description: Kingan Logic provides decision infrastructure and applied intelligence solutions that detect meaningful patterns in real-world signals while preserving evidence, state, and authority. Their systems support pattern intelligence for AI evaluation, asset management, logistics, disaster risk, and more, emphasizing responsible, governed decision-making and transparent evidence handling across complex workflows.
image: https://kinganlogic.com/assets/kingan-logic-social.jpg
layout: provider
modified: '2026-11-13'
name: Kingan Logic
nav: Providers
network: true
overview: 'Kingan Logic publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Research API. Tagged areas include Artificial Intelligence, Decision Infrastructure, Applied-Intelligence, Pattern Intelligence, and Asset Management.


  The Kingan Logic catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Kingan Logic API Rules
  rule_count: 24
  severity_counts:
    error: 22
    hint: 0
    info: 1
    warn: 1
  slug: kinganlogic-com-rules
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    base: 21.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.56
  coverage:
    artifact_dirs: 12
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 48.0
    developer_ergonomics: 0.0
    discoverability: 76.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/kinganlogic-com/kinganlogic-com-2026-12-08T222838.png
security:
- kind: domain-security
  name: Kingan Logic Domain Security
  slug: kinganlogic-com-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: kinganlogic-com
tags:
- Artificial Intelligence
- Decision Infrastructure
- Applied-Intelligence
- Pattern Intelligence
- Asset Management
- Logistics
website: https://kinganlogic.com/
---
