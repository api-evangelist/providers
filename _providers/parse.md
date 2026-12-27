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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
  score: 25.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'HTTP+JSON REST API for the Parse Platform: object CRUD and queries, users and sessions, roles, files, analytics and push. Parse Server is self-hosted, so the base URL is the operator''s own Parse Serve'
  name: Parse REST API
  slug: parse-rest-api
artifact_total: 5
asyncapis:
- description: ''
  name: Parse Webhooks
  slug: parse-webhooks
common:
- group: other
  title: Facebook
  type: ParentCompany
  url: https://apis.io/providers/facebook/
- group: company
  title: ''
  type: Website
  url: https://parseplatform.org
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.parseplatform.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.parseplatform.org/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.parseplatform.org/rest/guide/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.parseplatform.org/parse-server/guide/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parse-community
- group: company
  title: ''
  type: Blog
  url: https://blog.parseplatform.org/
- group: operate
  title: ''
  type: Support
  url: https://community.parseplatform.org/
- group: build
  href: https://artifacts.apis.io/parse/packages/parse-packages.yml
  title: ''
  type: Packages
  url: packages/parse-packages.yml
- group: build
  href: https://artifacts.apis.io/parse/packages/parse-packages.yml
  title: ''
  type: SDKs
  url: packages/parse-packages.yml
- group: auth
  href: https://artifacts.apis.io/parse/authentication/parse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parse-authentication.yml
- group: design
  href: https://artifacts.apis.io/parse/conventions/parse-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parse-conventions.yml
- group: design
  href: https://artifacts.apis.io/parse/conventions/parse-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/parse-conventions.yml
- group: design
  href: https://artifacts.apis.io/parse/errors/parse-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/parse-error-codes.yml
- group: design
  href: https://artifacts.apis.io/parse/asyncapi/parse-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/parse-webhooks.yml
- group: design
  href: https://artifacts.apis.io/parse/lifecycle/parse-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/parse-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/parse/lifecycle/parse-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/parse-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/parse/changelog/parse-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/parse-changelog.yml
- group: design
  href: https://artifacts.apis.io/parse/data-model/parse-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parse-data-model.yml
- group: agent
  href: https://artifacts.apis.io/parse/mcp/parse-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/parse-mcp.yml
- group: agent
  href: https://artifacts.apis.io/parse/llms/parse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parse-llms.txt
- group: agent
  href: https://artifacts.apis.io/parse/well-known/parse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parse-well-known.yml
- group: auth
  href: https://artifacts.apis.io/parse/security/parse-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/parse-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/parse/security/parse-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/parse-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/parse/security/parse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parse-domain-security.yml
- group: design
  href: https://artifacts.apis.io/parse/conformance/parse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parse-conformance.yml
created: '2026-07-17'
description: Parse is an open-source Backend-as-a-Service (BaaS). Originally the mobile backend company founded in 2011, backed by GV and DCVC, and acquired by Facebook in 2013 before the hosted parse.com service was shut down in 2017, Parse now lives on as the community-maintained Parse Platform. It centers on Parse Server, a self-hostable Node.js/Express backend, paired with first-party client SDKs for JavaScript, Apple (iOS/macOS), Android, Flutter/Dart, PHP, .NET, Swift and Arduino. Parse exposes a documented REST API over HTTP+JSON providing a schemaless object store, user authentication and sessions, roles and ACL/class-level permissions, file storage, rich queries, Cloud Code, Cloud Code Webhooks, LiveQuery real-time subscriptions, analytics and push notifications.
image: https://raw.githubusercontent.com/parse-community/parse-server/alpha/.github/parse-server-logo.png
layout: provider
modified: '2026-07-20'
name: Parse
nav: Providers
network: true
overview: 'Parse is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Backend-as-a-Service, Mobile, Open Source, and REST API.


  The Parse catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Parse''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, changelog, and 20 more developer resources.'
random_paper: 19
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    base: 35.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.01
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 37.0
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/parse/parse-2026-08-07T191458.png
security:
- kind: authentication
  name: Parse Authentication
  slug: parse-authentication
  summary_line: apiKey · 5 schemes
- kind: domain-security
  name: Parse Domain Security
  slug: parse-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Parse Vulnerability Disclosure
  slug: parse-vulnerability-disclosure
  summary_line: contact published
slug: parse
tags:
- Company
- Backend-as-a-Service
- Mobile
- Open Source
- REST API
- Database
- Authentication
- Push Notifications
- Real-Time
website: https://parseplatform.org
---
