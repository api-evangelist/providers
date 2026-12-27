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
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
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
    pagination_ratio: false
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
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: Verdaccio Agentic Access
  operation_count: 24
  slug: verdaccio-agentic-access
  summary_line: 24 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'The Verdaccio npm Registry REST API implements the CommonJS Compliant Package Registry specification, providing endpoints to publish, retrieve, search, and delete npm packages. It supports JWT tokens '
  name: Verdaccio npm Registry API
  slug: verdaccio-npm-registry-api
- baseURL: http://localhost:4873
  baseurl_source: declared
  description: Manage dist-tags for packages
  name: Verdaccio Dist Tags API
  slug: verdaccio-dist-tags-api
- baseURL: http://localhost:4873
  baseurl_source: declared
  description: Retrieve package metadata and tarballs
  name: Verdaccio Packages API
  slug: verdaccio-packages-api
- baseURL: http://localhost:4873
  baseurl_source: declared
  description: User profile management
  name: Verdaccio Profile API
  slug: verdaccio-profile-api
- baseURL: http://localhost:4873
  baseurl_source: declared
  description: Publish, update, and unpublish packages
  name: Verdaccio Publish API
  slug: verdaccio-publish-api
- baseURL: http://localhost:4873
  baseurl_source: declared
  description: Search the registry
  name: Verdaccio Search API
  slug: verdaccio-search-api
- baseURL: http://localhost:4873
  baseurl_source: declared
  description: API token management
  name: Verdaccio Tokens API
  slug: verdaccio-tokens-api
- baseURL: http://localhost:4873
  baseurl_source: declared
  description: User authentication and management
  name: Verdaccio User API
  slug: verdaccio-user-api
- baseURL: http://localhost:4873
  baseurl_source: declared
  description: Utility endpoints
  name: Verdaccio Utility API
  slug: verdaccio-utility-api
artifact_total: 32
collections:
- collection_type: open
  name: Verdaccio npm Registry dist-tags API
  slug: open-verdaccio-dist-tags-api
- collection_type: open
  name: Verdaccio npm Registry dist-tags packages API
  slug: open-verdaccio-packages-api
- collection_type: open
  name: Verdaccio npm Registry dist-tags profile API
  slug: open-verdaccio-profile-api
- collection_type: open
  name: Verdaccio npm Registry dist-tags publish API
  slug: open-verdaccio-publish-api
- collection_type: open
  name: Verdaccio npm Registry dist-tags search API
  slug: open-verdaccio-search-api
- collection_type: open
  name: Verdaccio npm Registry dist-tags tokens API
  slug: open-verdaccio-tokens-api
- collection_type: open
  name: Verdaccio npm Registry dist-tags user API
  slug: open-verdaccio-user-api
- collection_type: open
  name: Verdaccio npm Registry dist-tags utility API
  slug: open-verdaccio-utility-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/verdaccio/verdaccio/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/verdaccio/verdaccio/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/verdaccio/verdaccio/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/verdaccio/verdaccio/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/verdaccio/verdaccio/blob/master/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/verdaccio/verdaccio/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/verdaccio/agentic-access/verdaccio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/verdaccio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/verdaccio/security/verdaccio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verdaccio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/verdaccio/authentication/verdaccio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/verdaccio-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.verdaccio.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.verdaccio.org/docs/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/verdaccio
- group: company
  title: ''
  type: Blog
  url: https://www.verdaccio.org/blog/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/7qWJxBf
- group: company
  title: ''
  type: Bluesky
  url: https://bsky.app/profile/verdaccio.org
- group: other
  title: ''
  type: Docker
  url: https://hub.docker.com/r/verdaccio/verdaccio
- group: other
  title: ''
  type: Sponsorship
  url: https://opencollective.com/verdaccio
- group: commercial
  href: https://artifacts.apis.io/verdaccio/plans/verdaccio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/verdaccio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/verdaccio/rate-limits/verdaccio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/verdaccio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/verdaccio/finops/verdaccio-finops.yml
  title: ''
  type: FinOps
  url: finops/verdaccio-finops.yml
- group: commercial
  href: https://artifacts.apis.io/verdaccio/data-license/verdaccio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/verdaccio-data-license.yml
created: 2026-06-13
description: Verdaccio is an open-source, lightweight private npm proxy registry built in Node.js that enables organizations to host, cache, and manage packages privately. It implements the CommonJS Compliant Package Registry specification and provides a REST API for publishing, searching, and managing npm packages in self-hosted or cloud-deployed environments. Verdaccio supports JWT and Basic Auth token authentication, rate limiting, pluggable storage backends, and seamless proxying of upstream registries such as npmjs.org.
examples:
- key_count: 6
  name: Verdaccio Login Request Example
  slug: verdaccio-login-request-example
- key_count: 6
  name: Verdaccio Publish Package Example
  slug: verdaccio-publish-package-example
- key_count: 3
  name: Verdaccio Search Results Example
  slug: verdaccio-search-results-example
- key_count: 3
  name: Verdaccio Token Create Example
  slug: verdaccio-token-create-example
finops:
- has_sources: false
  method: generated
  name: Verdaccio Finops
  primary_unit: ''
  service_category: ''
  slug: verdaccio-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/verdaccio.png
json_schemas:
- name: Verdaccio Package Manifest
  property_count: 8
  slug: verdaccio-package-manifest
- name: Verdaccio Publish Request
  property_count: 6
  slug: verdaccio-publish-request
- name: Verdaccio Search Results
  property_count: 3
  slug: verdaccio-search-results
jsonld:
- class_count: 35
  name: Verdaccio Context
  property_count: 9
  slug: verdaccio-context
layout: provider
modified: '2026-06-13'
name: Verdaccio
nav: Providers
network: true
overview: 'Verdaccio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Dist Tags API, Packages API, Profile API, and 6 more. Tagged areas include npm, Registry, Package Manager, Private Registry, and Proxy.


  The Verdaccio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Verdaccio''s developer surface includes authentication, documentation, engineering blog, and 18 more developer resources.'
plans:
- name: Verdaccio Plans Pricing
  plan_count: 2
  slug: verdaccio-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Verdaccio Rate Limits
  slug: verdaccio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Verdaccio — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: verdaccio-jsonschema-spectral-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    - against: base
      contribution: 6.87
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.07
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.3
    catalog_earned_first_party: 0.0
    catalog_gap: 67.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 57.5
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 100.0
  previous_composite: 38.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/verdaccio/verdaccio-2026-06-20T200918.png
security:
- kind: authentication
  name: Verdaccio Authentication
  slug: verdaccio-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Verdaccio Domain Security
  slug: verdaccio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: verdaccio
tags:
- npm
- Registry
- Package Manager
- Private Registry
- Proxy
- Node.js
- Open Source
- Self-Hosted
- YARN
- pnpm
- Docker
- Kubernetes
website: https://www.verdaccio.org/
---
