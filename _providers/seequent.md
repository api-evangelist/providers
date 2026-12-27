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
- group: other
  href: https://artifacts.apis.io/seequent/hosts/seequent-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seequent-hosts.yml
- group: other
  href: https://artifacts.apis.io/seequent/vendors/seequent-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seequent-vendors.yml
- group: build
  href: https://artifacts.apis.io/seequent/packages/seequent-packages.yml
  title: ''
  type: SDKs
  url: packages/seequent-packages.yml
- group: build
  href: https://artifacts.apis.io/seequent/packages/seequent-packages.yml
  title: ''
  type: Packages
  url: packages/seequent-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.seequent.com/category/how-to-guides/whats-new/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/seequent
- group: auth
  href: https://artifacts.apis.io/seequent/security/seequent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seequent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.seequent.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.seequent.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.seequent.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.seequent.com/docs/api/fundamentals/overview/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.seequent.com/docs/guides/getting-started/quick-start-guide/
- group: operate
  title: ''
  type: Support
  url: https://www.seequent.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.seequent.com/blog/
coverage:
  checked: '2026-11-24'
  detail: The developer portal provides documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL files were found after exhaustive probing.
  evidence:
  - status: 200
    url: https://developer.seequent.com/docs/api/fundamentals/overview/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Seequent provides advanced geological modelling, data management and collaboration software for mining, civil, environmental and energy industries. Their solutions include Leapfrog Geo, Leapfrog Energy, Leapfrog Works, GeoStudio, PLAXIS, Oasis montaj and more, enabling organizations to understand and manage the subsurface efficiently. Seequent, part of Bentley Systems, offers a developer portal with APIs for block models, colormaps, files and geoscience objects, supporting custom integrations and workflows.
image: https://www.seequent.com/wp-content/uploads/Annotation-2019-07-26-160736.png
layout: provider
modified: '2026-11-24'
name: Seequent
nav: Providers
network: true
overview: 'Seequent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Geology, Mining, Civil Engineering, and Environmental.


  Seequent''s developer surface includes changelog, documentation, API reference, getting-started guide, support, engineering blog, and 8 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 13.2
      score: 3.8
      weight: 0.15
    base: 15.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.26
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 41.9
    discoverability: 48.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 3.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Seequent Domain Security
  slug: seequent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seequent
tags:
- Company
- Geology
- Mining
- Civil Engineering
- Environmental
- Energy
website: https://www.seequent.com/
---
