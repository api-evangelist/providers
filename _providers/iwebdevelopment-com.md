---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: iWebDevelopment builds automatic integrations between accounting packages and e‑commerce platforms, marketplaces, banks, CRM‑systems and AI‑assistants.
  name: iWebDevelopment API
  slug: iwebdevelopment-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/iwebdevelopment-com/mcp/iwebdevelopment-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/iwebdevelopment-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/iwebdevelopment-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/iwebdevelopment-com/conformance/iwebdevelopment-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iwebdevelopment-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/iwebdevelopment-com/llms/iwebdevelopment-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iwebdevelopment-com-llms.txt
- group: other
  href: https://artifacts.apis.io/iwebdevelopment-com/hosts/iwebdevelopment-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iwebdevelopment-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/iwebdevelopment-com/vendors/iwebdevelopment-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iwebdevelopment-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/iwebdevelopment-com/security/iwebdevelopment-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iwebdevelopment-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iwebdevelopment.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.iwebdevelopment.com/kennisbank
- group: operate
  title: ''
  type: Support
  url: https://support.iwebdevelopment.nl/hc/nl
- group: company
  title: ''
  type: Blog
  url: https://www.iwebdevelopment.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iwebdevelopment.com/privacybeleid
- group: start
  title: ''
  type: SignUp
  url: https://www.iwebdevelopment.com/inloggen
- group: start
  title: ''
  type: GettingStarted
  url: https://www.iwebdevelopment.com/kennisbank
- group: other
  href: https://artifacts.apis.io/iwebdevelopment-com/privacy/iwebdevelopment-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/iwebdevelopment-com-privacy-policy.yml
coverage:
  checked: '2026-10-29'
  detail: All attempted OpenAPI spec URLs on the API hosts returned 404, and no machine‑readable contract was found.
  evidence:
  - status: 404
    url: https://api.iwebdevelopment.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: iWebDevelopment, trading as Codex Connectors B.V., provides a platform that automates bookkeeping by integrating with major accounting systems (Exact Online, AFAS, Twinfield, Multivers) and e‑commerce platforms (WooCommerce, Shopify, Magento, Lightspeed, CCV Shop, Prestashop, Shopware, Amazon, Bol). The service offers AI‑driven assistants, real‑time financial insights, and a suite of modules for payments, tax validation, currency conversion, and CRM integration, all built on ISO‑27001 certified infrastructure.
image: https://144641067.fs1.hubspotusercontent-eu1.net/hubfs/144641067/logo-volledig.png
layout: provider
modified: '2026-10-29'
name: iwebdevelopment-com
nav: Providers
network: true
overview: 'iwebdevelopment-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Automation, Integration, Fintech, and E-Commerce.


  iwebdevelopment-com''s developer surface includes documentation, support, engineering blog, signup flow, getting-started guide, and 10 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 15.1
      score: 12.8
      weight: 0.15
    base: 20.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.03
  coverage:
    artifact_dirs: 23
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iwebdevelopment-com/iwebdevelopment-com-2026-11-03T134111.png
security:
- kind: authentication
  name: iwebdevelopment-com Authentication
  slug: iwebdevelopment-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: iwebdevelopment-com Domain Security
  slug: iwebdevelopment-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: iwebdevelopment-com
tags:
- Accounting
- Automation
- Integration
- Fintech
- E-Commerce
website: https://iwebdevelopment.com/
---
