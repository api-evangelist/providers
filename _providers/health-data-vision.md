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
- description: API documented at Reveleer developer resources but no machine‑readable contract found.
  name: Reveleer API
  slug: reveleer-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/health-data-vision/conformance/health-data-vision-conformance.yml
  title: ''
  type: Conformance
  url: conformance/health-data-vision-conformance.yml
- group: agent
  href: https://artifacts.apis.io/health-data-vision/llms/health-data-vision-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/health-data-vision-llms.txt
- group: other
  href: https://artifacts.apis.io/health-data-vision/hosts/health-data-vision-hosts.yml
  title: ''
  type: Hosts
  url: hosts/health-data-vision-hosts.yml
- group: other
  href: https://artifacts.apis.io/health-data-vision/vendors/health-data-vision-vendors.yml
  title: ''
  type: Vendors
  url: vendors/health-data-vision-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reveleer.com/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://www.reveleer.com/technology/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reveleer.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.reveleer.com/company/news
- group: docs
  title: ''
  type: Documentation
  url: https://dev.reveleer.com/
- group: auth
  href: https://artifacts.apis.io/health-data-vision/security/health-data-vision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/health-data-vision-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reveleer.com/
coverage:
  checked: '2026-12-03'
  detail: Developer guides are rendered as HTML with no machine‑readable spec, and all spec discovery attempts returned 404.
  evidence:
  - status: 404
    url: https://api.reveleer.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-03'
description: Reveleer provides an AI‑enabled software platform that helps payers and providers manage value‑based care programs. Their solutions include member management, risk adjustment, quality improvement, HEDIS audit, and clinical data integration, aiming to improve outcomes, streamline workflows, and increase reimbursement accuracy across the healthcare ecosystem.
image: https://cdn.prod.website-files.com/66ba7aa7b4a4165b6cfbae6b/6708291ca2bd04a9555b1d25_Homepage-Screen.png
layout: provider
modified: '2026-12-03'
name: Reveleer
nav: Providers
network: true
overview: 'Reveleer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Artificial Intelligence, Value-Based Care, Data Integration, and Platform.


  Reveleer''s developer surface includes documentation and 10 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 12.1
      score: 16.8
      weight: 0.15
    base: 13.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.13
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 14.1
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/health-data-vision/health-data-vision-2026-12-08T214037.png
security:
- kind: domain-security
  name: Reveleer Domain Security
  slug: health-data-vision-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: health-data-vision
tags:
- Healthcare
- Artificial Intelligence
- Value-Based Care
- Data Integration
- Platform
website: https://www.reveleer.com/
---
