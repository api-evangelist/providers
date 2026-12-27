---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'wallabag API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-10-28); not the provider''s own document.'
  name: wallabag API
  slug: wallabag-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/wallabag/rules/wallabag-rules.yml
  title: ''
  type: Spectral
  url: rules/wallabag-rules.yml
- group: design
  href: https://artifacts.apis.io/wallabag/vocabulary/wallabag-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wallabag-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/wallabag/authentication/wallabag-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wallabag-authentication.yml
- group: design
  href: https://artifacts.apis.io/wallabag/conformance/wallabag-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wallabag-conformance.yml
- group: other
  href: https://artifacts.apis.io/wallabag/hosts/wallabag-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wallabag-hosts.yml
- group: other
  href: https://artifacts.apis.io/wallabag/vendors/wallabag-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wallabag-vendors.yml
- group: build
  href: https://artifacts.apis.io/wallabag/packages/wallabag-packages.yml
  title: ''
  type: SDKs
  url: packages/wallabag-packages.yml
- group: build
  href: https://artifacts.apis.io/wallabag/packages/wallabag-packages.yml
  title: ''
  type: Packages
  url: packages/wallabag-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wallabag.org/
- group: auth
  href: https://artifacts.apis.io/wallabag/security/wallabag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wallabag-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wallabag.org/
- group: docs
  title: ''
  type: Documentation
  url: https://doc.wallabag.org/
- group: docs
  title: ''
  type: APIReference
  url: https://doc.wallabag.org/developer/
- group: company
  title: ''
  type: Blog
  url: https://wallabag.org/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wallabag
coverage:
  checked: '2026-10-28'
  detail: Documentation pages exist but provide no machine‑readable API contract.
  evidence:
  - status: 200
    url: https://doc.wallabag.org/developer/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Wallabag is an open-source, self‑hostable read‑it‑later application that lets users save web articles to read later across devices. It offers features like import from Pocket, extensions, mobile apps, and a web interface, emphasizing privacy with no ads or tracking. The project is community‑driven, providing documentation, API access, and regular releases.
image: https://wallabag.org/img/wallabag_preview.png
layout: provider
modified: '2026-10-28'
name: wallabag
nav: Providers
network: true
overview: 'wallabag is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Open Source, Read-it-Later, Self-Hosted, Privacy, and Community.


  The wallabag catalog on APIs.io includes 1 Spectral governance ruleset.


  wallabag''s developer surface includes authentication, documentation, API reference, engineering blog, and 11 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: wallabag API Rules
  rule_count: 8
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 1
  slug: wallabag-rules
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 20.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.77
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wallabag/wallabag-2026-11-03T145947.png
security:
- kind: authentication
  name: wallabag Authentication
  slug: wallabag-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: wallabag Domain Security
  slug: wallabag-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wallabag
tags:
- Open Source
- Read-it-Later
- Self-Hosted
- Privacy
- Community
website: https://wallabag.org/
---
