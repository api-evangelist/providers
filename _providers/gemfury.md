---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Gemfury Agentic Access
  operation_count: 15
  slug: gemfury-agentic-access
  summary_line: 15 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.fury.io
  baseurl_source: declared
  description: Retrieve account information
  name: Gemfury Accounts API
  slug: gemfury-accounts-api
- baseURL: https://api.fury.io
  baseurl_source: declared
  description: Manage collaborators and members
  name: Gemfury Members API
  slug: gemfury-members-api
- baseURL: https://api.fury.io
  baseurl_source: declared
  description: Manage packages in a Gemfury repository
  name: Gemfury Packages API
  slug: gemfury-packages-api
- baseURL: https://api.fury.io
  baseurl_source: declared
  description: Manage API tokens
  name: Gemfury Tokens API
  slug: gemfury-tokens-api
- baseURL: https://api.fury.io
  baseurl_source: declared
  description: Manage package versions
  name: Gemfury Versions API
  slug: gemfury-versions-api
artifact_total: 28
collections:
- collection_type: open
  name: Gemfury Developer Accounts API
  slug: open-gemfury-accounts-api
- collection_type: open
  name: Gemfury Developer Accounts Members API
  slug: open-gemfury-members-api
- collection_type: open
  name: Gemfury Developer Accounts Packages API
  slug: open-gemfury-packages-api
- collection_type: open
  name: Gemfury Developer Accounts Tokens API
  slug: open-gemfury-tokens-api
- collection_type: open
  name: Gemfury Developer Accounts Versions API
  slug: open-gemfury-versions-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/gemfury/overview
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/gemfury/gemfury/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/gemfury/gemfury/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/gemfury/gemfury/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/gemfury/agentic-access/gemfury-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gemfury-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gemfury/security/gemfury-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gemfury-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gemfury/authentication/gemfury-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gemfury-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://gemfury.com
- group: docs
  title: ''
  type: Documentation
  url: https://gemfury.com/help/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/gemfury
- group: company
  title: ''
  type: Blog
  url: https://fury.blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://fury.blog/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://fury.co/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fury.co/
- group: other
  title: ''
  type: X
  url: https://x.com/Gemfury
- group: build
  title: ''
  type: CLI
  url: https://gemfury.com/guide/cli/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/gemfury/gemfury
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/gemfury/cli
- group: commercial
  href: https://artifacts.apis.io/gemfury/plans/gemfury-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gemfury-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gemfury/rate-limits/gemfury-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gemfury-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gemfury/finops/gemfury-finops.yml
  title: ''
  type: FinOps
  url: finops/gemfury-finops.yml
created: '2026-06-13'
description: Gemfury is a private package repository service with a REST API for pushing and managing gems, npm, pip, composer, and other language packages for teams and organizations. It supports Gem, npm, PyPI, Go Modules, Composer, Maven, DEB, RPM, Bower, NuGet, and Rust Crates.
examples:
- key_count: 6
  name: Gemfury Create Token Example
  slug: gemfury-create-token-example
- key_count: 1
  name: Gemfury Error Example
  slug: gemfury-error-example
- key_count: 4
  name: Gemfury Get Account Example
  slug: gemfury-get-account-example
- key_count: 10
  name: Gemfury Get Version Example
  slug: gemfury-get-version-example
- key_count: 4
  name: Gemfury List Packages Example
  slug: gemfury-list-packages-example
finops:
- has_sources: false
  method: generated
  name: Gemfury Finops
  primary_unit: ''
  service_category: ''
  slug: gemfury-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gemfury.png
json_schemas:
- name: Account
  property_count: 4
  slug: gemfury-account
- name: Member
  property_count: 5
  slug: gemfury-member
- name: Package
  property_count: 7
  slug: gemfury-package
- name: Token
  property_count: 6
  slug: gemfury-token
- name: Version
  property_count: 10
  slug: gemfury-version
jsonld:
- class_count: 6
  name: Gemfury Context
  property_count: 2
  slug: gemfury-context
layout: provider
modified: '2026-06-13'
name: Gemfury
nav: Providers
network: true
overview: 'Gemfury publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Accounts API, Members API, Packages API, and 2 more. Tagged areas include Package Repository, Private Packages, Gem, npm, and PyPI.


  The Gemfury catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gemfury''s developer surface includes authentication, documentation, engineering blog, changelog, pricing, CLI, and 15 more developer resources.'
plans:
- name: Gemfury Plans Pricing
  plan_count: 14
  slug: gemfury-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: Gemfury Rate Limits
  slug: gemfury-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Gemfury — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: gemfury-jsonschema-spectral-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: base
      contribution: -1.63
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.57
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 63.3
    developer_ergonomics: 45.3
    discoverability: 73.2
    operational_transparency: 38.1
  open_source:
    applies: true
    score: 25.0
  previous_composite: 38.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gemfury/gemfury-2026-06-20T181711.png
security:
- kind: authentication
  name: Gemfury Authentication
  slug: gemfury-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Gemfury Domain Security
  slug: gemfury-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gemfury
tags:
- Package Repository
- Private Packages
- Gem
- npm
- PyPI
- Composer
- NuGet
- Go Modules
- Maven
- DEB
- RPM
- Bower
- Rust Crates
- Developer Tools
website: https://gemfury.com
---
