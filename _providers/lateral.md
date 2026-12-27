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
  href: https://artifacts.apis.io/lateral/security/lateral-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lateral-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lateral.io
- group: company
  title: ''
  type: About
  url: https://www.lateral.io/about
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.lateral.io/help
- group: company
  title: ''
  type: Blog
  url: https://www.lateral.io/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lateral.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lateral.io/terms-privacy-security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lateral.io/privacy-policy/version-1-2
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lateral
- group: company
  title: ''
  type: Twitter
  url: https://www.twitter.com/uselateral
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lateral-gmbh
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC1l_3I62o9v7Q7N8zKQvVwQ
- group: other
  title: ''
  type: Email
  url: mailto:hello@lateral.io
- group: other
  title: ''
  type: Successor
  url: https://www.coordination.network
- group: build
  href: https://artifacts.apis.io/lateral/packages/lateral-packages.yml
  title: ''
  type: Packages
  url: packages/lateral-packages.yml
- group: build
  href: https://artifacts.apis.io/lateral/packages/lateral-packages.yml
  title: ''
  type: SDKs
  url: packages/lateral-packages.yml
- group: agent
  href: https://artifacts.apis.io/lateral/well-known/lateral-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lateral-well-known.yml
- group: design
  href: https://artifacts.apis.io/lateral/lifecycle/lateral-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lateral-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/lateral/llms/lateral-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lateral-llms.txt
- group: other
  href: https://artifacts.apis.io/lateral/privacy/lateral-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lateral-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/lateral/ai-preferences/lateral-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lateral-ai-preferences.yml
created: '2026-07-17'
description: Lateral was a Berlin- and Hobart-based AI research software company founded in 2013 that built machine-learning powered content recommendation and document navigation tools. Its early product was a conceptual text-matching and recommendation API that let developers insert documents and retrieve semantically similar content, with pre-populated corpora covering arXiv, PubMed, Wikipedia, news and SEC filings. The company later pivoted to an LLM-assisted research workspace for navigating information across large document sets, and published open-source research on hyperbolic-space word embeddings (Poincare embeddings, hyperplane hashers, WARP recommenders). Lateral was permanently shut down on 26 June 2025; the team pointed users to a successor open-source research platform at coordination.network. The public API, its documentation host and the application host are all retired, so this profile documents a historical API surface and the client libraries that remain published.
image: https://cdn.prod.website-files.com/604f6b2251674c0379a638b8/61a511aeafe19f5ff2965c3a_lateral.jpg
layout: provider
modified: '2026-07-19'
name: Lateral
nav: Providers
network: true
overview: 'Lateral is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Recommendations, and Search.


  Lateral''s developer surface includes engineering blog, pricing, YouTube channel, and 18 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  lifecycle: defunct
  previous_composite: 0.0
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
screenshot: https://apis.io/screenshots/lateral/lateral-2026-07-25T224557.png
security:
- kind: domain-security
  name: Lateral Domain Security
  slug: lateral-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lateral
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Recommendations
- Search
- Research
- Natural Language Processing
- Document Management
- Sunset
- Defunct
website: https://www.lateral.io
---
