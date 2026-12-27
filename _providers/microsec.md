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
  href: https://artifacts.apis.io/microsec/hosts/microsec-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsec-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsec/vendors/microsec-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsec-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsec.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.microsec.io/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.microsec.io/company/newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.microsec.io/resources/blog
- group: auth
  href: https://artifacts.apis.io/microsec/security/microsec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsec.io/
- group: commercial
  href: https://artifacts.apis.io/microsec/terms/microsec-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsec-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsec/privacy/microsec-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/microsec-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/microsec/eligibility/microsec-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsec-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/microsec/data-license/microsec-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsec-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: The provider's website offers HTML documentation but no discoverable OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.microsec.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Microsec provides next‑gen cybersecurity solutions for IoT and OT networks, protecting government and industrial organizations from cyber attacks. Their platform secures devices and infrastructure with enterprise‑grade features, offering threat detection, device authentication, and secure communications across diverse environments.
image: https://drive.google.com/file/d/1pgfIx4sE18bydHqEmriHNlVkD7-It-eX/view?usp=sharing
layout: provider
modified: '2026-10-29'
name: Microsec
nav: Providers
network: true
overview: 'Microsec is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, IoT, OT, and Cloud.


  Microsec''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.76
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/microsec/microsec-2026-11-03T135553.png
security:
- kind: domain-security
  name: Microsec Domain Security
  slug: microsec-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: microsec
tags:
- Company
- Cybersecurity
- IoT
- OT
- Cloud
website: https://www.microsec.io/
---
