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
- group: commercial
  title: ''
  type: Pricing
  url: https://www.recora.com/plans
- group: docs
  title: ''
  type: Documentation
  url: https://www.recora.com/guides/faq
- group: other
  href: https://artifacts.apis.io/recora/hosts/recora-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/recora-hosts.yml
- group: other
  href: https://artifacts.apis.io/recora/vendors/recora-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/recora-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.aviaryhealth.com/
- group: auth
  href: https://artifacts.apis.io/recora/security/recora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recora-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aviaryhealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aviaryhealth.com/terms-of-service
- group: start
  title: ''
  type: Login
  url: https://app.recora.com/landing
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.aviaryhealth.com/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.aviaryhealth.com/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.aviaryhealth.com/hipaa-compliance
coverage:
  checked: '2026-12-23'
  detail: Recora now operates as Aviary Health (www.recora.com 301s to www.aviaryhealth.com, footer "Recora, Inc. (Aviary Health)"); its site sells a staffed care-delivery platform to health systems via "Book a demo" with no developer docs, API reference, spec or published MCP, and app.recora.com/mcp answers 403 to every request.
  evidence:
  - status: 200
    url: https://www.recora.com/
  - status: 200
    url: https://www.aviaryhealth.com/platform
  - status: 404
    url: https://www.aviaryhealth.com/llms.txt
  - status: 403
    url: https://app.recora.com/mcp
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Recora, Inc. is a New York healthcare company that began as a virtual cardiac rehabilitation provider and, since April 2026, operates its care services business under the Aviary Health brand. Aviary Health gives health systems a care delivery workflow platform with EHR integration, automation for patient access, clinical intelligence and revenue operations, and fully staffed service lines for cardiac rehab, intensive cardiac rehab, pulmonary rehab and care continuity. It publishes no public developer API.
image: https://cdn.prod.website-files.com/699caee0c619d31f3b7ab4ab/69b96e7d5139b7f340f28c68_webclip.png
layout: provider
modified: '2026-12-23'
name: Recora
nav: Providers
network: true
overview: 'Recora is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Cardiac Rehabilitation, and Care Management.


  Recora''s developer surface includes pricing, documentation, and 10 more developer resources.'
plans:
- name: Recora Plans Pricing
  plan_count: 0
  slug: recora-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 12.1
      score: 17.6
      weight: 0.15
    base: 13.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.75
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Recora Domain Security
  slug: recora-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: recora
tags:
- Company
- Healthcare
- Digital Health
- Cardiac Rehabilitation
- Care Management
- Virtual Care
website: https://www.aviaryhealth.com/
---
