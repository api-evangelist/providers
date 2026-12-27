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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/usecandor-ai/hosts/usecandor-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/usecandor-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/usecandor-ai/vendors/usecandor-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/usecandor-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/usecandor-ai/security/usecandor-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usecandor-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.usecandor.ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/candortechnologies
created: '2026-12-24'
description: Candor is a San Francisco GovTech startup from Y Combinator's Winter 2025 batch, founded in 2025, that helps defense, energy, biotech and other deeptech startups win US government funding such as SBIR and STTR awards. Its AI platform matches companies with funding opportunities from SAM.gov, Grants.gov and DSIP, drafts proposals from a company's existing documents, and runs compliance checks and an AI red-team review against agency-specific formatting and evaluation criteria. As of 2026-12-24 Y Combinator lists the company as Inactive, and www.usecandor.ai returns an HTTP 402 "deployment disabled" response. Candor publishes no public API, developer documentation or developer portal.
image: https://bookface-images.s3.amazonaws.com/small_logos/6e3a1be48eb0cf348674d5461251aaa02e645af2.png
layout: provider
modified: '2026-12-24'
name: Candor
nav: Providers
network: true
overview: Candor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, GovTech, Artificial Intelligence, Government Contracting, and Grants.
plans:
- name: Candor Plans Pricing
  plan_count: 0
  slug: usecandor-ai-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Candor Rate Limits
  slug: usecandor-ai-rate-limits
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.0
      facet: regulatory
      mean: 13.3
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.83
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Candor Domain Security
  slug: usecandor-ai-domain-security
  summary_line: TLSv1.3
slug: usecandor-ai
tags:
- Company
- GovTech
- Artificial Intelligence
- Government Contracting
- Grants
- Defense Tech
- Y Combinator
website: https://www.usecandor.ai
---
