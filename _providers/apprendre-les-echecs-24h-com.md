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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/apprendre-les-echecs-24h-com/llms/apprendre-les-echecs-24h-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apprendre-les-echecs-24h-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/apprendre-les-echecs-24h-com/well-known/apprendre-les-echecs-24h-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apprendre-les-echecs-24h-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/apprendre-les-echecs-24h-com/hosts/apprendre-les-echecs-24h-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apprendre-les-echecs-24h-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/apprendre-les-echecs-24h-com/vendors/apprendre-les-echecs-24h-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apprendre-les-echecs-24h-com-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.apprendre-les-echecs-24h.com/blog/
- group: auth
  href: https://artifacts.apis.io/apprendre-les-echecs-24h-com/security/apprendre-les-echecs-24h-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apprendre-les-echecs-24h-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apprendre-les-echecs-24h.com/
coverage:
  checked: '2026-11-01'
  detail: The provider's site offers chess learning resources but no public developer program or API.
  evidence:
  - status: 200
    url: https://www.apprendre-les-echecs-24h.com/blog/
  reason: no-developer-program
  state: none
created: '2026-11-01'
description: Apprendre les échecs en 24h offers a free, progressive method to learn chess in a day. It provides short videos, practical exercises, and explained solutions for children and adults, helping develop concentration, calculation, and creativity. Over 93,000 chess enthusiasts have adopted the program, which includes a free enrollment program and various learning resources.
image: https://www.apprendre-les-echecs-24h.com/wp-content/uploads/2022/04/bg.jpg
layout: provider
modified: '2026-11-01'
name: Apprendre les échecs en 24h
nav: Providers
network: true
overview: 'Apprendre les échecs en 24h is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Chess, Learning, and French.


  Apprendre les échecs en 24h''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 18.4
      score: 7.8
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.41
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apprendre-les-echecs-24h-com/apprendre-les-echecs-24h-com-2026-12-08T192606.png
security:
- kind: domain-security
  name: Apprendre les échecs en 24h Domain Security
  slug: apprendre-les-echecs-24h-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: apprendre-les-echecs-24h-com
tags:
- Company
- Education
- Chess
- Learning
- French
website: https://apprendre-les-echecs-24h.com/
---
