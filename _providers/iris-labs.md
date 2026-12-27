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
  href: https://artifacts.apis.io/iris-labs/hosts/iris-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iris-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/iris-labs/vendors/iris-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iris-labs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://irislabs.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://irislabs.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://irislabs.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://irislabs.com/team/
- group: auth
  href: https://artifacts.apis.io/iris-labs/security/iris-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iris-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://irislabs.com/
- group: commercial
  href: https://artifacts.apis.io/iris-labs/terms/iris-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/iris-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/iris-labs/privacy/iris-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/iris-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/iris-labs/eligibility/iris-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/iris-labs-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/iris-labs/data-license/iris-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/iris-labs-data-license.yml
coverage:
  checked: '2026-10-23'
  detail: Docs pages redirect via JavaScript without exposing a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://iris-labs.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-23'
description: 'Iris Labs is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by sequoia-capital) and added to the network as a stub for full-pipeline profiling.'
image: https://irislabs.com/share/iris-labs-share-logo.png
layout: provider
modified: '2026-10-23'
name: Iris Labs
nav: Providers
network: true
overview: Iris Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Imaging, Healthcare, Data Analytics, and Artificial Intelligence.
random_paper: 22
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 10.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.53
  coverage:
    artifact_dirs: 12
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iris-labs/iris-labs-2026-11-03T134034.png
security:
- kind: domain-security
  name: Iris Labs Domain Security
  slug: iris-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: iris-labs
tags:
- Company
- Imaging
- Healthcare
- Data Analytics
- Artificial Intelligence
website: https://irislabs.com/
---
