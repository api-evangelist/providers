---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Preview (Pre-GA) REST API on the Google Cloud Discovery Engine service (v1alpha) for Gemini Notebook Enterprise: create, retrieve, list recently viewed, share and batch delete notebooks; batch create,'
  name: Gemini Notebook Enterprise API
  slug: notebooklm-enterprise-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/notebooklm/plans/notebooklm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/notebooklm-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/notebooklm/authentication/notebooklm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/notebooklm-authentication.yml
- group: design
  href: https://artifacts.apis.io/notebooklm/lifecycle/notebooklm-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/notebooklm-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/notebooklm/hosts/notebooklm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/notebooklm-hosts.yml
- group: build
  href: https://artifacts.apis.io/notebooklm/packages/notebooklm-packages.yml
  title: ''
  type: SDKs
  url: packages/notebooklm-packages.yml
- group: build
  href: https://artifacts.apis.io/notebooklm/packages/notebooklm-packages.yml
  title: ''
  type: Packages
  url: packages/notebooklm-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.home.google.com/matter/checklist
- group: auth
  href: https://artifacts.apis.io/notebooklm/security/notebooklm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notebooklm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://notebook.google/
- group: docs
  title: ''
  type: Documentation
  url: https://support.google.com/notebooklm
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloud.google.com/gemini/enterprise/notebooklm-enterprise/docs/overview
- group: start
  title: ''
  type: SignUp
  url: https://notebook.google.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.google/innovation-and-ai/technology/ai/notebooklm-google-ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://notebook.google/plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
created: '2026-05-11'
description: 'Gemini Notebook, formerly Google NotebookLM, is Google''s AI research and thinking partner: users add sources such as documents, PDFs, web pages and notes and Gemini models ground chat, summaries, study guides, slides, flashcards and Audio and Video Overviews in that material. The consumer product is offered free and in Google AI Plus, Pro and Ultra plans, and for organizations through Google Workspace and Google Cloud. Gemini Notebook Enterprise (Google Cloud) exposes a Preview REST API on the Discovery Engine service (v1alpha) to create, get, list, share and delete notebooks, add and remove sources, and create or delete Audio Overviews.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/notebooklm.png
layout: provider
modified: '2026-11-11'
name: Gemini Notebook (NotebookLM)
nav: Providers
network: true
overview: 'Gemini Notebook (NotebookLM) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Research, Knowledge Management, Document Analysis, and Generative AI.


  Gemini Notebook (NotebookLM)''s developer surface includes authentication, getting-started guide, documentation, signup flow, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Gemini Notebook (NotebookLM) Plans Pricing
  plan_count: 5
  slug: notebooklm-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 17.9
      score: 15.2
      weight: 0.15
    base: 25.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.2
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 25.2
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/notebooklm/notebooklm-2026-06-20T190424.png
security:
- kind: authentication
  name: Gemini Notebook (NotebookLM) Authentication
  slug: notebooklm-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Gemini Notebook (NotebookLM) Domain Security
  slug: notebooklm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: notebooklm
tags:
- Artificial Intelligence
- Research
- Knowledge Management
- Document Analysis
- Generative AI
- Google
- Notebooks
website: https://notebook.google/
---
