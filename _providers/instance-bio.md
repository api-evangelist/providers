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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  href: https://artifacts.apis.io/instance-bio/changelog/instance-bio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/instance-bio-changelog.yml
- group: agent
  href: https://artifacts.apis.io/instance-bio/well-known/instance-bio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/instance-bio-well-known.yml
- group: other
  href: https://artifacts.apis.io/instance-bio/hosts/instance-bio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/instance-bio-hosts.yml
- group: other
  href: https://artifacts.apis.io/instance-bio/vendors/instance-bio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/instance-bio-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://instance.bio/policies/terms-and-conditions
- group: other
  title: ''
  type: Leadership
  url: https://instance.bio/team
- group: docs
  title: ''
  type: Documentation
  url: https://instance.bio/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://instance.bio/docs/release-notes
- group: company
  title: ''
  type: Blog
  url: https://instance.bio/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://instance.bio/docs/dataset-docs/quickstart
- group: auth
  href: https://artifacts.apis.io/instance-bio/security/instance-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instance-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://instance.bio
coverage:
  checked: '2026-12-23'
  detail: Docs at https://instance.bio/docs are readable but no OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: DNS failure
    url: https://api.instance.bio/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Instance is a research and development platform focused on applying artificial intelligence to biological design. It provides tools, datasets, and experimental pipelines that enable scientists to explore and engineer novel biological systems. The site highlights its mission to unlock the next instance of biological design, offering insights into AI-driven discovery, collaborative projects, and open resources for the bioengineering community.
image: https://cdn.sanity.io/images/810lcj21/production/66b7c60dad97d725ca25dc25d8c47c2f617be504-1200x630.png
layout: provider
modified: '2026-12-17'
name: Instance
nav: Providers
network: true
overview: 'Instance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Biology, Research, and Platform.


  Instance''s developer surface includes changelog, documentation, engineering blog, getting-started guide, and 8 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 15.1
      score: 12.8
      weight: 0.15
    base: 13.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.87
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.1
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 50.0
    operational_transparency: 14.3
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Instance Domain Security
  slug: instance-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: instance-bio
tags:
- Company
- Artificial Intelligence
- Biology
- Research
- Platform
- Bioengineering
website: https://instance.bio
---
