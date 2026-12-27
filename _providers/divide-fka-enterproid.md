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
- description: Divide provides a platform for enterprise data integration and workflow automation, but no public developer program or API documentation was found.
  name: Divide API
  slug: divide-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/divide-fka-enterproid/hosts/divide-fka-enterproid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/divide-fka-enterproid-hosts.yml
- group: auth
  href: https://artifacts.apis.io/divide-fka-enterproid/security/divide-fka-enterproid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/divide-fka-enterproid-domain-security.yml
coverage:
  checked: '2026-11-29'
  detail: The company website http://divide.com provides no public API documentation or developer portal.
  evidence:
  - status: 200
    url: http://divide.com
  reason: no-developer-program
  state: none
created: '2026-11-29'
description: Divide (formerly Enterproid) is a venture‑backed technology company focused on providing innovative solutions for enterprise data integration and workflow automation. The company emerged from the VC portfolio of boldstart‑ventures and aims to simplify complex API orchestration for developers and businesses. While public details are limited, Divide positions itself as a platform for building, managing, and scaling API‑centric services, targeting both startups and large enterprises seeking to streamline their digital operations.
layout: provider
modified: '2026-11-29'
name: Divide (fka Enterproid)
nav: Providers
network: true
overview: Divide (fka Enterproid) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Integration, Automation, and Enterprise.
random_paper: 29
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.36
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Divide (fka Enterproid) Domain Security
  slug: divide-fka-enterproid-domain-security
  summary_line: DMARC
slug: divide-fka-enterproid
tags:
- Company
- Integration
- Automation
- Enterprise
---
