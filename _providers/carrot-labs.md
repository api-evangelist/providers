---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    event_surface_described: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The SuperPenguin platform tracks and attributes AI spend per request, per customer, per feature, and per prompt version across 14+ LLM, speech, and gateway providers. Access is via first-party Python '
  name: SuperPenguin AI Spend Intelligence
  slug: superpenguin-ai-spend-intelligence
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/carrot-labs/plans/carrot-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carrot-labs-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://superpenguin.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://superpenguin.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://superpenguin.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://superpenguin.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://superpenguin.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://superpenguin.ai/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://superpenguin.ai/signup
- group: start
  title: ''
  type: Login
  url: https://superpenguin.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://superpenguin.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://superpenguin.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://superpenguin.ai/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://superpenguin.ai/blog/rss.xml
- group: company
  title: ''
  type: Twitter
  url: https://x.com/carrotlabs__ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/carrot-labs-ai
- group: agent
  href: https://artifacts.apis.io/carrot-labs/llms/carrot-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carrot-labs-llms.txt
- group: build
  href: https://artifacts.apis.io/carrot-labs/packages/carrot-labs-packages.yml
  title: ''
  type: Packages
  url: packages/carrot-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/carrot-labs/packages/carrot-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/carrot-labs-packages.yml
- group: auth
  href: https://artifacts.apis.io/carrot-labs/authentication/carrot-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/carrot-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/carrot-labs/conventions/carrot-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/carrot-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/carrot-labs/conventions/carrot-labs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/carrot-labs-conventions.yml
- group: auth
  href: https://artifacts.apis.io/carrot-labs/security/carrot-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carrot-labs-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/carrot-labs/terms/carrot-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carrot-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carrot-labs/privacy/carrot-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carrot-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carrot-labs/eligibility/carrot-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carrot-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/carrot-labs/ai-preferences/carrot-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/carrot-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/carrot-labs/data-license/carrot-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carrot-labs-data-license.yml
created: '2026-07-17'
description: Carrot Labs is the company behind SuperPenguin, an AI spend intelligence platform that tracks, attributes, and forecasts spending across 14+ LLM, speech, and gateway providers including OpenAI, Anthropic, Google Gemini, AWS Bedrock, Vercel AI Gateway, Deepgram, ElevenLabs, LiveKit, and LiteLLM. SuperPenguin provides per-request cost attribution (by customer, feature, team, environment, prompt key, and prompt version), a multi-provider spend dashboard, prompt version analytics, engineering ROI via Cursor pull-request cost attribution, billing reconciliation against actual provider invoices, and spend alerts over Slack, email, or Discord. It ships lightweight first-party Python (`pip install superpenguin`) and TypeScript (`npm install @superpenguin/js`) SDKs that wrap native provider clients, add sub-10ms overhead, and capture cost metadata without storing prompt or response content by default. Carrot Labs is a Y Combinator (Winter 2026) company based in San Francisco.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carrot-labs.png
layout: provider
modified: '2026-07-18'
name: Carrot Labs
nav: Providers
network: true
overview: 'Carrot Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, FinOps, AIOps, and Cost Management.


  Carrot Labs'' developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, engineering blog, authentication, and 20 more developer resources.'
plans:
- name: Carrot Labs Plans Pricing
  plan_count: 4
  slug: carrot-labs-plans-pricing
random_paper: 34
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 33.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.25
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 33.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carrot-labs/carrot-labs-2026-07-25T204642.png
security:
- kind: authentication
  name: Carrot Labs Authentication
  slug: carrot-labs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Carrot Labs Domain Security
  slug: carrot-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: carrot-labs
tags:
- Company
- Artificial Intelligence
- FinOps
- AIOps
- Cost Management
- LLM
- Observability
- Developer Tools
website: https://superpenguin.ai
---
