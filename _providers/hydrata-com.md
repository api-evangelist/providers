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
  band: agent-ready
  dimensions:
    agent_card: flavored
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Hydrata provides a verification platform with API documented at https://hydrata.com/docs/api/.
  name: Hydrata API
  slug: hydrata-api
- description: 'Hydrata API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Hydrata API
  slug: hydrata-com-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/hydrata-com/vendors/hydrata-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hydrata-com-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/hydrata-com/plans/hydrata-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hydrata-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hydrata-com/rules/hydrata-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hydrata-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hydrata-com/vocabulary/hydrata-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hydrata-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hydrata-com/conformance/hydrata-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hydrata-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hydrata-com/llms/hydrata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hydrata-com-llms.txt
- group: other
  href: https://artifacts.apis.io/hydrata-com/a2a/hydrata-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hydrata-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/hydrata-com/well-known/hydrata-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hydrata-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hydrata-com/hosts/hydrata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hydrata-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hydrata.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://hydrata.com/support/
- group: auth
  title: ''
  type: Security
  url: https://hydrata.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hydrata.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://hydrata.com/plans
- group: start
  title: ''
  type: Login
  url: https://hydrata.com/account/login/?next=/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Hydrata
- group: start
  title: ''
  type: GettingStarted
  url: https://hydrata.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hydrata.com/
- group: auth
  href: https://artifacts.apis.io/hydrata-com/security/hydrata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hydrata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hydrata.com/
coverage:
  checked: '2026-11-12'
  detail: Documentation pages are HTML rendered without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://docs.hydrata.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: Hydrata provides a verification platform for consultants to prove hydraulic models such as HEC-RAS or ANUGA are correct. Designed by engineers for engineers, the service is open source, auditable, and offers tools for model validation and compliance. It targets hydraulic engineering professionals seeking reliable model verification.
image: https://hydrata.com/static/img/blue-mountains-overview-01.jpg
layout: provider
modified: '2026-11-11'
name: Hydrata
nav: Providers
network: true
overview: 'Hydrata is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include hydraulic, Verification, Engineering, Open Source, and Modeling.


  The Hydrata catalog on APIs.io includes 1 Spectral governance ruleset.


  Hydrata''s developer surface includes support, pricing, getting-started guide, documentation, and 16 more developer resources.'
plans:
- name: Hydrata Plans Pricing
  plan_count: 2
  slug: hydrata-com-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Hydrata API Rules
  rule_count: 24
  severity_counts:
    error: 22
    hint: 0
    info: 1
    warn: 1
  slug: hydrata-com-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 29.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.4
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 30.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hydrata-com/hydrata-com-2026-12-08T215549.png
security:
- kind: domain-security
  name: Hydrata Domain Security
  slug: hydrata-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hydrata-com
tags:
- hydraulic
- Verification
- Engineering
- Open Source
- Modeling
website: https://hydrata.com/
---
