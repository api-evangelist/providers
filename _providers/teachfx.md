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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/teachfx/vendors/teachfx-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/teachfx-vendors.yml
- group: agent
  href: https://artifacts.apis.io/teachfx/well-known/teachfx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/teachfx-well-known.yml
- group: other
  href: https://artifacts.apis.io/teachfx/hosts/teachfx-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/teachfx-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://teachfx.com/newsroom
- group: company
  title: ''
  type: Blog
  url: https://teachfx.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.teachfx.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/teachfx
- group: auth
  href: https://artifacts.apis.io/teachfx/security/teachfx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teachfx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://teachfx.com
coverage:
  checked: '2026-12-23'
  detail: The public website returns HTML with no discoverable OpenAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://teachfx.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: TeachFX provides educators with AI‑powered analytics of classroom audio, delivering personalized feedback to teachers and school leaders. By recording lessons and analyzing talk time, question types, and student engagement, the platform helps districts improve instructional practice at scale. Used by multiple U.S. school districts, TeachFX aims to make teacher‑student interaction visible and actionable, supporting continuous improvement and student outcomes.
image: https://framerusercontent.com/images/ZUVYv3hsUrEif0v6imx3ZRQjIJg.jpg
layout: provider
modified: '2026-12-23'
name: Teachfx
nav: Providers
network: true
overview: 'Teachfx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Artificial Intelligence, Analytics, and Classroom.


  Teachfx''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.36
      facet: regulatory
      mean: 18.4
      score: 9.3
      weight: 0.15
    base: 7.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.58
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
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 4.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Teachfx Domain Security
  slug: teachfx-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: teachfx
tags:
- Company
- Education
- Artificial Intelligence
- Analytics
- Classroom
website: https://teachfx.com
---
