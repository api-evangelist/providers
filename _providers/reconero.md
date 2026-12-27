---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/reconero/conformance/reconero-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reconero-conformance.yml
- group: other
  href: https://artifacts.apis.io/reconero/hosts/reconero-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reconero-hosts.yml
- group: auth
  href: https://artifacts.apis.io/reconero/security/reconero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reconero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reconero.com
- group: operate
  title: ''
  type: Support
  url: https://reconero.com/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reconero
coverage:
  checked: '2026-12-23'
  detail: reconero.com is a two-page sales site (home + contact) whose only call to action is "Book a demo"; it links no docs, API reference or SDK, and /docs, /api and /llms.txt all 404 (api.reconero.com exists as the app backend but is undocumented and was not exercised).
  evidence:
  - status: 200
    url: https://reconero.com
  - status: 200
    url: https://reconero.com/contact/
  - status: 404
    url: https://reconero.com/docs
  - status: 404
    url: https://reconero.com/api
  - status: 404
    url: https://reconero.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Reconero, Inc. is a San Francisco company in Y Combinator's Fall 2026 batch building AI-native public safety software for police agencies. Its platform automates officer paperwork such as incident reports, forms and analytics, codes and validates incidents against NIBRS as they are written, and states CJIS-aligned hosting, end-to-end encryption and a full audit trail. Reconero publishes no public API, developer documentation or SDKs; access is through sales demos.
image: https://reconero.com/assets/logo.png
layout: provider
modified: '2026-12-23'
name: Reconero
nav: Providers
network: true
overview: 'Reconero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Public Safety, Law Enforcement, GovTech, and Artificial Intelligence.


  Reconero''s developer surface includes support and 5 more developer resources.'
plans:
- name: Reconero Plans Pricing
  plan_count: 0
  slug: reconero-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Reconero Rate Limits
  slug: reconero-rate-limits
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 13.3
      score: 6.4
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.73
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reconero Domain Security
  slug: reconero-domain-security
  summary_line: TLSv1.3 · DMARC
slug: reconero
tags:
- Company
- Public Safety
- Law Enforcement
- GovTech
- Artificial Intelligence
- Records Management
- Software-as-a-Service
website: https://reconero.com
---
