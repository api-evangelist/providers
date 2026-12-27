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
- description: Programmatic access to Ember's open electricity datasets
  name: Ember Data API
  slug: ember-data-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/ember-energy-org/conformance/ember-energy-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ember-energy-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ember-energy-org/llms/ember-energy-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ember-energy-org-llms.txt
- group: other
  href: https://artifacts.apis.io/ember-energy-org/hosts/ember-energy-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ember-energy-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/ember-energy-org/vendors/ember-energy-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ember-energy-org-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ember-energy.org/privacy-policy/
- group: docs
  title: ''
  type: APIReference
  url: https://api.ember-energy.org/v1/docs
- group: auth
  href: https://artifacts.apis.io/ember-energy-org/security/ember-energy-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ember-energy-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ember-energy.org
- group: other
  href: https://artifacts.apis.io/ember-energy-org/privacy/ember-energy-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ember-energy-org-privacy-policy.yml
created: '2026-10-14'
description: Ember is a global climate and energy data analytics organization that provides independent research, policy analysis, and data tools to track the clean energy transition. It offers detailed insights on electricity markets, renewable integration, coal mine methane, and energy security across more than 30 countries, supporting policymakers, investors, and the public with up-to-date, evidence‑based information.
image: https://ember-energy.org/app/uploads/2024/08/AdobeStock_484921441-scaled.jpeg
layout: provider
modified: '2026-10-14'
name: Ember
nav: Providers
network: true
overview: 'Ember is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy Think Tank, Clean Energy Data, Policy Analysis, Electricity Datasets, and Open Data.


  Ember''s developer surface includes API reference and 8 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 13.3
      score: 9.4
      weight: 0.15
    base: 11.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 11.2
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ember-energy-org/ember-energy-org-2026-11-03T131447.png
security:
- kind: domain-security
  name: Ember Domain Security
  slug: ember-energy-org-domain-security
  summary_line: TLSv1.3
slug: ember-energy-org
tags:
- Energy Think Tank
- Clean Energy Data
- Policy Analysis
- Electricity Datasets
- Open Data
- Research
- Energy Transition
website: https://ember-energy.org
---
