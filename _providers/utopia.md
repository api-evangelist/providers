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
  title: ''
  type: IssueTracker
  url: https://github.com/concrete-utopia/utopia/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/concrete-utopia/utopia/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/concrete-utopia/utopia/blob/master/contributing.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/concrete-utopia/utopia/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/utopia/security/utopia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/utopia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://utopia.app
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/concrete-utopia
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/concrete-utopia/utopia
- group: build
  href: https://artifacts.apis.io/utopia/packages/utopia-packages.yml
  title: ''
  type: Packages
  url: packages/utopia-packages.yml
- group: agent
  href: https://artifacts.apis.io/utopia/llms/utopia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/utopia-llms.txt
created: '2026-07-17'
description: Utopia was an online platform for designing, coding, and shipping React applications, pairing a visual design tool with a code editor over one source of truth. A 2020 Seedcamp portfolio company, it was built in the open as the MIT-licensed concrete-utopia/utopia monorepo (3.8k stars) with a first-party utopia-api npm library. The project has been dormant since mid-2025, utopia.app now serves a parked placeholder page, and no network API was ever published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/utopia.png
layout: provider
modified: '2026-07-21'
name: Utopia
nav: Providers
network: true
overview: Utopia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Design, Low-Code, and React.
random_paper: 18
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    - against: base
      contribution: 4.2
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 8.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.27
  coverage:
    artifact_dirs: 7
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
    discoverability: 55.4
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 50.0
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/utopia/utopia-2026-09-02T165242.png
security:
- kind: domain-security
  name: Utopia Domain Security
  slug: utopia-domain-security
  summary_line: TLSv1.3 · DMARC
slug: utopia
tags:
- Company
- Developer Tools
- Design
- Low-Code
- React
- Open Source
website: https://utopia.app
---
