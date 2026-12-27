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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/cheapcadtools-com/plans/cheapcadtools-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cheapcadtools-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cheapcadtools-com/llms/cheapcadtools-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cheapcadtools-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/cheapcadtools-com/well-known/cheapcadtools-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cheapcadtools-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cheapcadtools-com/hosts/cheapcadtools-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cheapcadtools-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cheapcadtools-com/vendors/cheapcadtools-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cheapcadtools-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cheapcadtools.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cheapcadtools.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://cheapcadtools.com/account/sign-in
- group: auth
  href: https://artifacts.apis.io/cheapcadtools-com/security/cheapcadtools-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cheapcadtools-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cheapcadtools.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://cheapcadtools.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/cheapcadtools-com/terms/cheapcadtools-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cheapcadtools-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cheapcadtools-com/privacy/cheapcadtools-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cheapcadtools-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cheapcadtools-com/eligibility/cheapcadtools-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cheapcadtools-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cheapcadtools-com/ai-preferences/cheapcadtools-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cheapcadtools-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cheapcadtools-com/data-license/cheapcadtools-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cheapcadtools-com-data-license.yml
coverage:
  checked: '2026-11-04'
  detail: CheapCADTools provides only a web UI with no public developer documentation or API reference.
  evidence:
  - status: 200
    url: https://cheapcadtools.com/
  reason: no-developer-program
  state: none
created: '2026-11-04'
description: CheapCADTools provides browser‑based parametric CAD tools for designing timing pulleys, roller‑chain sprockets, involute gears, worm gears, bevel gears and planetary gear sets. All generators are live, built to ISO, DIN and ASME standards, and output STL, STEP, DXF or SVG files for 3‑D printing or CNC cutting. The service offers a free tier with limited downloads and paid per‑download pricing, aiming to make precise gear design accessible without installing heavyweight CAD software.
image: https://cheapcadtools.com/assets/img/apps/pulley-page.webp?v=d641d6e09d
layout: provider
modified: '2026-11-04'
name: CheapCADTools
nav: Providers
network: true
overview: 'CheapCADTools is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include CAD, Engineering, Tools, Manufacturing, and Open Source.


  CheapCADTools'' developer surface includes pricing and 15 more developer resources.'
plans:
- name: CheapCADTools Plans Pricing
  plan_count: 4
  slug: cheapcadtools-com-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 20.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.88
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 20.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cheapcadtools-com/cheapcadtools-com-2026-12-08T195848.png
security:
- kind: domain-security
  name: CheapCADTools Domain Security
  slug: cheapcadtools-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cheapcadtools-com
tags:
- CAD
- Engineering
- Tools
- Manufacturing
- Open Source
website: https://cheapcadtools.com/
---
