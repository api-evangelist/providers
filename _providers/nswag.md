---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    cli: half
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: NSwag is an open source .NET toolchain for generating C# and TypeScript API clients and Swagger/OpenAPI specifications from ASP.NET controllers and vice versa. It ships as NuGet packages, MSBuild targ
  name: NSwag
  slug: nswag
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/nswag/plans/nswag-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nswag-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nswag/rate-limits/nswag-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nswag-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nswag/finops/nswag-finops.yml
  title: ''
  type: FinOps
  url: finops/nswag-finops.yml
- group: operate
  title: ''
  type: Releases
  url: https://github.com/RicoSuter/NSwag/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/RicoSuter/NSwag/blob/master/CONTRIBUTING.md
- group: company
  title: ''
  type: Website
  url: https://github.com/RicoSuter/NSwag
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/RicoSuter/NSwag/wiki
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/RicoSuter/NSwag/wiki/Getting-Started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RicoSuter/NSwag
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/RicoSuter/NSwag
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/RicoSuter/NSwag/wiki/Roadmap
- group: operate
  title: ''
  type: Support
  url: https://github.com/RicoSuter/NSwag/issues
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/BxQNy25WF6
- group: commercial
  title: ''
  type: License
  url: https://github.com/RicoSuter/NSwag/blob/master/LICENSE.md
- group: build
  href: https://artifacts.apis.io/nswag/packages/nswag-packages.yml
  title: ''
  type: Packages
  url: packages/nswag-packages.yml
- group: build
  href: https://artifacts.apis.io/nswag/packages/nswag-packages.yml
  title: ''
  type: SDKs
  url: packages/nswag-packages.yml
- group: build
  href: https://artifacts.apis.io/nswag/cli/nswag-cli.yml
  title: ''
  type: CLI
  url: cli/nswag-cli.yml
- group: operate
  href: https://artifacts.apis.io/nswag/changelog/nswag-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nswag-changelog.yml
- group: design
  href: https://artifacts.apis.io/nswag/lifecycle/nswag-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nswag-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nswag/conformance/nswag-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nswag-conformance.yml
- group: auth
  href: https://artifacts.apis.io/nswag/security/nswag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nswag-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nswag/llms/nswag-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nswag-llms.txt
- group: commercial
  href: https://artifacts.apis.io/nswag/data-license/nswag-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nswag-data-license.yml
created: '2026-03-25'
description: 'NSwag is the Swagger/OpenAPI toolchain for .NET, ASP.NET Core and TypeScript, written in C# and maintained by Rico Suter under an MIT licence. It runs the contract in both directions: generating Swagger 2.0 and OpenAPI 3.0 documents from ASP.NET (Core) controllers, Web API assemblies and plain .NET types, and generating C# clients, ASP.NET Web API controllers and TypeScript clients back out of those documents. It combines what Swashbuckle and AutoRest do separately into a single toolchain, which is how it avoids the incompatibility seams between the two and gets better fidelity on inheritance, enums and reference handling via NJsonSchema. NSwag operates no hosted API of its own — it is consumed as NuGet packages, MSBuild targets, an npm-distributed CLI and NSwagStudio, a Windows GUI that authors and executes the same nswag.json configuration document the CLI runs.'
finops:
- has_sources: false
  method: generated
  name: NSwag Finops
  primary_unit: request
  service_category: API
  slug: nswag-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nswag.png
json_schemas:
- name: Nswag Configuration Document.Schema
  property_count: 2
  slug: nswag-configuration-document.schema
layout: provider
modified: '2026-08-06'
name: NSwag
nav: Providers
network: true
overview: 'NSwag is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include .NET, ASP.NET Core, C#, Code Generation, and Developer Tools.


  NSwag''s developer surface includes documentation, getting-started guide, support, CLI, changelog, and 18 more developer resources.'
plans:
- name: NSwag Plans Pricing
  plan_count: 3
  slug: nswag-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: NSwag Rate Limits
  slug: nswag-rate-limits
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    - against: base
      contribution: 2.73
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 22.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.88
  coverage:
    artifact_dirs: 16
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 31.0
  open_source:
    applies: true
    score: 50.0
  previous_composite: 23.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nswag/nswag-2026-06-20T190459.png
security:
- kind: domain-security
  name: NSwag Domain Security
  slug: nswag-domain-security
  summary_line: no transport/DNS hardening detected
slug: nswag
tags:
- .NET
- ASP.NET Core
- C#
- Code Generation
- Developer Tools
- JSON Schema
- Open Source
- OpenAPI
- SDK
- Swagger
- TypeScript
- SDK Generation
---
