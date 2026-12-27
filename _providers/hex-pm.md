---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 3
  name: Hex.pm Agentic Access
  operation_count: 45
  slug: hex-pm-agentic-access
  summary_line: 45 operations · 23 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://hex.pm/api
  baseurl_source: declared
  description: API key creation and management.
  name: Hex.pm API Keys API
  slug: hex-pm-api-keys-api
- baseURL: https://hex.pm/api
  baseurl_source: declared
  description: Authentication verification.
  name: Hex.pm Authentication API
  slug: hex-pm-authentication-api
- baseURL: https://hex.pm/api
  baseurl_source: declared
  description: HexDocs package documentation.
  name: Hex.pm Documentation API
  slug: hex-pm-documentation-api
- baseURL: https://hex.pm/api
  baseurl_source: declared
  conformant_ops: 1
  description: API index and discovery.
  name: Hex.pm Index API
  slug: hex-pm-index-api
- baseURL: https://hex.pm/api
  baseurl_source: declared
  conformant_ops: 0
  description: Organization and member management.
  name: Hex.pm Organizations API
  slug: hex-pm-organizations-api
- baseURL: https://hex.pm/api
  baseurl_source: declared
  conformant_ops: 1
  description: Package ownership management.
  name: Hex.pm Package Owners API
  slug: hex-pm-package-owners-api
- baseURL: https://hex.pm/api
  baseurl_source: declared
  conformant_ops: 2
  description: Package search and metadata.
  name: Hex.pm Packages API
  slug: hex-pm-packages-api
- baseURL: https://hex.pm/api
  baseurl_source: declared
  description: Package release publishing and management.
  name: Hex.pm Releases API
  slug: hex-pm-releases-api
- baseURL: https://hex.pm/api
  baseurl_source: declared
  conformant_ops: 1
  description: Hex repository management.
  name: Hex.pm Repositories API
  slug: hex-pm-repositories-api
- baseURL: https://hex.pm/api
  baseurl_source: declared
  description: User account management.
  name: Hex.pm Users API
  slug: hex-pm-users-api
- baseURL: https://hex.pm/api
  baseurl_source: declared
  description: Utility endpoints.
  name: Hex.pm Utilities API
  slug: hex-pm-utilities-api
- baseURL: https://hex.pm/api
  baseurl_source: declared
  description: OAuth2 Device Authorization Grant flow.
  name: Hex.pm O Auth API
  slug: hex-pm-oauth-api
artifact_total: 37
collections:
- collection_type: open
  name: Hex.pm API Keys API
  slug: open-hex-pm-api-keys-api
- collection_type: open
  name: Hex.pm API Keys Authentication API
  slug: open-hex-pm-authentication-api
- collection_type: open
  name: Hex.pm API Keys Documentation API
  slug: open-hex-pm-documentation-api
- collection_type: open
  name: Hex.pm API Keys Index API
  slug: open-hex-pm-index-api
- collection_type: open
  name: Hex.pm API Keys OAuth API
  slug: open-hex-pm-oauth-api
- collection_type: open
  name: Hex.pm API Keys Organizations API
  slug: open-hex-pm-organizations-api
- collection_type: open
  name: Hex.pm API Keys Package Owners API
  slug: open-hex-pm-package-owners-api
- collection_type: open
  name: Hex.pm API Keys Packages API
  slug: open-hex-pm-packages-api
- collection_type: open
  name: Hex.pm API Keys Releases API
  slug: open-hex-pm-releases-api
- collection_type: open
  name: Hex.pm API Keys Repositories API
  slug: open-hex-pm-repositories-api
- collection_type: open
  name: Hex.pm API Keys Users API
  slug: open-hex-pm-users-api
- collection_type: open
  name: Hex.pm API Keys Utilities API
  slug: open-hex-pm-utilities-api
common:
- group: commercial
  href: https://artifacts.apis.io/hex-pm/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/hex-pm/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hex-pm/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: other
  href: https://artifacts.apis.io/hex-pm/capabilities/hex-pm-capability-edges.yml
  title: Hex.pm Business Capability Map
  type: CapabilityMap
  url: capabilities/hex-pm-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.hex.pm/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/hexpm/hexpm/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/hexpm/.github/blob/main/CODE_OF_CONDUCT.md
- group: agent
  href: https://artifacts.apis.io/hex-pm/agentic-access/hex-pm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hex-pm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hex-pm/security/hex-pm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hex-pm-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hex-pm/authentication/hex-pm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hex-pm-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hexpm
- group: commercial
  title: ''
  type: Pricing
  url: https://hex.pm/pricing
- group: operate
  title: ''
  type: Status
  url: https://status.hex.pm
- group: company
  title: ''
  type: Blog
  url: https://hex.pm/blog
- group: company
  title: ''
  type: About
  url: https://hex.pm/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hex.pm/policies/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hex.pm/policies/privacy
- group: build
  title: ''
  type: CodeOfConduct
  url: https://hex.pm/policies/codeofconduct
- group: auth
  title: ''
  type: SecurityAdvisories
  url: https://osv.dev/list?ecosystem=Hex
- group: start
  title: ''
  type: Login
  url: https://hex.pm/login
- group: start
  title: ''
  type: Register
  url: https://hex.pm/signup
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/hexpm/hexpm
- group: operate
  title: ''
  type: Contact
  url: mailto:support@hex.pm
- group: other
  href: https://artifacts.apis.io/hex-pm/privacy/hex-pm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hex-pm-privacy-policy.yml
created: '2026-06-13'
description: Package registry for the Erlang and Elixir ecosystems with a REST API for searching packages, accessing metadata, managing releases, user authentication, and organization management. Supports public and private packages with HexDocs integration.
examples:
- key_count: 4
  name: Create Api Key
  slug: create-api-key
- key_count: 4
  name: Get Package
  slug: get-package
- key_count: 4
  name: Search Packages
  slug: search-packages
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hex-pm.png
json_schemas:
- name: Hex.pm API Key
  property_count: 7
  slug: api-key
- name: Hex.pm Package
  property_count: 10
  slug: package
- name: Hex.pm Release
  property_count: 13
  slug: release
layout: provider
modified: '2026-06-13'
name: Hex.pm
nav: Providers
network: true
overview: 'Hex.pm publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including API Keys API, Authentication API, Documentation API, and 9 more. Tagged areas include Package Registry, Erlang, Elixir, Gleam, and BEAM.


  The Hex.pm catalog on APIs.io includes 1 Spectral governance ruleset.


  Hex.pm''s developer surface includes authentication, pricing, status page, engineering blog, and 20 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 31
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Hex.pm — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: hex-pm-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 15.1
      score: 13.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.39
  coverage:
    artifact_dirs: 21
    catalog_earned: 43.3
    catalog_earned_first_party: 0.0
    catalog_gap: 71.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 9.8
    contract_quality: 54.3
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 33.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hex-pm/hex-pm-2026-06-20T182659.png
security:
- kind: authentication
  name: Hex.pm Authentication
  slug: hex-pm-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Hex.pm Domain Security
  slug: hex-pm-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hex-pm
tags:
- Package Registry
- Erlang
- Elixir
- Gleam
- BEAM
- Open Source
- Package Manager
website: https://www.hex.pm/
---
