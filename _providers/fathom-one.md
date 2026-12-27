---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for building custom integrations with Fathom's life-sciences data automation platform, exposing dataset metadata, dataset content with audit trail, signed data and publication events. Each
  name: Fathom Integrations API
  slug: fathom-integrations-api
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/fathom-one/integrations/fathom-one-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fathom-one-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/fathom-one/changelog/fathom-one-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fathom-one-changelog.yml
- group: design
  href: https://artifacts.apis.io/fathom-one/conventions/fathom-one-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fathom-one-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fathom-one/authentication/fathom-one-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fathom-one-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fathom-one/scopes/fathom-one-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fathom-one-scopes.yml
- group: operate
  href: https://artifacts.apis.io/fathom-one/lifecycle/fathom-one-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/fathom-one-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fathom-one/lifecycle/fathom-one-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fathom-one-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fathom-one/conformance/fathom-one-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fathom-one-conformance.yml
- group: other
  href: https://artifacts.apis.io/fathom-one/hosts/fathom-one-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fathom-one-hosts.yml
- group: other
  href: https://artifacts.apis.io/fathom-one/vendors/fathom-one-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fathom-one-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fathom-one/security/fathom-one-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fathom-one-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fathom.one
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fathom.one/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fathom.one/api-guide/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fathom.one/graphql/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.fathom.one/api/
- group: operate
  title: ''
  type: StatusPage
  url: https://fathomone.statuspage.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.fathom.one/
- group: operate
  title: ''
  type: Support
  url: https://www.fathom.one/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fathom.one/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fathom.one/privacy-policy
created: '2026-12-16'
description: Fathom (fathom.one) provides data automation for life sciences and biopharma manufacturing. It ingests, extracts and transforms data from laboratory instruments, software applications and even paper or handwritten records into cleaned, contextualized, searchable data so teams can monitor and optimize operations in real time without compromising compliance. Developers can build custom integrations against the Fathom Integrations API, documented with a programmatic calling guide, a GraphQL schema and separate API release notes. Backed by Costanoa Ventures.
image: https://cdn.prod.website-files.com/643fe7de14347c111c92c6af/646132b3dea363a679ad3c0f_webclip.png
layout: provider
modified: '2026-12-16'
name: Fathom
nav: Providers
network: true
overview: 'Fathom is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biopharma, Manufacturing, and Data Automation.


  Fathom''s developer surface includes changelog, authentication, documentation, getting-started guide, API reference, support, and 15 more developer resources.'
plans:
- name: Fathom Plans Pricing
  plan_count: 0
  slug: fathom-one-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Fathom Rate Limits
  slug: fathom-one-rate-limits
scopes:
- name: Fathom Scopes
  scope_count: 1
  slug: fathom-one-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 12.1
      score: 27.6
      weight: 0.15
    base: 35.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.81
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.9
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 34.1
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Fathom Authentication
  slug: fathom-one-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Fathom Domain Security
  slug: fathom-one-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fathom-one
tags:
- Company
- Life Sciences
- Biopharma
- Manufacturing
- Data Automation
- Data Extraction
- GraphQL
- Compliance
website: https://www.fathom.one
---
