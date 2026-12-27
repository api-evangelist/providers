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
- description: API reference page listed at https://droid.monster/api, but no machine‑readable specification was found.
  name: Droid API
  slug: droid-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/droid-monster/llms/droid-monster-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/droid-monster-llms.txt
- group: other
  href: https://artifacts.apis.io/droid-monster/hosts/droid-monster-hosts.yml
  title: ''
  type: Hosts
  url: hosts/droid-monster-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://droid.monster/terms
- group: start
  title: ''
  type: SignUp
  url: https://droid.monster/jobs/register-for-future-internship-opportunities-at-mujin-040c5442
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://droid.monster/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://droid.monster/news
- group: auth
  href: https://artifacts.apis.io/droid-monster/security/droid-monster-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/droid-monster-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://droid.monster/
coverage:
  checked: '2026-11-06'
  detail: Documentation page https://droid.monster/api returns HTML with no OpenAPI or other spec.
  evidence:
  - status: 404
    url: https://droid.monster/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-05'
description: Droid provides a structured reference platform for commercially available robots. It aggregates specifications, source documents, and manufacturer data, offering searchable, comparable units for each robot model. The site presents detailed provenance for every figure, enabling engineers, researchers, and hobbyists to verify and explore robot specifications across the industry.
image: https://droid.monster/opengraph-image
layout: provider
modified: '2026-11-05'
name: Droid
nav: Providers
network: true
overview: 'Droid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Data, Reference, and Open Data.


  Droid''s developer surface includes signup flow and 7 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 13.3
      score: 8.5
      weight: 0.15
    base: 12.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.43
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 11.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Droid Domain Security
  slug: droid-monster-domain-security
  summary_line: TLSv1.3
slug: droid-monster
tags:
- Company
- Robotics
- Data
- Reference
- Open Data
website: https://droid.monster/
---
