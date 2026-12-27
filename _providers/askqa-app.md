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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/askqa-app/hosts/askqa-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/askqa-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/askqa-app/vendors/askqa-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/askqa-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://askqa.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://askqa.app/privacy
- group: auth
  href: https://artifacts.apis.io/askqa-app/security/askqa-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/askqa-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://askqa.app/
- group: commercial
  href: https://artifacts.apis.io/askqa-app/terms/askqa-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/askqa-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/askqa-app/privacy/askqa-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/askqa-app-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/askqa-app/data-license/askqa-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/askqa-app-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: No OpenAPI or other machine‑readable contract discovered at the API host.
  evidence:
  - status: 522
    url: https://api.askqa.app/openapi.json
  - status: 522
    url: https://api.askqa.app/openapi.yaml
  - status: 522
    url: https://api.askqa.app/swagger.json
  - status: 522
    url: https://api.askqa.app/v1/openapi.json
  - status: 522
    url: https://api.askqa.app/api-docs
  - status: 522
    url: https://api.askqa.app/docs
  - status: 522
    url: https://api.askqa.app/redoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: ASKQA provides a business automation studio that builds and runs WhatsApp bots, workflows, document processing, dashboards, and custom applications for enterprises. Their platform automates customer support, sales, bookings, invoicing, reporting, and monitoring across industries such as retail, finance, healthcare, and logistics. By integrating AI agents and low‑code tools, ASKQA enables companies to streamline repetitive tasks, improve response times, and gain insights from data without extensive coding.
image: https://askqa.app/assets/askqa-og.png?v=2
layout: provider
modified: '2026-11-01'
name: ASKQA
nav: Providers
network: true
overview: ASKQA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automation, WhatsApp bots, Workflows, Reporting, and Customer Service.
random_paper: 15
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.7
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/askqa-app/askqa-app-2026-12-08T193006.png
security:
- kind: domain-security
  name: ASKQA Domain Security
  slug: askqa-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: askqa-app
tags:
- Automation
- WhatsApp bots
- Workflows
- Reporting
- Customer Service
- Integration
- Business Software
website: https://askqa.app/
---
