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
api_count: 1
apis:
- description: API for Dataroia data enrichment platform
  name: Dataroia API
  slug: dataroia-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/dataroia-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dataroia-com/conformance/dataroia-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dataroia-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dataroia-com/llms/dataroia-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dataroia-com-llms.txt
- group: other
  href: https://artifacts.apis.io/dataroia-com/hosts/dataroia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dataroia-com-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://dataroia.com/blog/
- group: auth
  href: https://artifacts.apis.io/dataroia-com/security/dataroia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dataroia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dataroia.com/
created: '2026-11-05'
description: Dataroia provides tools to clean and enrich B2B CRM data, helping businesses uncover hidden revenue by correcting duplicates, closed companies, and outdated records using sources like SIRENE, BODACC, and INPI. They offer a free diagnostic and aim to improve data reliability for better sales insights.
image: https://dataroia.com/img/og-dataroia.png
layout: provider
modified: '2026-11-05'
name: Dataroia
nav: Providers
network: true
overview: 'Dataroia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data Quality, B2B data intelligence, and Data Validation.


  Dataroia''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 8.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.46
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.5
  provenance:
    conformance: derived
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dataroia Domain Security
  slug: dataroia-com-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
slug: dataroia-com
tags:
- Data Quality
- B2B data intelligence
- Data Validation
website: https://dataroia.com/
---
