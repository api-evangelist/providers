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
  href: https://artifacts.apis.io/ignitetech/hosts/ignitetech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ignitetech-hosts.yml
- group: other
  href: https://artifacts.apis.io/ignitetech/vendors/ignitetech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ignitetech-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://ignitetech.ai/about/leadership/
- group: company
  title: ''
  type: Website
  url: https://ignitetech.ai/
- group: company
  title: ''
  type: About
  url: https://ignitetech.ai/about/
- group: company
  title: ''
  type: Blog
  url: https://ignitetech.ai/news/
- group: operate
  title: ''
  type: Support
  url: https://ignitetech.ai/get-support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ignitetech.ai/about/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ignitetech.ai/website-terms-use/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/IgniteTech
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ignitetech.com/
- group: agent
  href: https://artifacts.apis.io/ignitetech/llms/ignitetech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ignitetech-llms.txt
- group: design
  href: https://artifacts.apis.io/ignitetech/lifecycle/ignitetech-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ignitetech-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/ignitetech/security/ignitetech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ignitetech-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ignitetech/terms/ignitetech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ignitetech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ignitetech/privacy/ignitetech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ignitetech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ignitetech/eligibility/ignitetech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ignitetech-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ignitetech/ai-preferences/ignitetech-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ignitetech-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ignitetech/data-license/ignitetech-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ignitetech-data-license.yml
coverage:
  checked: '2026-11-07'
  detail: IgniteTech's ignitetech.ai site and its own llms.txt describe an acquired enterprise-software portfolio with no developer portal, API reference or published contract; /developers/ and /pricing/ 404 and no api.ignitetech.ai host resolves.
  evidence:
  - status: 200
    url: https://ignitetech.ai/llms.txt
  - status: 404
    url: https://ignitetech.ai/developers/
  - status: 404
    url: https://ignitetech.ai/pricing/
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: IgniteTech is a global, AI-first enterprise software company (headquartered in Austin, Texas, and operating remote-first across 30+ countries) that acquires, revitalizes, and supports mission-critical enterprise software and embeds AI-powered capabilities across its portfolio — an operating model the company brands "AI-DNA." Its Native AI products include Eloquens AI (automated, context-aware email response), MyPersonas (AI digital clones of key employees that answer repetitive questions via a video chat-style interface), and Adminio AI (meeting scheduling through intelligent email orchestration). The IgniteTech Unlimited software library spans acquired enterprise brands such as GFI Software, Khoros (Communities and Care), Jive, DNN, Gensym, Computron, GRID (supply chain, via the Suuchi acquisition), Knova, AnswerHub, ACORN, TradeBeam, and SalesBuilder. Led by CEO Eric Vaughan, the company positions itself as an AI enterprise software company rather than only a software holding
  company.
image: https://ignitetech.ai/wp-content/uploads/2025/07/logo-200-01.png
layout: provider
modified: '2026-11-07'
name: IgniteTech
nav: Providers
network: true
overview: 'IgniteTech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Enterprise Software, Artificial Intelligence, and Software Portfolio.


  IgniteTech''s developer surface includes engineering blog, support, and 17 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 15.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.05
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ignitetech/ignitetech-2026-07-25T222052.png
security:
- kind: domain-security
  name: IgniteTech Domain Security
  slug: ignitetech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ignitetech
tags:
- Company
- Software-as-a-Service
- Enterprise Software
- Artificial Intelligence
- Software Portfolio
- Customer Engagement
- Supply Chain
- Knowledge Management
website: https://ignitetech.ai/
---
