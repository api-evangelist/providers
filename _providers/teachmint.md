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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/teachmint/llms/teachmint-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teachmint-llms.txt
- group: agent
  href: https://artifacts.apis.io/teachmint/well-known/teachmint-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/teachmint-well-known.yml
- group: other
  href: https://artifacts.apis.io/teachmint/hosts/teachmint-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/teachmint-hosts.yml
- group: other
  href: https://artifacts.apis.io/teachmint/vendors/teachmint-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/teachmint-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.teachmint.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.teachmint.com/c/flutter/android_setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.teachmint.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Teachmint
- group: auth
  href: https://artifacts.apis.io/teachmint/security/teachmint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teachmint-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.teachmint.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://www.teachmint.com/mcp/v1
  - status: 200
    url: https://www.teachmint.com
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Teachmint Technologies Pvt. Ltd. is a global classroom technology company offering AI‑powered digital boards, interactive whiteboards, and a connected classroom platform. It serves K‑12 schools, higher‑education institutions, and coaching institutes across 10+ countries in 90+ languages, aiming to empower educators with integrated hardware and software solutions.
image: https://www.teachmint.com/static2/images/common/og-share-banner.jpg
layout: provider
modified: '2026-12-23'
name: Teachmint
nav: Providers
network: true
overview: 'Teachmint is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, EdTech, Artificial Intelligence, Classroom, and Platform.


  Teachmint''s developer surface includes engineering blog, getting-started guide, documentation, and 7 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.44
      facet: regulatory
      mean: 18.4
      score: 2.1
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.38
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 4.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Teachmint Domain Security
  slug: teachmint-domain-security
  summary_line: TLSv1.3 · DMARC
slug: teachmint
tags:
- Education
- EdTech
- Artificial Intelligence
- Classroom
- Platform
website: https://www.teachmint.com
---
