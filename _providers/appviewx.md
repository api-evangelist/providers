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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation is not publicly machine-readable; attempts to fetch OpenAPI specs returned 404 on both api and docs hosts.
  name: Appviewx API
  slug: appviewx-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.appviewx.com/feed/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.appviewx.com/
- group: agent
  href: https://artifacts.apis.io/appviewx/well-known/appviewx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/appviewx-well-known.yml
- group: other
  href: https://artifacts.apis.io/appviewx/hosts/appviewx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/appviewx-hosts.yml
- group: other
  href: https://artifacts.apis.io/appviewx/vendors/appviewx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/appviewx-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.appviewx.com/terms-of-service/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.appviewx.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.appviewx.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/appviewx
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.appviewx.com/2026.2.0/appviewx_setup.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.appviewx.com/
- group: auth
  href: https://artifacts.apis.io/appviewx/security/appviewx-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/appviewx-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/appviewx/security/appviewx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appviewx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.appviewx.com
- group: commercial
  href: https://artifacts.apis.io/appviewx/terms/appviewx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/appviewx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/appviewx/privacy/appviewx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/appviewx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/appviewx/eligibility/appviewx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/appviewx-eligibility.yml
created: '2026-09-25'
description: AppViewX provides machine and AI agent identity security solutions, offering certificate lifecycle management, PKI modernization, post‑quantum cryptography readiness, and comprehensive compliance tools for enterprises. Their platform automates identity governance, secure code signing, and IoT device security, helping organizations manage digital certificates and keys at scale.
layout: provider
modified: '2026-10-06'
name: Appviewx
nav: Providers
network: true
overview: 'Appviewx is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Identity, PKI, Certificate Management, and Artificial Intelligence.


  Appviewx''s developer surface includes getting-started guide, documentation, and 15 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    base: 19.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.07
  coverage:
    artifact_dirs: 13
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 60.7
    operational_transparency: 11.9
  previous_composite: 20.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/appviewx/appviewx-2026-10-11T100025.png
security:
- kind: domain-security
  name: Appviewx Domain Security
  slug: appviewx-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Appviewx Trust Center
  slug: appviewx-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
slug: appviewx
tags:
- Security
- Identity
- PKI
- Certificate Management
- Artificial Intelligence
website: https://www.appviewx.com
---
