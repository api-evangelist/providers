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
  href: https://artifacts.apis.io/recipeui/packages/recipeui-packages.yml
  title: ''
  type: SDKs
  url: packages/recipeui-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.recipeui.com/docs/Contributing/setup
- group: other
  href: https://artifacts.apis.io/recipeui/hosts/recipeui-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/recipeui-hosts.yml
- group: other
  href: https://artifacts.apis.io/recipeui/vendors/recipeui-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/recipeui-vendors.yml
- group: build
  href: https://artifacts.apis.io/recipeui/packages/recipeui-packages.yml
  title: ''
  type: Packages
  url: packages/recipeui-packages.yml
- group: auth
  href: https://artifacts.apis.io/recipeui/security/recipeui-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recipeui-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recipeui.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.recipeui.com/docs/intro
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RecipeUI
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/RecipeUI/RecipeUI
- group: company
  title: ''
  type: Blog
  url: https://docs.recipeui.com/blog
coverage:
  checked: '2026-12-23'
  detail: RecipeUI is an open-source API client (Postman alternative) whose site and Docusaurus docs describe only the tool and contributor setup; no API of its own is published (contract discovery found nothing on recipeui.com, docs.recipeui.com or api.recipeui.com, which does not resolve) and its GitHub repo was archived in 2024.
  evidence:
  - status: 200
    url: https://docs.recipeui.com/docs/intro
  - status: 200
    url: https://recipeui.com/
  - status: 0
    url: https://api.recipeui.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'RecipeUI is an open-source (AGPL-3.0) API client from Convi Tech, Inc., positioned as a Postman alternative with type safety built in: TypeScript-powered requests with autocomplete, auto-generated docs, and reusable API templates (collections) shared by the community, available as a web editor and a Tauri desktop app. It is a developer tool for calling other companies'' APIs rather than an API provider; it publishes no API of its own. Its GitHub repository was archived in 2024. Backed by Y Combinator.'
image: https://www.recipeui.com/opengraph-image.png
layout: provider
modified: '2026-12-23'
name: RecipeUI
nav: Providers
network: true
overview: 'RecipeUI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, API Client, Developer Tools, Open Source, and TypeScript.


  RecipeUI''s developer surface includes getting-started guide, documentation, engineering blog, and 8 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 11.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.38
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RecipeUI Domain Security
  slug: recipeui-domain-security
  summary_line: TLSv1.3 · HSTS
slug: recipeui
tags:
- Company
- API Client
- Developer Tools
- Open Source
- TypeScript
- API Testing
website: https://recipeui.com
---
