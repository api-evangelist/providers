---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.afiniti.com/
- group: company
  title: ''
  type: About
  url: https://www.afiniti.com/about-us/
- group: other
  title: ''
  type: Products
  url: https://www.afiniti.com/products/
- group: company
  title: Afiniti Link partner integration program
  type: Partners
  url: https://www.afiniti.com/afiniti-link/
- group: company
  title: ''
  type: Blog
  url: https://www.afiniti.com/blogs/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.afiniti.com/feed/
- group: company
  title: ''
  type: News
  url: https://www.afiniti.com/news/
- group: operate
  title: Contact Afiniti
  type: Support
  url: https://www.afiniti.com/contact/
- group: start
  title: Book a demo
  type: SignUp
  url: https://www.afiniti.com/book-a-demo/
- group: start
  title: Afiniti customer portal (ASP.NET login — not a developer portal)
  type: Login
  url: https://portal.afiniti.com/AfinitiPortal/Login.aspx
- group: auth
  title: Afiniti Trust Center (SafeBase)
  type: TrustCenter
  url: https://trust.afiniti.com/
- group: auth
  href: https://artifacts.apis.io/afiniti/security/afiniti-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/afiniti-trust-center.yml
- group: auth
  title: Trust at Afiniti — certifications and compliance program
  type: Compliance
  url: https://www.afiniti.com/trust-center/
- group: commercial
  title: ''
  type: Legal
  url: https://www.afiniti.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.afiniti.com/legal/privacy-policy/
- group: build
  title: ''
  type: CodeOfConduct
  url: https://www.afiniti.com/legal/code-of-conduct/
- group: other
  title: ''
  type: Patents
  url: https://www.afiniti.com/legal/patents/
- group: company
  title: ''
  type: Careers
  url: https://www.afiniti.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/afiniti-com
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@afinitiai
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/afinitiai
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/afiniti_stock/
- group: agent
  href: https://artifacts.apis.io/afiniti/llms/afiniti-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/afiniti-llms.txt
- group: build
  href: https://artifacts.apis.io/afiniti/packages/afiniti-packages.yml
  title: ''
  type: Packages
  url: packages/afiniti-packages.yml
- group: auth
  href: https://artifacts.apis.io/afiniti/security/afiniti-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/afiniti-domain-security.yml
- group: other
  href: https://artifacts.apis.io/afiniti/privacy/afiniti-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/afiniti-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/afiniti/compliance/afiniti-compliance.yml
  title: ''
  type: Attestations
  url: compliance/afiniti-compliance.yml
coverage:
  checked: '2026-08-06'
  detail: Afiniti's only developer-facing page, Afiniti Link, advertises "APIs, SDKs, documentation and service delivery bootcamps" but ships them exclusively through a "Join Afiniti Link" partner-certification form — there is no reference, no spec, and no api./docs./developer.afiniti.com host in DNS at all.
  evidence:
  - status: 200
    url: https://www.afiniti.com/afiniti-link/
  - status: 410
    url: https://www.afiniti.com/openapi.json
  - status: 404
    url: https://www.afiniti.com/.well-known/agent-card.json
  - status: 200
    url: https://portal.afiniti.com/AfinitiPortal/Login.aspx
  reason: sales-gate
  state: gated
created: '2026-08-06'
description: 'Afiniti is an enterprise contact center AI company whose patented behavioral pairing technology matches inbound customers with the agent most likely to produce a desired business outcome, measured against a continuously alternating ON/OFF control benchmark. In 2026 the company extended pairing into what it calls Outcome Orchestration, a unified AI decisioning platform spanning four products: Afiniti Pairing, Afiniti Orchestrator, Afiniti Intelligence and Afiniti Agents. Afiniti sits as a decisioning layer above existing CCaaS, ACD, IVR/IVA, CRM and workforce platforms rather than replacing them, and is deployed at telco, financial services, insurance, healthcare and travel/hospitality enterprises. Integration reaches customers through host platform ecosystems (Genesys AppFoundry, NICE CXexchange/DEVone, Five9) and through the Afiniti Link partner program, which advertises APIs and SDKs to certified partners but publishes no public developer portal, API reference, or machine-readable
  specification.'
image: https://www.afiniti.com/wp-content/uploads/2023/08/Logo-blue.svg
layout: provider
modified: '2026-08-06'
name: Afiniti
nav: Providers
network: true
overview: 'Afiniti is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Contact Center, Customer Experience, and Machine Learning.


  Afiniti''s developer surface includes engineering blog, product news, support, signup flow, legal docs, YouTube channel, and 21 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 15.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.71
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/afiniti/afiniti-2026-08-07T161026.png
security:
- kind: domain-security
  name: Afiniti Domain Security
  slug: afiniti-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Afiniti Trust Center
  slug: afiniti-trust-center
  summary_line: SOC 2 Type 2, HITRUST, SOC 3, ISO/IEC 27001, ISO/IEC 27701, GDPR, CCPA, EcoVadis
slug: afiniti
tags:
- Company
- Artificial Intelligence
- Contact Center
- Customer Experience
- Machine Learning
- Enterprise AI
- Call Routing
- CCaaS
website: https://www.afiniti.com/
---
