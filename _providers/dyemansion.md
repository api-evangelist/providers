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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: No public machine‑readable API contract discovered; documentation pages return HTML without OpenAPI/AsyncAPI/GraphQL specifications.
  name: DyeMansion API
  slug: dyemansion-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/dyemansion/llms/dyemansion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dyemansion-llms.txt
- group: agent
  href: https://artifacts.apis.io/dyemansion/well-known/dyemansion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dyemansion-well-known.yml
- group: other
  href: https://artifacts.apis.io/dyemansion/hosts/dyemansion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dyemansion-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://dyemansion.com/register-amt-system/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dyemansion.com/de/datenschutz/
- group: other
  title: ''
  type: Leadership
  url: https://dyemansion.com/about-us/team/
- group: auth
  href: https://artifacts.apis.io/dyemansion/security/dyemansion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dyemansion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dyemansion.com/
coverage:
  checked: '2026-12-01'
  detail: OpenAPI endpoint returned HTML page instead of a machine‑readable spec.
  evidence:
  - status: 200
    url: https://campus.dyemansion.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: DyeMansion is a leading 3D printing post‑processing company that provides a full suite of finishing services, including cleaning, surfacing, coloring, and advanced finishing solutions for a wide range of industries such as consumer goods, healthcare, automotive, and aerospace. Their technology enables factories to transform 3D‑printed parts into market‑ready products with high quality and efficiency, supporting both low‑volume prototyping and high‑volume production.
image: https://dyemansion.com/wp-content/uploads/2024/01/dyemansion-team-2025-Copy.png
layout: provider
modified: '2026-11-30'
name: DyeMansion
nav: Providers
network: true
overview: 'DyeMansion is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Printing, Post-Processing, Manufacturing, and Fintech.


  DyeMansion''s developer surface includes signup flow and 7 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 10.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.89
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DyeMansion Domain Security
  slug: dyemansion-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dyemansion
tags:
- Company
- 3D Printing
- Post-Processing
- Manufacturing
- Fintech
website: https://dyemansion.com/
---
