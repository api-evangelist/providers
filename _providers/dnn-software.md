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
  url: https://github.com/dnnsoftware/Dnn.Platform/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/dnnsoftware/Dnn.Platform/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/dnnsoftware/Dnn.Platform/blob/develop/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/dnnsoftware/Dnn.Platform/blob/develop/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/dnnsoftware/Dnn.Platform/blob/develop/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/dnnsoftware/Dnn.Platform/blob/develop/LICENSE
- group: auth
  href: https://artifacts.apis.io/dnn-software/security/dnn-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dnn-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dnnsoftware.com/
- group: build
  href: https://artifacts.apis.io/dnn-software/packages/dnn-software-packages.yml
  title: ''
  type: Packages
  url: packages/dnn-software-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dnncommunity.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dnnsoftware
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/dnnsoftware/Dnn.Platform
- group: operate
  title: ''
  type: Community
  url: https://dnncommunity.org/
created: '2026-07-17'
description: DNN Software is the company behind DNN Platform (formerly DotNetNuke), a leading open-source web content management system (CMS) and web application framework built on Microsoft ASP.NET and C#. Originally created by Shaun Walker in 2002, DNN provides a modular platform for building websites, intranets, and web applications, extended through custom modules, providers, and skins. For developers, DNN ships a first-party set of .NET libraries on NuGet (DotNetNuke.Core, DotNetNuke.WebApi, DotNetNuke.Web, and related packages) plus a DotNetNuke Web API (ASP.NET Web API) services framework for building authenticated REST endpoints inside a DNN site. The open-source DNN Platform is developed in the open on GitHub under an MIT license, with community documentation, forums, and Discord maintained by the DNN Community.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dnn-software.png
layout: provider
modified: '2026-07-18'
name: DNN Software
nav: Providers
network: true
overview: 'DNN Software is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, CMS, Content Management, and Open Source.


  DNN Software''s developer surface includes documentation and 12 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: base
      contribution: 8.87
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 11.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.97
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 100.0
  previous_composite: 19.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dnn-software/dnn-software-2026-07-25T212155.png
security:
- kind: domain-security
  name: DNN Software Domain Security
  slug: dnn-software-domain-security
  summary_line: TLSv1.2 · DMARC
slug: dnn-software
tags:
- Company
- Software-as-a-Service
- CMS
- Content Management
- Open Source
- ASP.NET
- .NET
- Web Framework
- Dot Net Nuke
website: https://dnnsoftware.com/
---
