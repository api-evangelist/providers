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
  href: https://artifacts.apis.io/letsmend-com/hosts/letsmend-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/letsmend-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/letsmend-com/vendors/letsmend-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/letsmend-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/letsmend
- group: auth
  href: https://artifacts.apis.io/letsmend-com/security/letsmend-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/letsmend-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://letsmend.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.letsmend.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.letsmend.com/terms
- group: commercial
  href: https://artifacts.apis.io/letsmend-com/terms/letsmend-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/letsmend-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/letsmend-com/privacy/letsmend-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/letsmend-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/letsmend-com/eligibility/letsmend-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/letsmend-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/letsmend-com/data-license/letsmend-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/letsmend-com-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: Unable to retrieve OpenAPI spec from https://api.letsmend.com despite probing known endpoints.
  evidence:
  - status: network_error
    url: https://api.letsmend.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Mend provides a digital platform that helps individuals navigate breakups and relationship challenges through personalized advice, journaling tools, and community support. The service offers curated content, mental‑health resources, and interactive features designed to aid emotional recovery and personal growth after a relationship ends.
image: https://cdn.prod.website-files.com/6282d4ebdc8ff2090ba2f90d/62c5ffe1d1e959671b99bc57_logo_green_text.png
layout: provider
modified: '2026-10-29'
name: Mend
nav: Providers
network: true
overview: Mend is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Breakup, Mental Health, and Community.
random_paper: 24
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 10.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.87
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
    discoverability: 39.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/letsmend-com/letsmend-com-2026-11-03T134816.png
security:
- kind: domain-security
  name: Mend Domain Security
  slug: letsmend-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: letsmend-com
tags:
- Company
- Breakup
- Mental Health
- Community
website: https://letsmend.com
---
