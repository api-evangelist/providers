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
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 23.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Packagist Agentic Access
  operation_count: 13
  slug: packagist-agentic-access
  summary_line: 13 operations · 3 acting
api_count: 1
apis:
- baseURL: https://repo.packagist.org
  baseurl_source: declared
  description: Composer v2 static metadata and change tracking.
  name: Packagist Metadata API
  slug: packagist-metadata-api
- baseURL: https://repo.packagist.org
  baseurl_source: declared
  conformant_ops: 1
  description: Discover and manage Composer packages.
  name: Packagist Packages API
  slug: packagist-packages-api
- baseURL: https://repo.packagist.org
  baseurl_source: declared
  description: Search the Packagist registry.
  name: Packagist Search API
  slug: packagist-search-api
- baseURL: https://repo.packagist.org
  baseurl_source: declared
  description: PHP security advisory database.
  name: Packagist Security API
  slug: packagist-security-api
- baseURL: https://repo.packagist.org
  baseurl_source: declared
  conformant_ops: 1
  description: Download and registry statistics.
  name: Packagist Statistics API
  slug: packagist-statistics-api
artifact_total: 37
collections:
- collection_type: open
  name: Packagist API
  slug: open-packagist-api
- collection_type: open
  name: Packagist Metadata API
  slug: open-packagist-metadata-api
- collection_type: open
  name: Packagist Metadata Packages API
  slug: open-packagist-packages-api
- collection_type: open
  name: Packagist Metadata Search API
  slug: open-packagist-search-api
- collection_type: open
  name: Packagist Metadata Security API
  slug: open-packagist-security-api
- collection_type: open
  name: Packagist Metadata Statistics API
  slug: open-packagist-statistics-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/packagist/overview
- group: other
  href: https://artifacts.apis.io/packagist/capabilities/packagist-capability-edges.yml
  title: Packagist Business Capability Map
  type: CapabilityMap
  url: capabilities/packagist-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://packagist.org
- group: agent
  href: https://artifacts.apis.io/packagist/agentic-access/packagist-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/packagist-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/packagist/security/packagist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/packagist-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/packagist/authentication/packagist-authentication.yml
  title: ''
  type: Authentication
  url: authentication/packagist-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://packagist.org
- group: docs
  title: ''
  type: Documentation
  url: https://packagist.org/apidoc
- group: docs
  title: Composer Documentation
  type: Documentation
  url: https://getcomposer.org/doc/
- group: company
  title: ''
  type: About
  url: https://packagist.org/about
- group: other
  title: ''
  type: Statistics
  url: https://packagist.org/statistics
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/composer
- group: build
  title: composer/packagist (source)
  type: GitHubRepository
  url: https://github.com/composer/packagist
- group: build
  title: composer/composer (CLI / resolver)
  type: GitHubRepository
  url: https://github.com/composer/composer
- group: build
  title: composer/satis (static repo generator)
  type: GitHubRepository
  url: https://github.com/composer/satis
- group: build
  title: composer/semver
  type: GitHubRepository
  url: https://github.com/composer/semver
- group: build
  title: composer/spdx-licenses
  type: GitHubRepository
  url: https://github.com/composer/spdx-licenses
- group: build
  title: composer/class-map-generator
  type: GitHubRepository
  url: https://github.com/composer/class-map-generator
- group: build
  title: composer/ca-bundle
  type: GitHubRepository
  url: https://github.com/composer/ca-bundle
- group: build
  title: composer/api-surface-check
  type: GitHubRepository
  url: https://github.com/composer/api-surface-check
- group: build
  title: composer/docker
  type: GitHubRepository
  url: https://github.com/composer/docker
- group: build
  title: Composer (PHP Dependency Manager)
  type: Tools
  url: https://getcomposer.org/
- group: build
  title: Satis (static Composer repo generator)
  type: Tools
  url: https://github.com/composer/satis
- group: docs
  title: Composer Basic Usage
  type: Documentation
  url: https://getcomposer.org/doc/01-basic-usage.md
- group: docs
  title: composer.json Schema
  type: Documentation
  url: https://getcomposer.org/doc/04-schema.md
- group: docs
  title: Composer Version Constraints
  type: Documentation
  url: https://getcomposer.org/doc/articles/versions.md
- group: docs
  title: Updating Packages
  type: Documentation
  url: https://packagist.org/about#how-to-update-packages
- group: auth
  title: API Authentication
  type: Authentication
  url: https://packagist.org/apidoc#authentication
- group: start
  title: ''
  type: Signup
  url: https://packagist.org/register/
- group: start
  title: ''
  type: Login
  url: https://packagist.org/login/
- group: auth
  title: User Profile (API Tokens)
  type: APIKeys
  url: https://packagist.org/profile/
- group: auth
  title: ''
  type: SecurityAdvisories
  url: https://packagist.org/apidoc#list-security-advisories
- group: auth
  title: FriendsOfPHP/security-advisories
  type: SecurityAdvisories
  url: https://github.com/FriendsOfPHP/security-advisories
- group: other
  title: Packagist Mirrors
  type: Mirror
  url: https://packagist.org/mirrors
- group: start
  title: Private Packagist (commercial sibling)
  type: Sandbox
  url: https://packagist.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://packagist.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://packagist.com/terms-of-service
- group: commercial
  title: MIT License
  type: License
  url: https://github.com/composer/packagist/blob/main/LICENSE
- group: company
  title: ''
  type: Blog
  url: https://blog.packagist.com/
- group: operate
  title: ''
  type: Forums
  url: https://github.com/composer/packagist/discussions
- group: operate
  title: ''
  type: Issues
  url: https://github.com/composer/packagist/issues
- group: commercial
  href: https://artifacts.apis.io/packagist/plans/packagist-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/packagist-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/packagist/rate-limits/packagist-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/packagist-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/packagist/data-license/packagist-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/packagist-data-license.yml
created: '2026-05-25T00:00:00.000Z'
description: Packagist is the default package repository for Composer, the PHP dependency manager. It indexes over 454,000 open-source PHP packages — versions, dependencies, maintainers, download statistics, security advisories — and exposes them through a free public HTTP API plus a high-throughput static Composer v2 metadata mirror at repo.packagist.org. Packagist is MIT-licensed open source (composer/packagist on GitHub) and is operated by the Composer team, with funding from Private Packagist (the commercial hosted/self-hosted sibling product at packagist.com) and infrastructure sponsorships from Bunny.net and Aikido. Together with the Composer CLI, the SemVer library, the SPDX licenses helper, and the Satis static repository generator, Packagist anchors PHP's modern software supply chain.
examples:
- key_count: 2
  name: Packagist Get Package Example
  slug: packagist-get-package-example
- key_count: 2
  name: Packagist Search Example
  slug: packagist-search-example
- key_count: 2
  name: Packagist Security Advisories Example
  slug: packagist-security-advisories-example
features:
- 454,128 packages, 5.58 million versions, 181 billion+ installs since April 2012
- Default Composer package repository for the PHP ecosystem
- Static Composer v2 metadata mirror at repo.packagist.org with long-lived caching
- Bearer token auth with SAFE (read/update) and MAIN (create/edit) token classes
- 24-hour rolling change feed for mirror operators and dependency scanners
- Security advisories API aggregating FriendsOfPHP, GitHub Advisory Database, and PSA sources
- Webhook-driven auto-updates from GitHub, Bitbucket, GitLab, and Gitea
- Algolia-powered package search across name, tags, and type
- Per-package and per-version download statistics
- Commercial sibling Private Packagist for private/hosted/self-hosted Composer repositories
- MIT-licensed open source codebase (composer/packagist) — operated, not designed for reuse
- Funded by Private Packagist subscriptions plus Bunny.net (CDN) and Aikido (security) sponsorships
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/packagist.png
json_schemas:
- name: Packagist Package
  property_count: 20
  slug: packagist-package
- name: Packagist Security Advisory
  property_count: 11
  slug: packagist-security-advisory
json_structures:
- name: Packagist Package Structure
  property_count: 0
  slug: packagist-package-structure
jsonld:
- class_count: 35
  name: Packagist Context
  property_count: 4
  slug: packagist-context
layout: provider
modified: '2026-09-16'
name: Packagist
nav: Providers
network: true
overview: 'Packagist publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Metadata API, Packages API, Search API, and 2 more. Tagged areas include Composer, PHP, Package Registry, Dependency Management, and Open Source.


  The Packagist catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Packagist''s developer surface includes authentication, developer portal, documentation, tooling, signup flow, sandbox, engineering blog, and 37 more developer resources.'
plans:
- name: Packagist Plans Pricing
  plan_count: 3
  slug: packagist-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: Packagist Rate Limits
  slug: packagist-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Packagist — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: packagist-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Packagist API Rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 3
  slug: packagist-rules
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.71
  coverage:
    artifact_dirs: 21
    catalog_earned: 68.0
    catalog_earned_first_party: 0.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 27.3
    contract_quality: 66.6
    developer_ergonomics: 45.3
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 39.7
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
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/packagist/packagist-2026-06-20T191311.png
security:
- kind: authentication
  name: Packagist Authentication
  slug: packagist-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Packagist Domain Security
  slug: packagist-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: packagist
tags:
- Composer
- PHP
- Package Registry
- Dependency Management
- Open Source
- Developer Tools
- Software Supply Chain
- Security Advisories
website: https://packagist.org
---
