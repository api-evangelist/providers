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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/pacs-group/security/pacs-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pacs-group-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pacsutah
- group: company
  title: ''
  type: Website
  url: https://pacs.com
- group: company
  title: ''
  type: Blog
  url: https://pacs.com/feed/
created: '2026-05-04'
description: PACS Group, Inc. is a leading post-acute care company that operates skilled nursing and senior living facilities across the United States. The company provides short-term post-acute, rehabilitation, supportive care, and long-term care services through its network of facilities. No public developer API or technical documentation portal is currently available.
image: https://pacs.com/favicon.ico
layout: provider
modified: '2026-05-04'
name: PACS Group
nav: Providers
network: true
overview: 'PACS Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Post-Acute Care, Senior Living, Skilled Nursing, and Long-Term Care.


  PACS Group''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 12.1
      score: 3.6
      weight: 0.15
    base: 4.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.48
  coverage:
    artifact_dirs: 5
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pacs-group/pacs-group-2026-06-20T191315.png
security:
- kind: domain-security
  name: PACS Group Domain Security
  slug: pacs-group-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pacs-group
tags:
- Healthcare
- Post-Acute Care
- Senior Living
- Skilled Nursing
- Long-Term Care
website: https://pacs.com
---
