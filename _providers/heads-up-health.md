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
api_count: 1
apis:
- description: Public API information not publicly documented; no machine‑readable contract discovered.
  name: Heads Up Health API
  slug: heads-up-health-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/heads-up-health/plans/heads-up-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heads-up-health-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://headsuphealth.com/security
- group: design
  href: https://artifacts.apis.io/heads-up-health/conformance/heads-up-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heads-up-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/heads-up-health/llms/heads-up-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heads-up-health-llms.txt
- group: other
  href: https://artifacts.apis.io/heads-up-health/hosts/heads-up-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heads-up-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/heads-up-health/vendors/heads-up-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heads-up-health-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://headsuphealth.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://headsuphealth.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://headsuphealth.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://headsuphealth.com/guides
- group: company
  title: ''
  type: Blog
  url: https://headsuphealth.com/blog
- group: auth
  href: https://artifacts.apis.io/heads-up-health/security/heads-up-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/heads-up-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/heads-up-health/security/heads-up-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heads-up-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://headsuphealth.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://headsuphealth.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://headsuphealth.com/terms
created: '2026-11-15'
description: Heads Up Health provides an AI‑powered clinical intelligence platform that unifies data from labs, wearables, medical devices and electronic health records into a single workspace. The solution supports longevity, functional and concierge medicine practices, offering tools for health coaching, weight loss, biohacking, women’s health and remote patient monitoring. It integrates with over 100 wearables and data sources, delivering AI‑driven insights, automated reports, and customizable alerts to help clinicians make confident decisions and improve patient outcomes.
image: https://headsuphealth.com/hero-ui.webp
layout: provider
modified: '2026-11-15'
name: Heads Up Health
nav: Providers
network: true
overview: 'Heads Up Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Artificial Intelligence, Clinical Intelligence, Wearables, and Integration.


  Heads Up Health''s developer surface includes pricing, documentation, engineering blog, and 13 more developer resources.'
plans:
- name: Heads Up Health Plans Pricing
  plan_count: 3
  slug: heads-up-health-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 12.1
      score: 18.6
      weight: 0.15
    base: 25.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.08
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 26.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heads-up-health/heads-up-health-2026-12-08T214029.png
security:
- kind: domain-security
  name: Heads Up Health Domain Security
  slug: heads-up-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Heads Up Health Trust Center
  slug: heads-up-health-trust-center
  summary_line: SOC 2, HIPAA
slug: heads-up-health
tags:
- Health
- Artificial Intelligence
- Clinical Intelligence
- Wearables
- Integration
website: https://headsuphealth.com/
---
