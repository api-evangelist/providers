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
api_count: 1
apis:
- description: API documentation not publicly machine-readable
  name: Risilience API
  slug: risilience-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/risilience/llms/risilience-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/risilience-llms.txt
- group: other
  href: https://artifacts.apis.io/risilience/hosts/risilience-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/risilience-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.risilience.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://risilience.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://risilience.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://risilience.com/resources/blogs/pricing-physical-climate-risk-inside-the-hold-period/
- group: auth
  href: https://artifacts.apis.io/risilience/security/risilience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/risilience-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://risilience.com
created: '2026-12-20'
description: Risilience provides a climate and nature risk analytics platform that quantifies, strategizes, and delivers financial insights for corporations and financial institutions. Their solutions include digital twins, risk screening, financial quantification, transition planning, and regulatory reporting across frameworks such as CSRD, ISSB, and TNFD. The company aims to turn climate risk into business opportunity, supporting sustainability and resilience for global enterprises.
image: https://risilience.com/wp-content/uploads/2026/10/Riise-Main-Verdantix-Drop-Shadow.webp
layout: provider
modified: '2026-12-20'
name: Risilience
nav: Providers
network: true
overview: 'Risilience is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Climate Risk, Sustainability Analytics, Corporate Reporting, Financial Services, and ESG Advisory.


  Risilience''s developer surface includes pricing and 7 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 12.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.85
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Risilience Domain Security
  slug: risilience-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: risilience
tags:
- Climate Risk
- Sustainability Analytics
- Corporate Reporting
- Financial Services
- ESG Advisory
- Transition Planning
- Physical Risk Screening
website: https://risilience.com
---
