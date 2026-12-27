---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://internmatch.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.wayup.com/ — a different registrable domain (internmatch.com -> wayup.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: other
  title: WayUp
  type: ParentCompany
  url: https://apis.io/providers/wayup/
- group: company
  title: ''
  type: Website
  url: https://internmatch.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/internmatch
- group: auth
  href: https://artifacts.apis.io/looksharp/security/looksharp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/looksharp-domain-security.yml
created: '2026-07-17'
description: LookSharp (formerly InternMatch) was the largest internship and entry-level jobs marketplace dedicated entirely to US college students and new grads, connecting a marketplace of job-seeking students with employers who used its enterprise recruiting products to build employment brand and streamline campus hiring. Founded in 2009 by Andrew Maguire and Nathan Parcells and backed by 500 Global, LookSharp was acquired by WayUp in 2017; its internmatch.com domain now redirects to wayup.com and the brand no longer operates independently. This profile documents a defunct/acquired company with no public API or developer surface.
image: https://avatars.githubusercontent.com/u/999631?v=4
layout: provider
modified: '2026-07-20'
name: LookSharp
nav: Providers
network: true
overview: LookSharp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job, Recruiting, Internships, and Careers.
random_paper: 19
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.43
      facet: regulatory
      mean: 18.4
      score: 2.2
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.01
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/looksharp/looksharp-2026-07-25T225526.png
security:
- kind: domain-security
  name: LookSharp Domain Security
  slug: looksharp-domain-security
  summary_line: TLSv1.3 · HSTS
slug: looksharp
tags:
- Company
- Job
- Recruiting
- Internships
- Careers
- Education
- Marketplace
- Human Resources
website: https://internmatch.com
---
