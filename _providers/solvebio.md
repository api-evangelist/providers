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
- description: REST API for querying biomedical and genomic datasets (now the QuartzBio EDP REST API). Served per-customer on instance hosts; requires authentication.
  name: SolveBio API
  slug: solvebio-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://solvebio.com
- group: auth
  href: https://artifacts.apis.io/solvebio/security/solvebio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solvebio-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/solvebio
- group: build
  href: https://artifacts.apis.io/solvebio/packages/solvebio-packages.yml
  title: ''
  type: Packages
  url: packages/solvebio-packages.yml
- group: build
  href: https://artifacts.apis.io/solvebio/packages/solvebio-packages.yml
  title: ''
  type: SDKs
  url: packages/solvebio-packages.yml
- group: build
  href: https://artifacts.apis.io/solvebio/cli/solvebio-cli.yml
  title: ''
  type: CLI
  url: cli/solvebio-cli.yml
- group: auth
  href: https://artifacts.apis.io/solvebio/authentication/solvebio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/solvebio-authentication.yml
- group: design
  href: https://artifacts.apis.io/solvebio/conventions/solvebio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/solvebio-conventions.yml
- group: design
  href: https://artifacts.apis.io/solvebio/lifecycle/solvebio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/solvebio-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/solvebio/lifecycle/solvebio-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/solvebio-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/solvebio/llms/solvebio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/solvebio-llms.txt
created: '2026-07-17'
description: 'SolveBio is a platform for biomedical and genomic datasets that lets developers query, harmonize, and automate bioinformatics workflows over curated reference data through a REST API and first-party client libraries (Python, JavaScript, Ruby, and R). SolveBio has been rebranded to QuartzBio, a Precision for Medicine company: the solvebio.com website now redirects to quartz.bio, the legacy API is served as the QuartzBio EDP REST API on per-customer instance hosts, and the SolveBio SDKs are being deprecated in favor of the quartzbio packages (Python client end of maintenance 2026-03-31). Surfaced as a portfolio company of a16z and enriched from its public GitHub organization and package registries.'
image: https://avatars.githubusercontent.com/u/3717969?s=200&v=4
layout: provider
modified: '2026-09-16'
name: SolveBio
nav: Providers
network: true
overview: 'SolveBio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Genomics, Bioinformatics, Life Sciences, and Precision Medicine.


  SolveBio''s developer surface includes CLI, authentication, and 9 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 14.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.44
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/solvebio/solvebio-2026-10-11T130105.png
security:
- kind: authentication
  name: SolveBio Authentication
  slug: solvebio-authentication
  summary_line: oauth2/apiKey · 3 schemes
- kind: domain-security
  name: SolveBio Domain Security
  slug: solvebio-domain-security
  summary_line: TLSv1.3
slug: solvebio
tags:
- Company
- Genomics
- Bioinformatics
- Life Sciences
- Precision Medicine
- Biomedical Data
- Datasets
- SDK
website: https://solvebio.com
---
