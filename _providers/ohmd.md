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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/ohmd/plans/ohmd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ohmd-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ohmd/changelog/ohmd-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ohmd-changelog.yml
- group: agent
  href: https://artifacts.apis.io/ohmd/llms/ohmd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ohmd-llms.txt
- group: other
  href: https://artifacts.apis.io/ohmd/hosts/ohmd-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ohmd-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.ohmd.com/
- group: auth
  href: https://artifacts.apis.io/ohmd/security/ohmd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ohmd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ohmd.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ohmd.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.ohmd.com/api
- group: operate
  title: ''
  type: Support
  url: https://www.ohmd.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.ohmd.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ohmd.com/pricing
- group: company
  title: ''
  type: About
  url: https://www.ohmd.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ohmd.com/privacy
coverage:
  checked: '2026-11-15'
  detail: The API documentation page https://www.ohmd.com/api returns HTML with no machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://www.ohmd.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: OhMD provides AI‑powered patient communication solutions that automate call handling, follow‑up texting, and appointment scheduling for healthcare practices. Their platform integrates with existing EMR systems, offers HIPAA‑compliant messaging, and aims to reduce staff workload while improving patient engagement and satisfaction across the care continuum.
image: https://framerusercontent.com/assets/EEA4wUdRvE0wnRtIEkqTDcEdNA.png
layout: provider
modified: '2026-11-15'
name: OhMD
nav: Providers
network: true
overview: 'OhMD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Artificial Intelligence, Patient Communication, HIPAA, and Telehealth.


  OhMD''s developer surface includes changelog, documentation, API reference, support, engineering blog, pricing, and 8 more developer resources.'
plans:
- name: OhMD Plans Pricing
  plan_count: 3
  slug: ohmd-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 12.1
      score: 8.9
      weight: 0.15
    base: 21.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.36
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 21.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OhMD Domain Security
  slug: ohmd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ohmd
tags:
- Healthcare
- Artificial Intelligence
- Patient Communication
- HIPAA
- Telehealth
- Company
website: https://www.ohmd.com/
---
