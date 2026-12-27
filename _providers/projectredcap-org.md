---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The token-authenticated API built into each REDCap installation, used to move data to and from projects. External modules can add actions to it. It is one /api/ endpoint per installation; the host bel
  name: REDCap API
  slug: redcap-api
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/projectredcap-org/integrations/projectredcap-org-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/projectredcap-org-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/projectredcap-org/plans/projectredcap-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/projectredcap-org-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/projectredcap-org/changelog/projectredcap-org-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/projectredcap-org-changelog.yml
- group: design
  href: https://artifacts.apis.io/projectredcap-org/conventions/projectredcap-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/projectredcap-org-conventions.yml
- group: auth
  href: https://artifacts.apis.io/projectredcap-org/security/projectredcap-org-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/projectredcap-org-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/projectredcap-org/security/projectredcap-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/projectredcap-org-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/projectredcap-org/authentication/projectredcap-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/projectredcap-org-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://github.com/vanderbilt-redcap/external-module-framework-docs/blob/master/versions/README.md
- group: design
  href: https://artifacts.apis.io/projectredcap-org/lifecycle/projectredcap-org-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/projectredcap-org-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/projectredcap-org/errors/projectredcap-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/projectredcap-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/projectredcap-org/conformance/projectredcap-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/projectredcap-org-conformance.yml
- group: other
  href: https://artifacts.apis.io/projectredcap-org/hosts/projectredcap-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/projectredcap-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/projectredcap-org/vendors/projectredcap-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/projectredcap-org-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://projectredcap.org/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/vanderbilt-redcap/external-module-framework-docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vanderbilt-redcap
- group: operate
  title: ''
  type: Support
  url: https://projectredcap.org/resources/community/
- group: start
  title: ''
  type: SignUp
  url: https://projectredcap.org/join/
- group: start
  title: ''
  type: Login
  url: https://redcap.vumc.org/community/
- group: commercial
  title: ''
  type: Pricing
  url: https://projectredcap.org/about/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://projectredcap.org/join/termsofuse/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://projectredcap.org/software/mobile-app/privacypolicy/
- group: commercial
  href: https://artifacts.apis.io/projectredcap-org/terms/projectredcap-org-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/projectredcap-org-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/projectredcap-org/privacy/projectredcap-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/projectredcap-org-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/projectredcap-org/eligibility/projectredcap-org-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/projectredcap-org-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/projectredcap-org/data-license/projectredcap-org-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/projectredcap-org-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: REDCap's core API reference at redcap.vumc.org/api/help/ serves a login form, and each licensed institution runs its own /api/ endpoint, so the only public API documentation is the External Module Framework's Module API page on GitHub.
  evidence:
  - status: 200
    url: https://redcap.vumc.org/api/help/
  - status: 200
    url: https://redcap.vumc.org/community/
  - status: 501
    url: https://redcap.vumc.org/api/
  reason: customer-only-docs
  state: gated
created: '2026-10-30'
description: 'REDCap (Research Electronic Data Capture) is secure web software for building and managing online surveys and research databases, created at Vanderbilt and licensed at no cost to non-profit members of the REDCap Consortium. Each institution installs and runs its own server, so there is no central API host: every installation exposes its own token-authenticated /api/ endpoint, and the core API reference sits behind that installation''s login.'
layout: provider
modified: '2026-10-30'
name: REDCap (Vanderbilt)
nav: Providers
network: true
overview: 'REDCap (Vanderbilt) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Research, Clinical Research, Surveys, and Data Capture.


  REDCap (Vanderbilt)''s developer surface includes changelog, authentication, documentation, support, signup flow, pricing, and 20 more developer resources.'
plans:
- name: REDCap (Vanderbilt) Plans Pricing
  plan_count: 1
  slug: projectredcap-org-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: REDCap (Vanderbilt) Rate Limits
  slug: projectredcap-org-rate-limits
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 12.1
      score: 24.8
      weight: 0.15
    base: 31.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.33
  coverage:
    artifact_dirs: 21
    catalog_earned: 43.0
    catalog_earned_first_party: 8.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 62.5
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.3
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: REDCap (Vanderbilt) Authentication
  slug: projectredcap-org-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: REDCap (Vanderbilt) Domain Security
  slug: projectredcap-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: REDCap (Vanderbilt) Trust Center
  slug: projectredcap-org-trust-center
  summary_line: trust center published
slug: projectredcap-org
tags:
- Company
- Research
- Clinical Research
- Surveys
- Data Capture
- Healthcare
- Self-Hosted
website: https://projectredcap.org/
---
