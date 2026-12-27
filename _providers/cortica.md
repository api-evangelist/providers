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
- group: auth
  href: https://artifacts.apis.io/cortica/security/cortica-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cortica-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cortica.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cortica.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cortica.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cortica/
- group: commercial
  href: https://artifacts.apis.io/cortica/terms/cortica-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cortica-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cortica/privacy/cortica-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cortica-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cortica/eligibility/cortica-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cortica-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cortica/ai-preferences/cortica-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cortica-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cortica/data-license/cortica-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cortica-data-license.yml
coverage:
  checked: '2026-08-11'
  detail: Cortica Ltd is an Israeli Autonomous AI venture builder whose technology reaches the market only through spin-outs and joint ventures (Autobrains, Corsight, Corsound, SeeTrue, CordiGuide, Qualisense), and cortica.com is a three-page WordPress marketing site — its full sitemap is the homepage, a privacy policy, a terms page, 24 reposted press mentions and 6 portfolio pages, with no developer portal, no docs host and no api./docs./developer. subdomain resolving in DNS; the only 200-returning JSON API on the domain is the stock WordPress CMS backend at /wp-json/ (namespaces wp/v2, oembed/1.0, contact-form-7/v1, objectcache/v1, wp-site-health/v1, wp-block-editor/v1, wp-abilities/v1 — all core or plugin, none a product API), and every OpenAPI, GraphQL, llms.txt and /.well-known/ probe returned 404.
  evidence:
  - status: 404
    url: https://cortica.com/openapi.json
  - status: 404
    url: https://cortica.com/swagger.json
  - status: 404
    url: https://cortica.com/graphql
  - status: 404
    url: https://cortica.com/llms.txt
  - status: 404
    url: https://cortica.com/.well-known/agent-card.json
  - status: 404
    url: https://cortica.com/.well-known/agent.json
  - status: 404
    url: https://cortica.com/.well-known/security.txt
  - status: 200
    url: https://cortica.com/wp-json/
  - status: 200
    url: https://api.github.com/users/cortica-inc
  reason: no-developer-program
  state: none
created: '2026-08-11'
description: 'Cortica is a Tel Aviv, Israel based Autonomous AI company founded in 2007 that builds and spins out category-leading AI companies. Its self-learning, unsupervised "Autonomous AI" is modelled on the mammalian cortex — signatures instead of labels, adaptive architecture, and self-learning neural networks that index high volumes of visual, audio, radar and time-series signal on low-compute platforms. Cortica states it has invested more than $250M over 15 years and holds 300+ patents, and it operates as a venture builder rather than a product vendor: its technology reaches the market through partner joint ventures and spin-outs including Autobrains (autonomous driving), Corsight AI (facial recognition), Corsound AI (voice), SeeTrue (airport security screening), CordiGuide (medical imaging) and Lean AI / Qualisense (industrial quality inspection, with Johnson Electric). Cortica itself publishes no developer program, API, SDK or machine-readable specification on its own domain.'
image: https://cortica.com/wp-content/uploads/2023/05/Favicon.png
layout: provider
modified: '2026-08-11'
name: Cortica
nav: Providers
network: true
overview: Cortica is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Computer Vision, Machine Learning, and Autonomous Systems.
random_paper: 21
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.97
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cortica/cortica-2026-09-02T145148.png
security:
- kind: domain-security
  name: Cortica Domain Security
  slug: cortica-domain-security
  summary_line: TLSv1.3
slug: cortica
tags:
- Company
- Artificial Intelligence
- Computer Vision
- Machine Learning
- Autonomous Systems
- Venture Builder
- Israel
- Deep Tech
website: https://cortica.com/
---
