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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: gRPC management API for Dex covering OAuth2 client lifecycle (Create, Get, Update, Delete, List), password management (Create, Update, Delete, List, Verify), identity provider connector management (Cr
  name: Dex gRPC API
  slug: grpc-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/dex/plans/dex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dex-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dex/rate-limits/dex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dex/finops/dex-finops.yml
  title: ''
  type: FinOps
  url: finops/dex-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/dexidp/dex/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/dexidp/dex/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/dexidp/dex/blob/master/.github/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/dexidp/dex/blob/master/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/dexidp/dex/blob/master/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/dex/security/dex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dexidp.io/
- group: docs
  title: ''
  type: Documentation
  url: https://dexidp.io/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dexidp
- group: other
  title: ''
  type: Repository
  url: https://github.com/dexidp/dex
- group: commercial
  title: ''
  type: License
  url: https://github.com/dexidp/dex/blob/master/LICENSE
created: '2025-01-01'
description: A federated OpenID Connect provider that connects to other identity providers through connectors, enabling authentication for applications without handling passwords directly. Dex acts as a portal to other identity providers through connectors, making it easy to implement SSO across multiple providers. Dex is a single Go binary with pluggable storage and ships with a gRPC management API (api/v2/api.proto) for managing OAuth2 clients, passwords, connectors, and refresh tokens, alongside the standard set of OIDC endpoints.
finops:
- has_sources: false
  method: generated
  name: Dex Finops
  primary_unit: request
  service_category: API
  slug: dex-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dex.png
layout: provider
modified: '2026-04-28'
name: Dex
nav: Providers
network: true
overview: 'Dex is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Authentication, Connectors, Federation, gRPC, and Identity Provider.


  Dex''s developer surface includes documentation and 13 more developer resources.'
plans:
- name: Dex Plans Pricing
  plan_count: 3
  slug: dex-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: Dex Rate Limits
  slug: dex-rate-limits
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: base
      contribution: 5.15
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 13.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.38
  coverage:
    artifact_dirs: 9
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 65.0
  previous_composite: 17.4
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
screenshot: https://apis.io/screenshots/dex/dex-2026-06-20T175953.png
security:
- kind: domain-security
  name: Dex Domain Security
  slug: dex-domain-security
  summary_line: TLSv1.3 · HSTS
slug: dex
tags:
- Authentication
- Connectors
- Federation
- gRPC
- Identity Provider
- LDAP
- OAuth
- OpenID Connect
- SAML
- SSO
website: https://dexidp.io/
---
