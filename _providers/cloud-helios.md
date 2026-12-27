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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/cloud-helios/hosts/cloud-helios-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloud-helios-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloud-helios/vendors/cloud-helios-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloud-helios-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cloud-helios/security/cloud-helios-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloud-helios-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.helios.id/
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.helios.id/blog/
- group: company
  title: ''
  type: Blog
  url: https://cloud.helios.id/blog/
- group: operate
  title: ''
  type: Support
  url: https://cloud.helios.id/get-in-touch/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://helios.id/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.helios.id/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/cloud-helios/terms/cloud-helios-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloud-helios-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloud-helios/privacy/cloud-helios-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloud-helios-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cloud-helios/eligibility/cloud-helios-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cloud-helios-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cloud-helios/data-license/cloud-helios-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cloud-helios-data-license.yml
coverage:
  checked: '2026-10-09'
  detail: The provider's website offers HTML documentation but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications were found.
  evidence:
  - status: 200
    url: https://cloud.helios.id/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-09'
description: Cloud Helios provides end‑to‑end cloud adoption services, hybrid cloud solutions, and managed security for enterprises across Southeast Asia. Founded in 2016, the company helps over 250 clients modernize their IT infrastructure with generative AI, automation, data analytics, and advanced security protection. Their portfolio includes cloud migration, HPC, serverless computing, and AI‑driven workloads, backed by Microsoft partnership and certifications. Cloud Helios also offers consulting, training, and ongoing operational support to ensure continuous optimization and compliance.
image: https://cloud.helios.id/wp-content/uploads/2024/02/assisted-100-customer.png
layout: provider
modified: '2026-10-09'
name: Cloud Helios
nav: Providers
network: true
overview: 'Cloud Helios is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Identity and Access Management, IT Security, Cloud Services, Cloud Infrastructure, and Business Continuity.


  Cloud Helios'' developer surface includes documentation, engineering blog, support, and 10 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.22
  coverage:
    artifact_dirs: 14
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
    operational_transparency: 0.0
  previous_composite: 13.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cloud-helios/cloud-helios-2026-11-03T124452.png
security:
- kind: domain-security
  name: Cloud Helios Domain Security
  slug: cloud-helios-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cloud-helios
tags:
- Identity and Access Management
- IT Security
- Cloud Services
- Cloud Infrastructure
- Business Continuity
website: https://cloud.helios.id/
---
