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
  url: https://42maru.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://github.com/42maru/saas-eng-gitbook
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/42maru/saas-eng-gitbook
- group: company
  title: ''
  type: Blog
  url: https://www.42maru.ai/en/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.42maru.ai/en/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/42maru
- group: auth
  href: https://artifacts.apis.io/42maru/security/42maru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/42maru-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/42maru/well-known/42maru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/42maru-well-known.yml
- group: agent
  href: https://artifacts.apis.io/42maru/llms/42maru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/42maru-llms.txt
created: '2026-07-17'
description: '42Maru is a South Korean AI deep-tech company building a Deep Semantic TA (Text Analytics) and QA (Question Answering) platform that understands the true intent behind a user''s question and returns a single answer drawn from large sets of unstructured documents. Its cognitive-search stack pairs document retrieval with Machine Reading Comprehension (MRC) and is delivered as enterprise chatbots (CHAT42), question-answering engines (QA42), natural-language processing (NL42), and the Platform42 SaaS. 42Maru ranked #1 on Stanford''s SQuAD 2.0 machine-reading benchmark, won an AWS AI Challenge award, and is a Techstars London alumnus. It was added to the API Evangelist network from the Techstars portfolio and enriched from its public marketing site, GitHub organizations, and gitbook documentation; no public REST API, OpenAPI, first-party SDK, or /.well-known discovery surface was found — Platform42 API access appears to be provisioned per enterprise customer.'
image: https://42maru.ai/media/images/42MARU_pabikon.2e16d0ba.fill-64x64.png
layout: provider
modified: '2026-07-17'
name: 42Maru
nav: Providers
network: true
overview: '42Maru is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Natural Language Processing, and Question Answering.


  42Maru''s developer surface includes documentation, engineering blog, support, and 6 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.53
      facet: regulatory
      mean: 17.9
      score: 1.0
      weight: 0.15
    base: 11.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.75
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 8.7
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/42maru/42maru-2026-07-25T181206.png
security:
- kind: domain-security
  name: 42Maru Domain Security
  slug: 42maru-domain-security
  summary_line: TLSv1.3 · DMARC
slug: 42maru
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Natural Language Processing
- Question Answering
- Cognitive Search
- Machine Reading Comprehension
- Chatbots
- Enterprise Search
- Deep Learning
website: https://42maru.ai/
---
