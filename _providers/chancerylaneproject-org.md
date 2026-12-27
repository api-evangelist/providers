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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Simple guidance to help you create and implement climate‑aligned clauses
  name: Guides
  slug: guides
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/chancerylaneproject-org/conformance/chancerylaneproject-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chancerylaneproject-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chancerylaneproject-org/well-known/chancerylaneproject-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chancerylaneproject-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/chancerylaneproject-org/hosts/chancerylaneproject-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chancerylaneproject-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/chancerylaneproject-org/vendors/chancerylaneproject-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chancerylaneproject-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/chancerylaneproject-org/security/chancerylaneproject-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chancerylaneproject-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chancerylaneproject.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://chancerylaneproject.org/guides/
- group: docs
  title: ''
  type: Documentation
  url: https://chancerylaneproject.org/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://chancerylaneproject.org/guides/
- group: operate
  title: ''
  type: Support
  url: https://chancerylaneproject.org/supporters/
- group: company
  title: ''
  type: Blog
  url: https://chancerylaneproject.org/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chancerylaneproject.org/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chancerylaneproject.org/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/chancerylaneproject-org/terms/chancerylaneproject-org-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chancerylaneproject-org-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chancerylaneproject-org/privacy/chancerylaneproject-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chancerylaneproject-org-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chancerylaneproject-org/eligibility/chancerylaneproject-org-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chancerylaneproject-org-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/chancerylaneproject-org/data-license/chancerylaneproject-org-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chancerylaneproject-org-data-license.yml
coverage:
  checked: '2026-11-03'
  detail: OpenAPI spec was fetched but its title and servers do not identify the Chancery Lane Project, so ownership cannot be confirmed.
  evidence:
  - status: 200
    url: https://api.chancerylaneproject.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: The Chancery Lane Project is a UK‑registered charity that helps organisations reduce emissions by leveraging legal documents and processes. Operating in over 110 countries, it provides tools and guidance to embed climate‑positive clauses into contracts, enabling measurable impact on carbon footprints. The project publishes impact reports, resources and guidance for businesses seeking sustainable legal frameworks.
image: https://chancerylaneproject.org/wp-content/uploads/2024/04/Generic-share-image.png
layout: provider
modified: '2026-11-03'
name: The Chancery Lane Project
nav: Providers
network: true
overview: 'The Chancery Lane Project is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Charity, Climate, Sustainability, Legal Tech, and Non-Profit.


  The Chancery Lane Project''s developer surface includes documentation, getting-started guide, support, engineering blog, and 13 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 21.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.83
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chancerylaneproject-org/chancerylaneproject-org-2026-12-08T195806.png
security:
- kind: domain-security
  name: The Chancery Lane Project Domain Security
  slug: chancerylaneproject-org-domain-security
  summary_line: TLSv1.3 · DMARC
slug: chancerylaneproject-org
tags:
- Charity
- Climate
- Sustainability
- Legal Tech
- Non-Profit
website: https://chancerylaneproject.org/
---
