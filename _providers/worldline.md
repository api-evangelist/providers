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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-11-28'
api_count: 1
apis:
- baseURL: https://api.acquiring.worldline-solutions.com
  baseurl_source: declared
  description: Worldline Acquiring API provides partners integration for payment services.
  name: Acquiring API
  slug: acquiring-api
artifact_total: 3
asyncapis:
- description: ''
  name: Worldline Webhooks
  slug: worldline-webhooks
common:
- group: design
  href: https://artifacts.apis.io/worldline/asyncapi/worldline-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/worldline-webhooks.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.connect.worldline-solutions.com/documentation/api-versioning/
- group: design
  href: https://artifacts.apis.io/worldline/lifecycle/worldline-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/worldline-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/worldline/errors/worldline-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/worldline-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/worldline/conformance/worldline-conformance.yml
  title: ''
  type: Conformance
  url: conformance/worldline-conformance.yml
- group: other
  href: https://artifacts.apis.io/worldline/hosts/worldline-hosts.yml
  title: ''
  type: Hosts
  url: hosts/worldline-hosts.yml
- group: other
  href: https://artifacts.apis.io/worldline/vendors/worldline-vendors.yml
  title: ''
  type: Vendors
  url: vendors/worldline-vendors.yml
- group: build
  href: https://artifacts.apis.io/worldline/packages/worldline-packages.yml
  title: ''
  type: SDKs
  url: packages/worldline-packages.yml
- group: build
  href: https://artifacts.apis.io/worldline/packages/worldline-packages.yml
  title: ''
  type: Packages
  url: packages/worldline-packages.yml
- group: start
  title: ''
  type: Login
  url: https://worldline.com/en/home/top-navigation/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.connect.worldline-solutions.com/getting-started/index
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/worldline
- group: auth
  href: https://artifacts.apis.io/worldline/security/worldline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worldline-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://worldline.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.acquiring.worldline-solutions.com/api-reference
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.worldline.com/en/home
- group: operate
  title: ''
  type: Support
  url: https://support.worldline.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.worldline.com/en/compliancy/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.worldline.com/en/compliancy/terms-of-use
created: '2026-11-08'
description: Worldline is a global payments and financial services provider offering acquiring, processing, and digital payment solutions for merchants and partners. Through its developer portal, Worldline exposes APIs that enable partners to integrate card‑based authorizations, refunds, recurring payments, and other transaction services. The platform supports multiple currencies, strong customer authentication, and comprehensive reporting, helping businesses streamline payment operations worldwide.
layout: provider
modified: '2026-11-08'
name: Worldline
nav: Providers
network: true
overview: 'Worldline is listed with 1 API on the [APIs.io](https://apis.io/) network: Acquiring API. Tagged areas include Payments, Financial Services, Acquiring, and Partners.


  The Worldline catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Worldline''s developer surface includes getting-started guide, documentation, support, and 16 more developer resources.'
random_paper: 14
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 19.5
      score: 11.6
      weight: 0.15
    base: 33.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.71
  coverage:
    artifact_dirs: 14
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 4.5
    contract_quality: 45.6
    developer_ergonomics: 42.9
    discoverability: 53.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Worldline Domain Security
  slug: worldline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: worldline
tags:
- Payments
- Financial Services
- Acquiring
- Partners
website: https://worldline.com/
---
