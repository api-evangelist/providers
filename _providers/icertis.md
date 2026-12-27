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
- description: Icertis provides contract management APIs documented on their developer portal.
  name: Icertis API
  slug: icertis-api
artifact_total: 3
common:
- group: operate
  title: ''
  type: Support
  url: https://help.icertis.com/login/?redirectUrl=
- group: auth
  href: https://artifacts.apis.io/icertis/security/icertis-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/icertis-trust-center.yml
- group: other
  href: https://artifacts.apis.io/icertis/hosts/icertis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/icertis-hosts.yml
- group: build
  href: https://artifacts.apis.io/icertis/integrations/icertis-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/icertis-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/icertis/vendors/icertis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/icertis-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.icertis.com/research/webinars/august-demo/register/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.icertis.com/demo/
- group: company
  title: ''
  type: Newsroom
  url: https://www.icertis.com/company/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.icertis.com/company/leadership/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.icertis.com/
- group: auth
  href: https://artifacts.apis.io/icertis/security/icertis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/icertis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.icertis.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trustcenter.icertis.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trustcenter.icertis.com/
- group: company
  title: ''
  type: Blog
  url: https://www.icertis.com/research/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.icertis.com/information/icertis-privacy-statement/
- group: design
  href: https://artifacts.apis.io/icertis/conformance/icertis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/icertis-conformance.yml
- group: agent
  href: https://artifacts.apis.io/icertis/well-known/icertis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/icertis-well-known.yml
- group: agent
  href: https://artifacts.apis.io/icertis/llms/icertis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/icertis-llms.txt
- group: other
  href: https://artifacts.apis.io/icertis/privacy/icertis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/icertis-privacy-policy.yml
coverage:
  checked: '2026-12-12'
  detail: Documentation is served as a custom JavaScript-driven site with no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract discovered.
  evidence:
  - status: 200
    url: https://developer.icertis.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Icertis is an AI-native contract intelligence company that turns enterprise contracts into structured, actionable data and measurable business outcomes. Its Contract Intelligence (ICI) platform manages agreements across their full lifecycle — authoring, negotiation, execution, obligation management, and ongoing analytics — spanning sell-side, buy-side, and corporate contracts. The platform pairs a configurable contract data model with AI capabilities (the "Vera" AI assistant and agent-powered drafting, redlining, and negotiation) trained on millions of contracts. Icertis serves large enterprises across manufacturing, life sciences, healthcare, technology, financial services, and the public sector, and integrates with ERP, CRM, CPQ, and procurement systems such as SAP, Salesforce, Microsoft Dynamics, and Coupa. This profile was added to the API Evangelist network as a portfolio company of SoftBank Vision Fund and enriched from Icertis' public web presence.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/icertis.png
layout: provider
modified: '2026-07-19'
name: Icertis
nav: Providers
network: true
overview: 'Icertis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Contract Lifecycle Management, Contract Intelligence, and Legal Tech.


  Icertis'' developer surface includes support, signup flow, pricing, documentation, engineering blog, and 15 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 19.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.59
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 0.0
  previous_composite: 19.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/icertis/icertis-2026-07-25T222009.png
security:
- kind: domain-security
  name: Icertis Domain Security
  slug: icertis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Icertis Trust Center
  slug: icertis-trust-center
  summary_line: SOC 1 Type 2, SOC 2 Type 2, ISO/IEC 27001:2022, ISO/IEC 27017:2015, ISO/IEC 27018:2019, FedRAMP (Certified Class D), NIST 800-171 Rev. 2, TISAX, Cyber Essentials, Cyber Essentials Plus, GDPR, ITAR, Microsoft SSPA
slug: icertis
tags:
- Company
- Enterprise
- Contract Lifecycle Management
- Contract Intelligence
- Legal Tech
- Artificial Intelligence
- Procurement
- Contract Management
- Software-as-a-Service
website: https://www.icertis.com/
---
