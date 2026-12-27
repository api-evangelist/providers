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
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.veritas.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.veritas.com/solution/api
- group: operate
  title: ''
  type: Support
  url: https://www.veritas.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.veritas.com/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VeritasOS
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.veritas.com/company/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.veritas.com/company/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.veritas.com/why-veritas/trust/compliance
- group: auth
  href: https://artifacts.apis.io/veritas-software/security/veritas-software-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/veritas-software-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/veritas-software/security/veritas-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veritas-software-domain-security.yml
created: '2026-07-17'
description: Veritas Technologies (originally Veritas Software) is an enterprise data management and protection vendor whose products — NetBackup, Alta, Backup Exec, and InfoScale — expose RESTful APIs for automating backup, recovery, storage provisioning, and data governance. NetBackup ships Swagger/OpenAPI-documented REST APIs served from the master server, with first-party code samples published under the VeritasOS GitHub organization. The company runs a public trust and compliance program covering SOC 2, FedRAMP, HIPAA, FIPS 140, GDPR, and CCPA. Accel is among its historical investors.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/veritas-software.png
layout: provider
modified: '2026-07-21'
name: Veritas Software
nav: Providers
network: true
overview: 'Veritas Software is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud Saas, Data Protection, Backup, and Storage.


  Veritas Software''s developer surface includes documentation, support, engineering blog, and 7 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 14.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.54
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/veritas-software/veritas-software-2026-09-02T165720.png
security:
- kind: domain-security
  name: Veritas Software Domain Security
  slug: veritas-software-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Veritas Software Trust Center
  slug: veritas-software-trust-center
  summary_line: SOC 2, FedRAMP, FIPS 140, HIPAA, GDPR, CCPA
slug: veritas-software
tags:
- Company
- Cloud Saas
- Data Protection
- Backup
- Storage
- Data Management
- Enterprise
- Cloud
website: https://www.veritas.com
---
