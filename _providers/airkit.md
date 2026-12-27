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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.salesforce.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salesforce.com/company/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.salesforce.com/slack/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.salesforce.com/news/
- group: start
  title: ''
  type: Login
  url: https://iis.digital.salesforce.com/services/auth/login
- group: other
  title: ''
  type: Leadership
  url: https://www.salesforce.com/company/leadership/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.salesforce.com/
- group: company
  title: ''
  type: Blog
  url: https://admin.salesforce.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.salesforce.com/blog/onboard-employees-customer-journey/
- group: docs
  title: ''
  type: Documentation
  url: https://help.salesforce.com/
- group: agent
  href: https://artifacts.apis.io/airkit/llms/airkit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airkit-llms.txt
- group: agent
  href: https://artifacts.apis.io/airkit/well-known/airkit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/airkit-well-known.yml
- group: other
  href: https://artifacts.apis.io/airkit/hosts/airkit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/airkit-hosts.yml
- group: other
  title: Salesforce
  type: ParentCompany
  url: https://apis.io/providers/salesforce/
- group: auth
  href: https://artifacts.apis.io/airkit/security/airkit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airkit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.airkit.com
coverage:
  checked: '2026-11-25'
  detail: AirKit was acquired by Salesforce; www.airkit.com, airkit.ai, docs.airkit.com and support.airkit.com all redirect to salesforce.com/agentforce and no AirKit-owned API, docs or package remains.
  evidence:
  - status: 301
    url: http://www.airkit.com
  - status: 301
    url: https://docs.airkit.com
  - status: 301
    url: https://support.airkit.com
  reason: defunct
  state: none
created: '2026-07-17'
description: AirKit (Airkit.ai) was a low-code platform for building customer-facing digital experiences and, later, AI-powered customer service agents, backed by Accel and Emergence Capital. The company was acquired by Salesforce (announced 2023) and its technology now underpins Salesforce Agentforce. As of this enrichment pass, www.airkit.com 301-redirects to salesforce.com/agentforce and the domain's CAA records point to salesforce.com, so AirKit no longer operates an independent developer surface, API, documentation, or portal of its own — all first-party discovery URLs resolve into Salesforce properties. This profile is retained as an acquired-company record; enrichment beyond domain-level DNS/TLS evidence is not applicable.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/airkit.png
layout: provider
modified: '2026-08-21'
name: AirKit
nav: Providers
network: true
overview: 'AirKit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automation, Low-Code, Customer Experience, and Conversational AI.


  AirKit''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.22
      facet: regulatory
      mean: 17.9
      score: 19.4
      weight: 0.15
    base: 19.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.44
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 19.4
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/airkit/airkit-2026-07-25T195425.png
security:
- kind: domain-security
  name: AirKit Domain Security
  slug: airkit-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: airkit
tags:
- Company
- Automation
- Low-Code
- Customer Experience
- Conversational AI
- Acquired
- Salesforce
website: http://www.airkit.com
---
