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
- group: agent
  href: https://artifacts.apis.io/abstra/llms/abstra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abstra-llms.txt
- group: auth
  href: https://artifacts.apis.io/abstra/well-known/abstra-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/abstra-help-security.txt
- group: agent
  href: https://artifacts.apis.io/abstra/well-known/abstra-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/abstra-well-known.yml
- group: other
  href: https://artifacts.apis.io/abstra/hosts/abstra-hosts.yml
  title: ''
  type: Hosts
  url: hosts/abstra-hosts.yml
- group: other
  href: https://artifacts.apis.io/abstra/vendors/abstra-vendors.yml
  title: ''
  type: Vendors
  url: vendors/abstra-vendors.yml
- group: build
  href: https://artifacts.apis.io/abstra/packages/abstra-packages.yml
  title: ''
  type: SDKs
  url: packages/abstra-packages.yml
- group: build
  href: https://artifacts.apis.io/abstra/packages/abstra-packages.yml
  title: ''
  type: Packages
  url: packages/abstra-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.abstra.io/en/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.abstra.io/en/
- group: auth
  title: ''
  type: Security
  url: https://www.abstra.io/en/product/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.abstra.io/en/privacy-policy
- group: docs
  title: ''
  type: APIReference
  url: https://www.abstra.io/docs/tools/ai/reference/prompt
- group: docs
  title: ''
  type: Documentation
  url: https://docs.abstra.io/
- group: auth
  href: https://artifacts.apis.io/abstra/security/abstra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abstra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://abstra.io
coverage:
  detail: Provider docs at https://www.abstra.io/docs render via JavaScript with no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://www.abstra.io/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-06'
description: Abstra provides a finance automation platform that enables businesses to streamline accounting, expense management, and treasury operations through a unified API. The service offers tools for invoice processing, payment orchestration, cash flow monitoring, and integration with major ERP and banking systems, allowing developers to embed financial workflows directly into their applications. It supports multi‑currency handling, automated reconciliation, and compliance reporting, helping enterprises reduce manual effort and improve financial visibility.
image: https://www.abstra.io/open-graph-financeiro-en.png
layout: provider
modified: '2026-12-06'
name: Abstra
nav: Providers
network: true
overview: 'Abstra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Automation, Platform, and Integration.


  Abstra''s developer surface includes support, API reference, documentation, and 12 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 15.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.27
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 16.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abstra/abstra-2026-12-08T090832.png
security:
- kind: domain-security
  name: Abstra Domain Security
  slug: abstra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: abstra
tags:
- Finance
- Automation
- Platform
- Integration
website: https://abstra.io
---
