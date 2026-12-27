---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
asyncapis:
- description: ''
  name: Yanyin Webhooks
  slug: yanyin-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.yanyin.tech
- group: start
  title: Mega Open Platform (Developer Center)
  type: DeveloperPortal
  url: https://www.yanyin.tech/product/mega-open-platform
- group: docs
  title: Open Platform product documentation
  type: Documentation
  url: https://www.yanyin.tech/product/mega-open-platform
- group: commercial
  title: ''
  type: Pricing
  url: https://www.yanyin.tech/price
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.yanyin.tech/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.yanyin.tech/register
- group: start
  title: ''
  type: Login
  url: https://app.yanyin.tech/login
- group: company
  title: News
  type: Blog
  url: https://www.yanyin.tech/news
- group: operate
  title: Contact / Support
  type: Support
  url: https://www.yanyin.tech/company#contact-us
- group: auth
  href: https://artifacts.apis.io/yanyin/authentication/yanyin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yanyin-authentication.yml
- group: design
  href: https://artifacts.apis.io/yanyin/conventions/yanyin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/yanyin-conventions.yml
- group: design
  href: https://artifacts.apis.io/yanyin/conventions/yanyin-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/yanyin-conventions.yml
- group: design
  href: https://artifacts.apis.io/yanyin/asyncapi/yanyin-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/yanyin-webhooks.yml
- group: design
  href: https://artifacts.apis.io/yanyin/conformance/yanyin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yanyin-conformance.yml
- group: auth
  href: https://artifacts.apis.io/yanyin/conformance/yanyin-conformance.yml
  title: ISO 9001 / 27001 / 20000, MLPS Level 3
  type: Compliance
  url: conformance/yanyin-conformance.yml
- group: agent
  href: https://artifacts.apis.io/yanyin/llms/yanyin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yanyin-llms.txt
- group: auth
  href: https://artifacts.apis.io/yanyin/security/yanyin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yanyin-domain-security.yml
- group: other
  href: https://artifacts.apis.io/yanyin/privacy/yanyin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yanyin-privacy-policy.yml
created: '2026-07-17'
description: Yanyin Technology (衍因科技) is a Shanghai-based biomedical AI company building 衍因智研云 (Yanyin Zhiyun), a digital research-collaboration platform for life-sciences R&D. Its product suite spans an electronic lab notebook (Yan Note), molecular biology tools (Yan Molecule), a LIMS (Yan LIMS), AI literature and experiment assistants (Yan Research, Yan Reviewer, Yan Advisor), and the enterprise AI MEGASphere platform, whose Mega Open Platform exposes an API gateway (API Key and OAuth2 client-credentials authentication, rate limiting, request signing, idempotency and retries, versioning), a developer center with online docs, SDKs and a sandbox, and webhook callback management with HMAC signing and event replay. Yanyin serves 80+ pharma companies, 280+ research institutions and hospitals, and 430+ universities, and holds ISO 9001, ISO 27001 and ISO 20000 certifications plus China MLPS Level 3. Backed by Qiming Venture Partners.
image: https://www.yanyin.tech/website2/apple-touch-icon.sxr5Uh9x.png
layout: provider
modified: '2026-07-21'
name: Yanyin Technology
nav: Providers
network: true
overview: 'Yanyin Technology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Artificial Intelligence, and Research.


  The Yanyin Technology catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Yanyin Technology''s developer surface includes documentation, pricing, signup flow, engineering blog, support, authentication, and 12 more developer resources.'
random_paper: 24
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.61
      facet: regulatory
      mean: 12.1
      score: 16.2
      weight: 0.15
    base: 31.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.99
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
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 32.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/yanyin/yanyin-2026-09-02T171222.png
security:
- kind: authentication
  name: Yanyin Technology Authentication
  slug: yanyin-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Yanyin Technology Domain Security
  slug: yanyin-domain-security
  summary_line: TLSv1.3 · HSTS
slug: yanyin
tags:
- Company
- Biotechnology
- Life Sciences
- Artificial Intelligence
- Research
- Electronic Lab Notebook
- LIMS
- Software-as-a-Service
- China
website: https://www.yanyin.tech
---
