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
  href: https://artifacts.apis.io/recurate/vendors/recurate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/recurate-vendors.yml
- group: other
  href: https://artifacts.apis.io/recurate/hosts/recurate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recurate-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trove.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trove.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://trove.com/news/
- group: company
  title: ''
  type: Blog
  url: https://trove.com/resources/blog
- group: company
  title: ''
  type: Website
  url: https://www.recurate.com/
- group: auth
  href: https://artifacts.apis.io/recurate/security/recurate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recurate-domain-security.yml
coverage:
  checked: '2026-10-29'
  detail: Access to Recurate's API specification is blocked by a 403 response, indicating authentication is required.
  evidence:
  - status: 403
    url: https://api.trove.com/openapi.json
  reason: partner-login
  state: gated
created: '2026-10-29'
description: Recurate was originally founded as a SaaS platform focused on automating recurring billing and subscription management for businesses. Backed by Gradient Ventures, the company aimed to simplify payment orchestration, invoicing, and revenue recognition through a developer-friendly API. However, the public website https://www.recurate.com now redirects to https://trove.com, suggesting the brand has been rebranded, acquired, or otherwise discontinued. No dedicated documentation, developer portal, or API reference is currently discoverable on the redirected site. This profile reflects the limited publicly available information as of the assessment date.
image: https://trove.com/wp-content/uploads/2022/06/Trove-Logo.svg
layout: provider
modified: '2026-10-29'
name: Recurate
nav: Providers
network: true
overview: 'Recurate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Payments, Subscription, and Software-as-a-Service.


  Recurate''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 7.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 41.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/recurate/recurate-2026-11-03T142056.png
security:
- kind: domain-security
  name: Recurate Domain Security
  slug: recurate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: recurate
tags:
- Fintech
- Payments
- Subscription
- Software-as-a-Service
website: https://www.recurate.com/
---
