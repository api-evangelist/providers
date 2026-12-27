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
  href: https://artifacts.apis.io/pediatrica/hosts/pediatrica-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pediatrica-hosts.yml
- group: other
  href: https://artifacts.apis.io/pediatrica/vendors/pediatrica-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pediatrica-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.pediatrica.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://www.pediatrica.com/leadership/
- group: auth
  href: https://artifacts.apis.io/pediatrica/security/pediatrica-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pediatrica-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pediatrica.com
- group: company
  title: ''
  type: Blog
  url: https://www.pediatrica.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pediatrica.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pediatrica.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.pediatrica.com/contact-us/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.pediatrica.com
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Pediatrica Health Group provides comprehensive pediatric care services across multiple locations, focusing on equitable access to quality health for children and families. Their mission is to build a foundation for lifelong health and wellness through patient‑centered medical homes, community outreach, and a range of specialized services. The organization emphasizes preventive care, family education, and collaborative care models to ensure optimal outcomes for young patients.
image: https://www.pediatrica.com/wp-content/uploads/2025/01/no-thumb.png
layout: provider
modified: '2026-12-18'
name: Pediatrica
nav: Providers
network: true
overview: 'Pediatrica is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Pediatrics, Medical Services, Patient Care, and Community Health.


  Pediatrica''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 9.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.26
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pediatrica Domain Security
  slug: pediatrica-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pediatrica
tags:
- Healthcare
- Pediatrics
- Medical Services
- Patient Care
- Community Health
- Company
website: https://www.pediatrica.com
---
