---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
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
- description: OpenAI-compatible inference API from Aster serving open-weight models (gpt-oss-120b, gpt-oss-120b-fast, GLM 5.2). Authenticate with an Aster API key created in the inference console and set the base U
  name: Aster Inference API
  slug: aster-inference-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/asterlab/plans/asterlab-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/asterlab-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.asterlab.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.asterlab.ai/inference/console
- group: docs
  title: ''
  type: Documentation
  url: https://www.asterlab.ai/inference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.asterlab.ai/inference
- group: commercial
  title: ''
  type: Pricing
  url: https://www.asterlab.ai/inference
- group: start
  title: ''
  type: SignUp
  url: https://www.asterlab.ai/inference/console
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.asterlab.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.asterlab.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.asterlab.ai/research/scaling_autonomous_research_to_thousands_of_agents
- group: operate
  title: ''
  type: Support
  url: mailto:info@asterlab.ai
- group: auth
  href: https://artifacts.apis.io/asterlab/authentication/asterlab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/asterlab-authentication.yml
- group: design
  href: https://artifacts.apis.io/asterlab/conventions/asterlab-conventions.yml
  title: ''
  type: Conventions
  url: conventions/asterlab-conventions.yml
- group: agent
  href: https://artifacts.apis.io/asterlab/well-known/asterlab-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/asterlab-well-known.yml
- group: agent
  href: https://artifacts.apis.io/asterlab/llms/asterlab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asterlab-llms.txt
- group: auth
  href: https://artifacts.apis.io/asterlab/security/asterlab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asterlab-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/asterlab/terms/asterlab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/asterlab-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/asterlab/privacy/asterlab-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asterlab-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/asterlab/eligibility/asterlab-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/asterlab-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/asterlab/ai-preferences/asterlab-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/asterlab-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/asterlab/data-license/asterlab-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/asterlab-data-license.yml
created: '2026-07-17'
description: Aster (Aster AI Labs, PBC), operating as Asterlab, is a San Francisco based Y Combinator (Spring 2026) public benefit corporation building autonomous research systems that coordinate thousands of AI research agents working in parallel to automate open-ended scientific discovery. The company used that same autonomous-research system to optimize its own inference stack and now offers Aster Inference, an OpenAI-compatible inference API serving open-weight models (gpt-oss-120b, gpt-oss-120b-fast, and Z.ai's GLM 5.2) at what it benchmarks as the fastest gpt-oss-120b output speed on GPU (644 tok/s). The API works with the official OpenAI Python and JS SDKs, LangChain, LiteLLM, Cursor, the Vercel AI SDK, and most agent frameworks by pointing the base URL at https://api.asterlab.ai/v1, with zero data retention by default.
image: https://www.asterlab.ai/og/default.png
layout: provider
modified: '2026-07-18'
name: Asterlab
nav: Providers
network: true
overview: 'Asterlab is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, LLM, and Inference.


  Asterlab''s developer surface includes documentation, getting-started guide, pricing, signup flow, engineering blog, support, authentication, and 14 more developer resources.'
plans:
- name: Asterlab Plans Pricing
  plan_count: 6
  slug: asterlab-plans-pricing
random_paper: 6
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 32.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.1
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 32.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asterlab/asterlab-2026-07-25T201459.png
security:
- kind: authentication
  name: Asterlab Authentication
  slug: asterlab-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Asterlab Domain Security
  slug: asterlab-domain-security
  summary_line: TLSv1.3 · HSTS
slug: asterlab
tags:
- Company
- Artificial Intelligence
- Machine Learning
- LLM
- Inference
- OpenAI-Compatible
- Autonomous Research
- GPU
- Developer Tools
website: https://www.asterlab.ai/
---
