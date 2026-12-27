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
  href: https://artifacts.apis.io/medme-health/plans/medme-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/medme-health-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/medme-health/llms/medme-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medme-health-llms.txt
- group: auth
  href: https://artifacts.apis.io/medme-health/well-known/medme-health-helpcenter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/medme-health-helpcenter-security.txt
- group: agent
  href: https://artifacts.apis.io/medme-health/well-known/medme-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/medme-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/medme-health/hosts/medme-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/medme-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/medme-health/vendors/medme-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/medme-health-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.medmehealth.com
- group: operate
  title: ''
  type: StatusPage
  url: https://medmehealth.statuspage.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medmehealth.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://medmehealth.com/ca/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://medmehealth.com/news
- group: company
  title: ''
  type: Blog
  url: https://medmehealth.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/medmehealth
- group: auth
  href: https://artifacts.apis.io/medme-health/security/medme-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medme-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.medmehealth.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://helpcenter.medmehealth.com/mcp
  - status: 200
    url: https://www.medmehealth.com
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: MedMe Health provides a pharmacy electronic health record (EHR) platform that enables clinical services, scheduling, AI documentation, coding, and medical billing within a single integrated record. The solution supports pharmacies in delivering comprehensive patient care, streamlining workflows, and improving reimbursement accuracy. Founded as a Y‑Combinator backed startup, MedMe Health aims to modernize pharmacy operations through cloud‑based technology and AI‑driven tools.
image: https://cdn.prod.website-files.com/6a3428c42ff27c06d0984d04/6a3b146baec76f295a4b3f6a_medme-og-card.png
layout: provider
modified: '2026-12-21'
name: MedMe Health
nav: Providers
network: true
overview: 'MedMe Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Pharmacy, Electronic Health Records, Artificial Intelligence, and Scheduling.


  MedMe Health''s developer surface includes pricing, engineering blog, and 13 more developer resources.'
plans:
- name: MedMe Health Plans Pricing
  plan_count: 3
  slug: medme-health-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 20.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.9
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 28.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MedMe Health Domain Security
  slug: medme-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: medme-health
tags:
- Healthcare
- Pharmacy
- Electronic Health Records
- Artificial Intelligence
- Scheduling
website: https://www.medmehealth.com
---
