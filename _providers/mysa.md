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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documented at Mysa guides page
  name: Mysa API
  slug: mysa-api-2
- description: Mysa API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Mysa API
  slug: mysa-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/mysa/rules/mysa-rules.yml
  title: ''
  type: Spectral
  url: rules/mysa-rules.yml
- group: design
  href: https://artifacts.apis.io/mysa/vocabulary/mysa-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mysa-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mysa/conformance/mysa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mysa-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mysa/llms/mysa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mysa-llms.txt
- group: agent
  href: https://artifacts.apis.io/mysa/well-known/mysa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mysa-well-known.yml
- group: other
  href: https://artifacts.apis.io/mysa/hosts/mysa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mysa-hosts.yml
- group: other
  href: https://artifacts.apis.io/mysa/vendors/mysa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mysa-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getmysa.com/pages/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getmysa.com/pages/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://help.getmysa.com/articles/6171422363-first-time-setup-checklist
- group: docs
  title: ''
  type: Documentation
  url: https://help.getmysa.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.mysa.cloud
- group: docs
  title: ''
  type: APIReference
  url: https://developers.mysa.cloud/login?lang=en&next=%2F
- group: auth
  href: https://artifacts.apis.io/mysa/security/mysa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mysa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getmysa.com
coverage:
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://getmysa.com/blogs/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: Mysa sells smart thermostats that can be installed on a variety of heating and cooling systems, including central HVAC, electric baseboards, fan‑forced heaters, in‑floor heating, and mini‑split heat pumps. The devices are marketed to homeowners in Canada and the United States who want remote temperature control, scheduling, and energy‑use tracking via the Mysa app. Mysa also offers a commercial dashboard for multi‑location building management and works with utilities on demand‑side management programs.
image: http://getmysa.com/cdn/shop/files/Thermostat__5BBH-Using-LV-01_5D_d87b9adc-ff6e-4a4f-9e9c-4fd561a74b4d.jpg?v=1762907989
layout: provider
modified: '2026-12-16'
name: Mysa
nav: Providers
network: true
overview: 'Mysa is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Smart Thermostats, Home Heating, HVAC, Energy Savings, and Smart Home.


  The Mysa catalog on APIs.io includes 1 Spectral governance ruleset.


  Mysa''s developer surface includes getting-started guide, documentation, API reference, and 12 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Mysa API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: mysa-rules
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 13.2
      score: 18.4
      weight: 0.15
    base: 22.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.37
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mysa Domain Security
  slug: mysa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mysa
tags:
- Smart Thermostats
- Home Heating
- HVAC
- Energy Savings
- Smart Home
- Utility Rebates
- Commercial Building Management
website: https://getmysa.com
---
