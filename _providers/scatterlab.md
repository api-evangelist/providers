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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/scatterlab/hosts/scatterlab-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scatterlab-hosts.yml
- group: auth
  href: https://artifacts.apis.io/scatterlab/security/scatterlab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scatterlab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scatterlab.com
coverage:
  checked: '2026-12-21'
  detail: The Scatterlab website provides HTML docs but no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://scatterlab.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Scatter Lab Co., Ltd. operates the zeta interactive entertainment platform, enabling users to co‑create AI‑driven stories across genres such as romance, fantasy, mystery, and RPG. Founded in August 2011 and based in Seoul, South Korea, the company serves over 5 million monthly active users worldwide, with more than 12 million total registered users. Its proprietary Spotwrite AI model powers character and plot generation, while the platform emphasizes safety, ethics, and privacy through dedicated policies. Scatter Lab continues expanding its services globally, offering multilingual support and a suite of tools for creators and partners.
image: https://framerusercontent.com/assets/HMDTl9SIS27skq8OC9QRWBby3Fg.png
layout: provider
modified: '2026-12-21'
name: Scatter Lab
nav: Providers
network: true
overview: Scatter Lab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Entertainment, Artificial Intelligence, Storytelling, and Platform.
random_paper: 21
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.71
  coverage:
    artifact_dirs: 7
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
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Scatter Lab Domain Security
  slug: scatterlab-domain-security
  summary_line: TLSv1.3 · HSTS
slug: scatterlab
tags:
- Company
- Entertainment
- Artificial Intelligence
- Storytelling
- Platform
website: https://scatterlab.com
---
