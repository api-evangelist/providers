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
- group: auth
  href: https://artifacts.apis.io/exerlabs/well-known/exerlabs-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exerlabs-support-security.txt
- group: agent
  href: https://artifacts.apis.io/exerlabs/well-known/exerlabs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exerlabs-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.exer.ai/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.exer.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.exer.ai/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.exer.ai/news/digital-therapeutics-alliance
- group: other
  title: ''
  type: Leadership
  url: https://www.exer.ai/team
- group: company
  title: ''
  type: Blog
  url: https://www.exer.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.exer.ai/
- group: other
  href: https://artifacts.apis.io/exerlabs/hosts/exerlabs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/exerlabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/exerlabs/vendors/exerlabs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/exerlabs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/exerlabs/security/exerlabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exerlabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exer.ai
coverage:
  checked: '2026-12-22'
  detail: Docs site at docs.exer.ai renders via JavaScript and provides no machine‑readable spec.
  evidence:
  - status: '200'
    url: https://docs.exer.exer.ai
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Exer AI delivers a comprehensive digital health platform that provides real‑time clinical insights for musculoskeletal (MSK) and motion disorder patients. By integrating wearable sensor data, imaging, and electronic health records, the service offers clinicians actionable analytics to support in‑clinic and remote care pathways. The platform includes APIs for data ingestion, patient monitoring, AI‑driven diagnosis assistance, and reporting, enabling developers to build custom health applications and integrate with existing EMR systems. Exer AI aims to improve outcomes, reduce diagnostic delays, and streamline workflows across orthopedic and neurology practices.
image: https://cdn.prod.website-files.com/6503b88cac1f4f97edf984a1/65e003ee9ed35d9e9d30be2c_exer_meta.png
layout: provider
modified: '2026-12-01'
name: Exer AI
nav: Providers
network: true
overview: 'Exer AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Integration, Automation, Data, and Clinical AI.


  Exer AI''s developer surface includes support, engineering blog, documentation, and 10 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 12.1
      score: 12.2
      weight: 0.15
    base: 14.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.16
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.6
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 62.5
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Exer AI Domain Security
  slug: exerlabs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: exerlabs
tags:
- Company
- Integration
- Automation
- Data
- Clinical AI
- Musculoskeletal
- Orthopedics
- Telehealth
- Remote Monitoring
- Fall Prevention
- Rehabilitation
website: https://exer.ai
---
