---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://xamarin.com/'', ''status'': 301, ''note'': ''declared website redirects to https://dotnet.microsoft.com/en-us/apps/xamarin — a different registrable domain (xamarin.com -> microsoft.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  title: Microsoft
  type: ParentCompany
  url: https://apis.io/providers/microsoft/
- group: company
  title: ''
  type: Website
  url: https://xamarin.com/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/xamarin/
- group: company
  title: ''
  type: Blog
  url: https://devblogs.microsoft.com/xamarin/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xamarin
- group: operate
  title: ''
  type: Support
  url: https://learn.microsoft.com/en-us/answers/tags/18/xamarin
- group: build
  href: https://artifacts.apis.io/xamarin/packages/xamarin-packages.yml
  title: ''
  type: Packages
  url: packages/xamarin-packages.yml
- group: build
  href: https://artifacts.apis.io/xamarin/packages/xamarin-packages.yml
  title: ''
  type: SDKs
  url: packages/xamarin-packages.yml
- group: design
  href: https://artifacts.apis.io/xamarin/lifecycle/xamarin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/xamarin-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://dotnet.microsoft.com/en-us/platform/support/policy/xamarin
- group: operate
  href: https://artifacts.apis.io/xamarin/changelog/xamarin-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/xamarin-changelog.yml
- group: agent
  href: https://artifacts.apis.io/xamarin/llms/xamarin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xamarin-llms.txt
- group: auth
  href: https://artifacts.apis.io/xamarin/security/xamarin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xamarin-domain-security.yml
created: '2026-07-17'
description: Xamarin was the San Francisco company behind the Mono-based cross-platform mobile development framework, letting developers build native iOS, Android, and Mac apps from a single C#/.NET codebase. Backed by investors including Insight Partners, it was acquired by Microsoft in 2016. Microsoft retired the Xamarin SDKs on May 1, 2024, with Xamarin.Forms succeeded by .NET MAUI. Xamarin shipped developer tooling and SDK packages rather than a public web API; its NuGet packages, docs, and GitHub organization remain its primary artifacts.
image: https://avatars.githubusercontent.com/xamarin
layout: provider
modified: '2026-07-21'
name: Xamarin
nav: Providers
network: true
overview: 'Xamarin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DevOps, Mobile, Cross-Platform, and .NET.


  Xamarin''s developer surface includes documentation, engineering blog, support, changelog, and 9 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 13.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.84
  coverage:
    artifact_dirs: 11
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
    discoverability: 55.4
    operational_transparency: 26.2
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/xamarin/xamarin-2026-09-02T171059.png
security:
- kind: domain-security
  name: Xamarin Domain Security
  slug: xamarin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xamarin
tags:
- Company
- DevOps
- Mobile
- Cross-Platform
- .NET
- SDK
- Microsoft
website: https://xamarin.com/
---
