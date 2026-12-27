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
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/editorconfig/editorconfig/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/editorconfig/editorconfig/blob/master/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/editorconfig/security/editorconfig-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/editorconfig-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://editorconfig.org/blog/feed.xml
- group: company
  title: ''
  type: Website
  url: https://editorconfig.org/
- group: docs
  title: ''
  type: Documentation
  url: https://editorconfig.org/#overview
- group: docs
  title: ''
  type: Specification
  url: https://spec.editorconfig.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/editorconfig
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/editorconfig/editorconfig
- group: operate
  title: ''
  type: Issues
  url: https://github.com/editorconfig/editorconfig/issues
- group: build
  title: ''
  type: SDKs
  url: https://github.com/editorconfig/editorconfig-core-c
- group: build
  title: ''
  type: SDKs
  url: https://github.com/editorconfig/editorconfig-core-py
- group: build
  title: ''
  type: SDKs
  url: https://github.com/editorconfig/editorconfig-core-js
- group: build
  title: ''
  type: SDKs
  url: https://github.com/editorconfig/editorconfig-core-java
- group: build
  title: ''
  type: SDKs
  url: https://github.com/editorconfig/editorconfig-core-go
- group: build
  title: ''
  type: SDKs
  url: https://github.com/editorconfig/editorconfig-core-rust
- group: build
  title: ''
  type: SDKs
  url: https://github.com/editorconfig/editorconfig-core-net
created: '2025-01-01'
description: EditorConfig helps maintain consistent coding styles for multiple developers working on the same project across various editors and IDEs. The EditorConfig project consists of a file format for defining coding styles and a collection of text editor plugins that enable editors to read the file format and adhere to defined styles. EditorConfig files are easily readable and work well with version control systems. The format uses an INI-style syntax compatible with the Python configparser library, with filepath glob patterns similar to gitignore.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/editorconfig.png
layout: provider
modified: '2026-04-28'
name: EditorConfig
nav: Providers
network: true
overview: 'EditorConfig is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Coding Standards, Configuration, Developer Tools, File Format, and Formatting.


  EditorConfig''s developer surface includes engineering blog, documentation, and 15 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 10.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.0
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/editorconfig/editorconfig-2026-06-20T180455.png
security:
- kind: domain-security
  name: EditorConfig Domain Security
  slug: editorconfig-domain-security
  summary_line: TLSv1.3
slug: editorconfig
tags:
- Coding Standards
- Configuration
- Developer Tools
- File Format
- Formatting
- IDE
- Specification
website: https://editorconfig.org/
---
