---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  href: https://artifacts.apis.io/avelis-health/plans/avelis-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/avelis-health-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/avelis-health/conformance/avelis-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/avelis-health-conformance.yml
- group: other
  href: https://artifacts.apis.io/avelis-health/hosts/avelis-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/avelis-health-hosts.yml
- group: auth
  href: https://artifacts.apis.io/avelis-health/security/avelis-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avelis-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://avelianhealth.com/
- group: operate
  title: ''
  type: Support
  url: https://avelianhealth.com/support
- group: company
  title: ''
  type: Blog
  url: https://avelianhealth.com/blog/why-sampling-high-dollar-claims-fails
- group: other
  title: ''
  type: Podcast
  url: https://avelianhealth.com/podcast
- group: commercial
  title: ''
  type: TermsOfService
  url: https://avelianhealth.com/terms-condition
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://avelianhealth.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/avelian-health
created: '2026-12-09'
description: Avelian Health (formerly Avelis Health; legal entity Avelian Health Inc.) is a Y Combinator (Summer 2025) company based in New York City that audits medical claims with AI for third-party administrators, self-insured employers and health plans. Its machine-learning models review every claim before and after payment to catch billing, coding and contract errors, clinicians and LLMs validate findings against medical records, and voice AI agents automate medical-record retrieval and the recovery of overpaid claims from providers. It accepts raw claims data such as CSV and 837/835 files and charges only for realized savings. No public developer API or documentation was found on its website.
image: https://framerusercontent.com/images/aSBusGMORufCN36VSjf4fFEfYD0.jpg
layout: provider
modified: '2026-12-09'
name: Avelian Health
nav: Providers
network: true
overview: 'Avelian Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Claims, Payment Integrity, and Artificial Intelligence.


  Avelian Health''s developer surface includes support, engineering blog, and 9 more developer resources.'
plans:
- name: Avelian Health Plans Pricing
  plan_count: 1
  slug: avelis-health-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 16.6
      score: 13.7
      weight: 0.15
    base: 13.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.59
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Avelian Health Domain Security
  slug: avelis-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: avelis-health
tags:
- Company
- Healthcare
- Medical Claims
- Payment Integrity
- Artificial Intelligence
- Health Insurance
- Voice AI
- Y Combinator
website: https://avelianhealth.com/
---
