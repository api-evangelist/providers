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
- description: API for InterWeave SmartIntegration Platform
  name: InterWeave API
  slug: interweave-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://interweave.biz/security/
- group: other
  href: https://artifacts.apis.io/interweave/hosts/interweave-hosts.yml
  title: ''
  type: Hosts
  url: hosts/interweave-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.interweave.biz/terms-and-conditions/
- group: auth
  title: ''
  type: Security
  url: https://interweave.biz/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://interweave.biz/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://interweave.biz/sign-in/
- group: other
  title: ''
  type: Leadership
  url: https://interweave.biz/team/
- group: docs
  title: ''
  type: Documentation
  url: https://help.interweave.biz/
- group: auth
  href: https://artifacts.apis.io/interweave/security/interweave-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/interweave-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/interweave/security/interweave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/interweave-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://interweave.biz/
- group: company
  title: ''
  type: Blog
  url: https://interweave.biz/interweave-blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://interweave.biz/pricing/
- group: operate
  title: ''
  type: Contact
  url: https://interweave.biz/contact-us/
- group: commercial
  href: https://artifacts.apis.io/interweave/terms/interweave-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/interweave-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/interweave/privacy/interweave-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/interweave-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/interweave/eligibility/interweave-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/interweave-eligibility.yml
coverage:
  checked: '2026-10-20'
  detail: The provider's website offers HTML documentation but no discoverable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://interweave.biz/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-20'
description: InterWeave Smart Solutions provides a CRM & ERP integration platform that connects Salesforce, Creatio, Sage, QuickBooks, and Microsoft Dynamics with real-time sync and AI automation. The company offers a no‑code SmartIntegration solution, targeting businesses seeking seamless data flow between sales, service, and finance systems. Their platform includes pre‑built connectors, customizable workflows, and a developer portal for extending integrations.
layout: provider
modified: '2026-10-20'
name: InterWevae Smart Solutions
nav: Providers
network: true
overview: 'InterWevae Smart Solutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Integration, CRM, ERP, and Automation.


  InterWevae Smart Solutions'' developer surface includes documentation, engineering blog, pricing, and 14 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 21.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.56
  coverage:
    artifact_dirs: 14
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 21.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/interweave/interweave-2026-11-03T133946.png
security:
- kind: domain-security
  name: InterWevae Smart Solutions Domain Security
  slug: interweave-domain-security
  summary_line: TLSv1.3
- kind: trust-center
  name: InterWevae Smart Solutions Trust Center
  slug: interweave-trust-center
  summary_line: SOC 2, PCI DSS
slug: interweave
tags:
- Company
- Integration
- CRM
- ERP
- Automation
website: https://interweave.biz/
---
