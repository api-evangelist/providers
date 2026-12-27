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
  href: https://artifacts.apis.io/codeship-com/hosts/codeship-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codeship-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/codeship-com/vendors/codeship-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codeship-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/codeship-com/packages/codeship-com-packages.yml
  title: ''
  type: SDKs
  url: packages/codeship-com-packages.yml
- group: build
  href: https://artifacts.apis.io/codeship-com/packages/codeship-com-packages.yml
  title: ''
  type: Packages
  url: packages/codeship-com-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/codeship
- group: auth
  href: https://artifacts.apis.io/codeship-com/security/codeship-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codeship-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://codeship.com
coverage:
  checked: '2026-12-14'
  detail: No OpenAPI or other machine-readable contract found at known API hosts.
  evidence:
  - status: 404
    url: https://api.codeship.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Codeship Labs is a publication and lab for professional builders, offering essays, interviews, research, and open‑source resources on modern software development. It showcases best practices, tooling insights, and community stories, helping developers focus on building great products rather than wrestling with code infrastructure. The site is operated by Codeship Labs under the CloudBees organization and serves as a hub for engineering knowledge and open‑source contributions.
image: https://cdn.prod.website-files.com/6a91e86ec5950e2540bf1c51/6a99e8a4a4d577c9372f106c_share.png
layout: provider
modified: '2026-12-14'
name: Codeship Labs
nav: Providers
network: true
overview: Codeship Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Publication, Engineering, Open Source, and Community.
random_paper: 11
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 6.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.0
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 5.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Codeship Labs Domain Security
  slug: codeship-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: codeship-com
tags:
- Company
- Publication
- Engineering
- Open Source
- Community
website: http://codeship.com
---
