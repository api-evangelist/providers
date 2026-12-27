---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
  href: https://artifacts.apis.io/saccade/plans/saccade-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/saccade-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/saccade/llms/saccade-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saccade-llms.txt
- group: other
  href: https://artifacts.apis.io/saccade/hosts/saccade-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/saccade-hosts.yml
- group: other
  href: https://artifacts.apis.io/saccade/vendors/saccade-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/saccade-vendors.yml
- group: auth
  href: https://artifacts.apis.io/saccade/security/saccade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saccade-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saccade.health
- group: start
  title: ''
  type: GettingStarted
  url: https://saccade.health/schedule
- group: commercial
  title: ''
  type: Pricing
  url: https://saccade.health/membership
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://saccade.health/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://saccade.health/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://saccade.health/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://saccade.health/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://saccade.health/privacy
coverage:
  checked: '2026-12-23'
  detail: saccade.health is a consumer booking site for an at-home eye-tracking and blood-panel membership; its llms.txt, sitemap and legal pages name no API, docs or developer program, and api.saccade.health plus the site root served no contract.
  evidence:
  - status: 200
    url: https://saccade.health/llms.txt
  - status: 200
    url: https://saccade.health/sitemap.xml
  - status: 200
    url: https://saccade.health/membership
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Saccade, Inc. (YC F26) is a Delaware company offering Saccade Acuity, a brain performance membership that pairs a neurologist-designed eye-tracking cognitive exam taken in a VR headset with a brain-focused blood panel collected at the member's home or office, followed by a physician consult, a score dashboard, Saccade Chat and a cognitive retest. It is a consumer health service and publishes no public developer API.
image: https://saccade.health/assets/icon-512.png?v=20261110
layout: provider
modified: '2026-12-23'
name: Saccade
nav: Providers
network: true
overview: 'Saccade is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Cognitive Testing, and Eye Tracking.


  Saccade''s developer surface includes getting-started guide, pricing, and 11 more developer resources.'
plans:
- name: Saccade Plans Pricing
  plan_count: 1
  slug: saccade-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 12.1
      score: 17.6
      weight: 0.15
    base: 16.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.21
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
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
  name: Saccade Domain Security
  slug: saccade-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: saccade
tags:
- Company
- Health
- Healthcare
- Cognitive Testing
- Eye Tracking
- Diagnostics
- Consumer Health
website: https://saccade.health
---
