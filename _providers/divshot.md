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
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
asyncapis:
- description: ''
  name: Divshot Webhooks
  slug: divshot-webhooks
common:
- group: other
  title: Google
  type: ParentCompany
  url: https://apis.io/providers/google/
- group: company
  title: ''
  type: Website
  url: https://divshot.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/divshot
- group: build
  href: https://artifacts.apis.io/divshot/packages/divshot-packages.yml
  title: ''
  type: Packages
  url: packages/divshot-packages.yml
- group: build
  href: https://artifacts.apis.io/divshot/packages/divshot-packages.yml
  title: ''
  type: SDKs
  url: packages/divshot-packages.yml
- group: build
  href: https://artifacts.apis.io/divshot/cli/divshot-cli.yml
  title: ''
  type: CLI
  url: cli/divshot-cli.yml
- group: auth
  href: https://artifacts.apis.io/divshot/authentication/divshot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/divshot-authentication.yml
- group: design
  href: https://artifacts.apis.io/divshot/data-model/divshot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/divshot-data-model.yml
- group: design
  href: https://artifacts.apis.io/divshot/asyncapi/divshot-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/divshot-webhooks.yml
- group: design
  href: https://artifacts.apis.io/divshot/lifecycle/divshot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/divshot-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/divshot/security/divshot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/divshot-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/divshot/llms/divshot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/divshot-llms.txt
created: '2026-07-17'
description: Divshot was a front-end and static web application hosting platform based in Santa Monica, California, and a 500 Global portfolio company. It offered command-line deploys of single-page and static applications across development, staging and production environments, with instant environment URLs, custom domains and SSL certificate upload, environment variables and app configuration, HTTP basic-auth protection of environments, cache purging, release promotion and rollback, and per-app webhooks. Divshot published a first-party CLI (divshot-cli) and a JavaScript API client (divshot-api) on npm, and open-sourced Superstatic, the static web server behind the platform. Divshot was acquired by Google in 2015 and folded into Firebase Hosting. The service is defunct - divshot.com no longer resolves and no live API, documentation or developer portal remains. This profile is a historical record built from the surviving first-party npm packages and GitHub repositories.
image: https://avatars.githubusercontent.com/u/1644719?v=4
layout: provider
modified: '2026-07-20'
name: Divshot
nav: Providers
network: true
overview: 'Divshot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web Hosting, Static Hosting, Frontend, and Deployment.


  The Divshot catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Divshot''s developer surface includes CLI, authentication, and 10 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 12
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
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Divshot Authentication
  slug: divshot-authentication
  summary_line: http/oauth2-like · 3 schemes
- kind: domain-security
  name: Divshot Domain Security
  slug: divshot-domain-security
  summary_line: TLSv1.3 · HSTS
slug: divshot
tags:
- Company
- Web Hosting
- Static Hosting
- Frontend
- Deployment
- Developer Tools
- Defunct
- Acquired
website: https://divshot.com
---
