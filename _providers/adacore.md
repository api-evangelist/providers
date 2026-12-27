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
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.adacore.com/feed.rss
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/AdaCore/ada_language_server/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/AdaCore/ada_language_server/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/AdaCore/.github/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/AdaCore/.github/blob/master/CONTRIBUTING.md
- group: commercial
  title: GPL-3.0
  type: License
  url: https://github.com/AdaCore/ada_language_server/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/adacore/security/adacore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adacore-domain-security.yml
- group: build
  href: https://artifacts.apis.io/adacore/packages/adacore-packages.yml
  title: ''
  type: Packages
  url: packages/adacore-packages.yml
- group: agent
  href: https://artifacts.apis.io/adacore/llms/adacore-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adacore-llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://www.adacore.com/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.adacore.com/
- group: company
  title: ''
  type: Blog
  url: https://www.adacore.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.adacore.com/csm
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adacore
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/AdaCore/ada_language_server
- group: company
  title: ''
  type: Website
  url: https://www.adacore.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.adacore.com/resources
- group: operate
  title: ''
  type: Roadmap
  url: https://www.adacore.com/documentation/roadmap
- group: agent
  href: https://artifacts.apis.io/adacore/well-known/adacore-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adacore-well-known.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adacore/skills
created: '2026-07-17'
description: AdaCore is a software company with more than 30 years of experience building compilation, static and dynamic analysis, and formal-verification toolchains for reliable, safe, and secure software in safety- and mission-critical systems. Its product line includes GNAT Pro (Ada, C/C++, and Rust compilation), SPARK Pro (formal proof), GNAT Static Analysis, CodeSonar for C/C++, the GNAT Dynamic Analysis Suite, and the GNAT Studio IDE together with the open-source Ada Language Server and VS Code extension. AdaCore tooling is used across aerospace, defense, rail, automotive, energy, telecommunications, finance, and medical-device industries. AdaCore is a compiler and toolchain vendor and does not publish a hosted REST API or API client SDKs; this API Evangelist profile catalogs its developer tooling, packages, and public developer resources. It was surfaced as a portfolio company of Battery Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/adacore.png
layout: provider
modified: '2026-10-06'
name: AdaCore
nav: Providers
network: true
overview: 'AdaCore is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Spark, Rust, Compilers, and Static Analysis.


  AdaCore''s developer surface includes documentation, getting-started guide, engineering blog, support, and 16 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    - against: base
      contribution: 4.83
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 16.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.93
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 43.5
    discoverability: 55.4
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 65.0
  previous_composite: 19.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adacore/adacore-2026-07-25T181546.png
security:
- kind: domain-security
  name: AdaCore Domain Security
  slug: adacore-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: adacore
tags:
- Company
- Spark
- Rust
- Compilers
- Static Analysis
- Formal Verification
- Developer Tools
- Safety Critical
- ADA
website: https://www.adacore.com
---
