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
- group: operate
  href: https://artifacts.apis.io/devrel-directory/changelog/devrel-directory-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/devrel-directory-changelog.yml
- group: agent
  href: https://artifacts.apis.io/devrel-directory/llms/devrel-directory-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/devrel-directory-llms.txt
- group: other
  href: https://artifacts.apis.io/devrel-directory/hosts/devrel-directory-hosts.yml
  title: ''
  type: Hosts
  url: hosts/devrel-directory-hosts.yml
- group: other
  href: https://artifacts.apis.io/devrel-directory/vendors/devrel-directory-vendors.yml
  title: ''
  type: Vendors
  url: vendors/devrel-directory-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://devrel.directory/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://devrel.directory/changelog
- group: auth
  href: https://artifacts.apis.io/devrel-directory/security/devrel-directory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/devrel-directory-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://devrel.directory/
- group: docs
  title: ''
  type: Documentation
  url: https://devrel.directory/docs
- group: company
  title: ''
  type: Blog
  url: https://devrel.directory/blog
- group: other
  href: https://artifacts.apis.io/devrel-directory/privacy/devrel-directory-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/devrel-directory-privacy-policy.yml
coverage:
  detail: DevRel Directory is a knowledge base and does not expose a public API.
  evidence:
  - status: 200
    url: https://devrel.directory/docs
  reason: not-a-software-company
  state: none
created: '2026-10-30'
description: DevRel Directory is the central hub for developer relations professionals, offering a curated collection of guides, tools, community resources, job listings, and events. It serves as a comprehensive reference for building, scaling, and sustaining DevRel programs, providing practical advice, best practices, and up-to-date information on the evolving landscape of developer advocacy and community management.
image: https://devrel.directory/og?title=DevRel%20Directory
layout: provider
modified: '2026-10-30'
name: devrel-directory
nav: Providers
network: true
overview: 'devrel-directory is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Relations, Directory, Guides, and Job.


  devrel-directory''s developer surface includes changelog, documentation, engineering blog, and 8 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 12.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.9
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/devrel-directory/devrel-directory-2026-11-03T130614.png
security:
- kind: domain-security
  name: devrel-directory Domain Security
  slug: devrel-directory-domain-security
  summary_line: TLSv1.3 · HSTS
slug: devrel-directory
tags:
- Company
- Developer Relations
- Directory
- Guides
- Job
website: https://devrel.directory/
---
