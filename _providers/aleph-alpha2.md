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
  band: human-only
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The PhariaInference HTTP API provides access to Aleph Alpha's specialized language models for text completion, chat completions, embeddings, semantic (symmetric and asymmetric) search, tokenization/de
  name: PhariaInference API
  slug: phariainference-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/aleph-alpha2/security/aleph-alpha2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aleph-alpha2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aleph-alpha.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.aleph-alpha.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aleph-alpha.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aleph-alpha.com/phariaai-dev-guide/latest/pharia-openapi/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aleph-alpha.com/products/apis/pharia-inference/
- group: company
  title: ''
  type: Blog
  url: https://aleph-alpha.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://supportportal.aleph-alpha.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Aleph-Alpha
- group: start
  title: ''
  type: SignUp
  url: https://app.aleph-alpha.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aleph-alpha.com/datenschutz/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aleph-alpha.com/impressum/
- group: build
  href: https://artifacts.apis.io/aleph-alpha2/packages/aleph-alpha2-packages.yml
  title: ''
  type: Packages
  url: packages/aleph-alpha2-packages.yml
- group: build
  href: https://artifacts.apis.io/aleph-alpha2/packages/aleph-alpha2-packages.yml
  title: ''
  type: SDKs
  url: packages/aleph-alpha2-packages.yml
- group: auth
  href: https://artifacts.apis.io/aleph-alpha2/authentication/aleph-alpha2-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aleph-alpha2-authentication.yml
- group: agent
  href: https://artifacts.apis.io/aleph-alpha2/well-known/aleph-alpha2-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aleph-alpha2-well-known.yml
- group: agent
  href: https://artifacts.apis.io/aleph-alpha2/llms/aleph-alpha2-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aleph-alpha2-llms.txt
- group: other
  href: https://artifacts.apis.io/aleph-alpha2/privacy/aleph-alpha2-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aleph-alpha2-privacy-policy.yml
created: '2026-07-17'
description: Aleph Alpha is a Heidelberg, Germany-based artificial intelligence company building sovereign, specialized large language models (SLLMs) for European enterprises and public-sector organizations operating in regulated and sensitive domains. Its PhariaAI suite is an end-to-end, self-hostable stack — PhariaStudio for building AI applications, PhariaAssistant for knowledge workers, and PhariaOS for resource management, alongside the PhariaInference, PhariaSearch, and PhariaData APIs — engineered for data sovereignty, transparency, and EU regulatory compliance while running on European infrastructure. The PhariaInference HTTP API exposes text completion, chat, embeddings, semantic search, tokenization, and explainability, accessed with a bearer token issued from app.aleph-alpha.com and supported by an official open-source Python client.
image: https://raw.githubusercontent.com/api-evangelist/aleph-alpha2/refs/heads/main/apis.yml
layout: provider
modified: '2026-07-17'
name: Aleph Alpha2
nav: Providers
network: true
overview: 'Aleph Alpha2 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, LLM, Machine Learning, and Generative AI.


  Aleph Alpha2''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 11 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 17.9
      score: 13.1
      weight: 0.15
    base: 24.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.16
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 26.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 24.2
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aleph-alpha2/aleph-alpha2-2026-07-25T195554.png
security:
- kind: authentication
  name: Aleph Alpha2 Authentication
  slug: aleph-alpha2-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Aleph Alpha2 Domain Security
  slug: aleph-alpha2-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aleph-alpha2
tags:
- Company
- Artificial Intelligence
- LLM
- Machine Learning
- Generative AI
- Sovereign AI
- Inference
- Embeddings
- Europe
- Germany
- Enterprise AI
website: https://aleph-alpha.com/
---
