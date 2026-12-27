---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Strateos / Transcriptic web API is a JSON:API-based interface for managing organizations, projects, runs, datasets, inventory, protocols, and packages on the robotic cloud lab. It is consumed thro
  name: Strateos Web API
  slug: strateos-web-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/strateos/security/strateos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strateos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://strateos.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.strateos.com/reference
- group: docs
  title: ''
  type: Documentation
  url: https://developers.strateos.com/reference
- group: docs
  title: ''
  type: APIReference
  url: https://developers.strateos.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.strateos.com/reference
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/strateos
- group: start
  title: ''
  type: Login
  url: https://secure.strateos.com
- group: build
  href: https://artifacts.apis.io/strateos/packages/strateos-packages.yml
  title: ''
  type: Packages
  url: packages/strateos-packages.yml
- group: build
  href: https://artifacts.apis.io/strateos/packages/strateos-packages.yml
  title: ''
  type: SDKs
  url: packages/strateos-packages.yml
- group: build
  href: https://artifacts.apis.io/strateos/cli/strateos-cli.yml
  title: ''
  type: CLI
  url: cli/strateos-cli.yml
- group: auth
  href: https://artifacts.apis.io/strateos/authentication/strateos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/strateos-authentication.yml
- group: design
  href: https://artifacts.apis.io/strateos/conventions/strateos-conventions.yml
  title: ''
  type: Conventions
  url: conventions/strateos-conventions.yml
- group: design
  href: https://artifacts.apis.io/strateos/conformance/strateos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/strateos-conformance.yml
- group: design
  href: https://artifacts.apis.io/strateos/data-model/strateos-data-model.yml
  title: ''
  type: DataModel
  url: data-model/strateos-data-model.yml
- group: agent
  href: https://artifacts.apis.io/strateos/llms/strateos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/strateos-llms.txt
created: '2026-07-17'
description: Strateos operates a robotic cloud laboratory for the life sciences, delivering Cloud Lab Automation-as-a-Service so scientists can design, run, and analyze wet-lab experiments remotely and programmatically. Originally founded as Transcriptic, Strateos couples high-throughput robotic lab automation with the Autoprotocol standard and a JSON:API-based web API, letting researchers submit protocols, launch runs, manage projects, inventory, and datasets, and pull results into downstream ML and data-engineering pipelines. It is backed by DCVC and Lux Capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/strateos.png
layout: provider
modified: '2026-07-21'
name: Strateos
nav: Providers
network: true
overview: 'Strateos is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Laboratory Automation, Robotics, and Cloud Lab.


  Strateos'' developer surface includes documentation, API reference, getting-started guide, CLI, authentication, and 11 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 12.1
      score: 9.1
      weight: 0.15
    base: 21.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.1
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 21.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/strateos/strateos-2026-09-02T160956.png
security:
- kind: authentication
  name: Strateos Authentication
  slug: strateos-authentication
  summary_line: apiKey/httpSignature/http · 3 schemes
- kind: domain-security
  name: Strateos Domain Security
  slug: strateos-domain-security
  summary_line: TLSv1.3 · DMARC
slug: strateos
tags:
- Company
- Life Sciences
- Laboratory Automation
- Robotics
- Cloud Lab
- Drug Discovery
- Biotechnology
- Autoprotocol
- JSON:API
- Research
website: https://strateos.com
---
