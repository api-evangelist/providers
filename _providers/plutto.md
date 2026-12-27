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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/plutto/llms/plutto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plutto-llms.txt
- group: other
  href: https://artifacts.apis.io/plutto/hosts/plutto-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plutto-hosts.yml
- group: build
  href: https://artifacts.apis.io/plutto/integrations/plutto-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/plutto-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/plutto/vendors/plutto-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/plutto-vendors.yml
- group: build
  href: https://artifacts.apis.io/plutto/packages/plutto-packages.yml
  title: ''
  type: SDKs
  url: packages/plutto-packages.yml
- group: build
  href: https://artifacts.apis.io/plutto/packages/plutto-packages.yml
  title: ''
  type: Packages
  url: packages/plutto-packages.yml
- group: auth
  href: https://artifacts.apis.io/plutto/security/plutto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plutto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getplutto.com/
- group: company
  title: ''
  type: Blog
  url: https://getplutto.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getplutto.com/privacidad/
- group: operate
  title: ''
  type: Support
  url: https://help.getplutto.com/
- group: start
  title: ''
  type: Login
  url: https://kyb.getplutto.com/
- group: operate
  title: ''
  type: Contact
  url: https://getplutto.com/contacto/
- group: other
  title: ''
  type: Subprocessors
  url: https://getplutto.com/subencargados/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://getplutto.com/privacidad/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://help.getplutto.com/mcp
  - status: 200
    url: https://getplutto.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Plutto (Plutto SpA, Chile) is a third-party risk management platform for B2B companies in Latin America. It automates company verification (KYB), supplier and counterparty due diligence, compliance screening against official sources, sanctions and PEP lists, conflict-of-interest detection between employees and suppliers, purchase requests and private tenders, with continuous monitoring and auditable reports. Plutto states it has no public API or MCP server; its FAQ says customers get a documented API and webhooks with production integrations into SAP and Salesforce, and the platform is used with an account after a demo.
image: https://getplutto.com/assets/img/log%20landing.png
layout: provider
modified: '2026-12-23'
name: Plutto
nav: Providers
network: true
overview: 'Plutto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, KYB, Third-Party Risk Management, Due Diligence, and Compliance.


  Plutto''s developer surface includes engineering blog, support, and 13 more developer resources.'
plans:
- name: Plutto Plans Pricing
  plan_count: 0
  slug: plutto-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Plutto Rate Limits
  slug: plutto-rate-limits
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 12.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.73
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Plutto Domain Security
  slug: plutto-domain-security
  summary_line: TLSv1.3 · DMARC
slug: plutto
tags:
- Company
- KYB
- Third-Party Risk Management
- Due Diligence
- Compliance
- Supplier Management
- Procurement
- Chile
- Latin America
website: https://getplutto.com/
---
