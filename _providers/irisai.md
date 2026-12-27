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
- group: company
  title: ''
  type: Website
  url: https://iris.ai
- group: company
  title: ''
  type: Blog
  url: https://iris.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://iris.ai/help-center/
- group: operate
  title: ''
  type: HelpCenter
  url: https://iris.ai/help-center/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://iris.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://iris.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/irisai/security/irisai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/irisai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/irisai/terms/irisai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/irisai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/irisai/privacy/irisai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/irisai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/irisai/eligibility/irisai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/irisai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/irisai/ai-preferences/irisai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/irisai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/irisai/data-license/irisai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/irisai-data-license.yml
created: '2026-07-17'
description: Iris.ai is a Norwegian AI company providing an AI knowledge foundation for regulated enterprises, turning complex enterprise and scientific data into trustworthy, compliant AI. Its platform spans three products — Axion (data organization for AI-ready intelligence), Neuralith (enterprise knowledge integration into AI engines), and RSpace, the Researcher Workspace that lets R&D teams, librarians, and academics search, filter, analyze, extract, summarize, and report across scientific literature. Iris.ai is backed by 500 Global. The company does not currently publish a public developer API, SDKs, or a developer portal; this profile captures its public identity and domain-security posture pending any future developer surface.
image: https://corporate-cdn.iris.ai/iris-open-graph-cover-1200x626.png
layout: provider
modified: '2026-07-19'
name: Iris.ai
nav: Providers
network: true
overview: 'Iris.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Research, and Knowledge Management.


  Iris.ai''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 8.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.94
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/irisai/irisai-2026-07-25T222907.png
security:
- kind: domain-security
  name: Iris.ai Domain Security
  slug: irisai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: irisai
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Research
- Knowledge Management
- Enterprise
- Data
website: https://iris.ai
---
