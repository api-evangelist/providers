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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: West Kite Agentic Access
  operation_count: 37
  slug: westkite-agentic-access
  summary_line: 37 operations · 11 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.westkite.com/v1
  baseurl_source: declared
  description: The Account API from West Kite, for account.
  name: West Kite Account API
  slug: westkite-account-api
- baseURL: https://app.westkite.com
  baseurl_source: declared
  description: The Agent API from West Kite, for agent.
  name: West Kite Agent API
  slug: westkite-agent-api
- baseURL: https://api.westkite.com/v1
  baseurl_source: declared
  description: The Find API from West Kite, for find.
  name: West Kite Find API
  slug: westkite-find-api
- baseURL: https://api.westkite.com/v1
  baseurl_source: declared
  description: The Meta API from West Kite, for meta.
  name: West Kite Meta API
  slug: westkite-meta-api
- baseURL: https://app.westkite.com
  baseurl_source: declared
  description: The Oauth API from West Kite, for oauth.
  name: West Kite OAuth API
  slug: westkite-oauth-api
- baseURL: https://api.westkite.com/v1
  baseurl_source: declared
  description: The Places API from West Kite, for places.
  name: West Kite Places API
  slug: westkite-places-api
- baseURL: https://api.westkite.com/v1
  baseurl_source: declared
  description: The Properties API from West Kite, for properties.
  name: West Kite Properties API
  slug: westkite-properties-api
- baseURL: https://app.westkite.com
  baseurl_source: declared
  description: The Public API from West Kite, for public.
  name: West Kite Public API
  slug: westkite-public-api
- baseURL: https://api.westkite.com/v1
  baseurl_source: declared
  description: The Research API from West Kite, for research.
  name: West Kite Research API
  slug: westkite-research-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/westkite/agentic-access/westkite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/westkite-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/westkite/plans/westkite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/westkite-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/westkite/rules/westkite-rules.yml
  title: ''
  type: Spectral
  url: rules/westkite-rules.yml
- group: design
  href: https://artifacts.apis.io/westkite/json-ld/westkite-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/westkite-context.jsonld
- group: design
  href: https://artifacts.apis.io/westkite/vocabulary/westkite-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/westkite-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/westkite/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/westkite/data-model/westkite-data-model.yml
  title: ''
  type: DataModel
  url: data-model/westkite-data-model.yml
- group: build
  href: https://artifacts.apis.io/westkite/cli/westkite-cli.yml
  title: ''
  type: CLI
  url: cli/westkite-cli.yml
- group: auth
  href: https://artifacts.apis.io/westkite/authentication/westkite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/westkite-authentication.yml
- group: design
  href: https://artifacts.apis.io/westkite/errors/westkite-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/westkite-problem-types.yml
- group: design
  href: https://artifacts.apis.io/westkite/conformance/westkite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/westkite-conformance.yml
- group: agent
  href: https://artifacts.apis.io/westkite/llms/westkite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/westkite-llms.txt
- group: other
  href: https://artifacts.apis.io/westkite/a2a/westkite-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/westkite-a2a.yml
- group: agent
  href: https://artifacts.apis.io/westkite/well-known/westkite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/westkite-well-known.yml
- group: other
  href: https://artifacts.apis.io/westkite/hosts/westkite-hosts.yml
  title: ''
  type: Hosts
  url: hosts/westkite-hosts.yml
- group: other
  href: https://artifacts.apis.io/westkite/vendors/westkite-vendors.yml
  title: ''
  type: Vendors
  url: vendors/westkite-vendors.yml
- group: build
  href: https://artifacts.apis.io/westkite/packages/westkite-packages.yml
  title: ''
  type: SDKs
  url: packages/westkite-packages.yml
- group: build
  href: https://artifacts.apis.io/westkite/packages/westkite-packages.yml
  title: ''
  type: Packages
  url: packages/westkite-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/west-kite-org
- group: auth
  href: https://artifacts.apis.io/westkite/security/westkite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/westkite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://westkite.com
- group: docs
  title: ''
  type: Documentation
  url: https://westkite.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://westkite.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://westkite.com/docs/api/quickstart
- group: operate
  title: ''
  type: Support
  url: https://westkite.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://westkite.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://westkite.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://westkite.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://westkite.com/blog
created: '2026-12-05'
description: West Kite provides a comprehensive US real‑estate and geospatial data API that aggregates property records, parcel boundaries, building footprints, ownership information, aerial imagery, risk and environmental data, permits, zoning, and more. Each field includes provenance from public sources, enabling developers to build applications for property research, market analysis, risk assessment, and compliance with reliable, up‑to‑date datasets delivered via a RESTful API.
image: https://westkite.com/social/westkite-home-20261120-v3.jpg
json_schemas:
- name: AffordableProgram
  property_count: 26
  slug: westkite-affordable-program
- name: CatalogSource
  property_count: 19
  slug: westkite-catalog-source
- name: Establishment
  property_count: 21
  slug: westkite-establishment
- name: PropertyRecord
  property_count: 21
  slug: westkite-property-record
- name: Property
  property_count: 63
  slug: westkite-property
- name: PropertySummary
  property_count: 39
  slug: westkite-property-summary
jsonld:
- class_count: 68
  name: Westkite Context
  property_count: 493
  slug: westkite-context
layout: provider
modified: '2026-12-05'
name: West Kite
nav: Providers
network: true
overview: 'West Kite publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Agent API, Find API, and 6 more. Tagged areas include Company, Real Estate, Geospatial, Data API, and Property.


  The West Kite catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  West Kite''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, support, pricing, and 22 more developer resources.'
plans:
- name: West Kite Plans Pricing
  plan_count: 5
  slug: westkite-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: West Kite API Rules
  rule_count: 55
  severity_counts:
    error: 38
    hint: 0
    info: 7
    warn: 10
  slug: westkite-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.88
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 64.5
    discoverability: 83.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: West Kite Authentication
  slug: westkite-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: West Kite Domain Security
  slug: westkite-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: westkite-agent-signup-and-account-check
  slug: westkite-agent-signup-and-account-check
  url: https://artifacts.apis.io/westkite/skills/westkite-agent-signup-and-account-check.md
- name: westkite-authenticate-user
  slug: westkite-authenticate-user
  url: https://artifacts.apis.io/westkite/skills/westkite-authenticate-user.md
- name: westkite-find-resources
  slug: westkite-find-resources
  url: https://artifacts.apis.io/westkite/skills/westkite-find-resources.md
- name: westkite-request-data
  slug: westkite-request-data
  url: https://artifacts.apis.io/westkite/skills/westkite-request-data.md
slug: westkite
tags:
- Company
- Real Estate
- Geospatial
- Data API
- Property
- Analytics
website: https://westkite.com
---
