---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/harbera/hosts/harbera-hosts.yml
  title: ''
  type: Hosts
  url: hosts/harbera-hosts.yml
- group: build
  href: https://artifacts.apis.io/harbera/integrations/harbera-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/harbera-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/harbera/vendors/harbera-vendors.yml
  title: ''
  type: Vendors
  url: vendors/harbera-vendors.yml
- group: auth
  href: https://artifacts.apis.io/harbera/security/harbera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harbera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://harbera.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://harbera.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://harbera.com/privacy-notice
- group: start
  title: ''
  type: Login
  url: https://app.harbera.com/
created: '2026-12-16'
description: 'Harbera (Harbera, Inc., New York, NY; Y Combinator-backed) is an AI-native revenue cycle automation platform for healthcare provider organizations, dental service organizations (DSOs), clinic groups and credentialing verification organizations (CVOs). It automates fee schedule work and provider credentialing: document ingestion and classification of licenses, DEAs, malpractice and board certifications, payer enrollment application preparation, rate intelligence, communications, delegated workflows, and reporting, moving teams from fee schedules and provider data to billable operations faster. No public developer API or API documentation is published on its site.'
image: https://www.harbera.com/opengraph-image?6b15c14c644cb808
layout: provider
modified: '2026-12-16'
name: Harbera
nav: Providers
network: true
overview: 'Harbera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Revenue Cycle Management, Credentialing, and Payer Enrollment.


  Harbera''s developer surface includes pricing and 7 more developer resources.'
plans:
- name: Harbera Plans Pricing
  plan_count: 0
  slug: harbera-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Harbera Rate Limits
  slug: harbera-rate-limits
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 12.1
      score: 4.9
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.28
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Harbera Domain Security
  slug: harbera-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: harbera
tags:
- Company
- Healthcare
- Revenue Cycle Management
- Credentialing
- Payer Enrollment
- Fee Schedules
- Artificial Intelligence
- Automation
website: https://harbera.com/
---
