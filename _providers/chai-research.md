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
  href: https://artifacts.apis.io/chai-research/security/chai-research-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chai-research-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.chai-research.com/
- group: other
  title: ''
  type: Company
  url: https://forgeglobal.com/chai-research_stock/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.chaiverse.com/
- group: start
  title: ''
  type: Login
  url: https://console.chaiverse.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.chai-research.com/news
- group: operate
  title: ''
  type: Roadmap
  url: https://www.chai-research.com/chai_roadmap_2026.pdf
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chai-research
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chai-research.com/app-eula
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.chai-research.com/
- group: operate
  title: ''
  type: Support
  url: mailto:hello@chai-research.com
- group: build
  href: https://artifacts.apis.io/chai-research/packages/chai-research-packages.yml
  title: ''
  type: Packages
  url: packages/chai-research-packages.yml
- group: agent
  href: https://artifacts.apis.io/chai-research/llms/chai-research-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chai-research-llms.txt
- group: design
  href: https://artifacts.apis.io/chai-research/lifecycle/chai-research-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chai-research-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/chai-research/terms/chai-research-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chai-research-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chai-research/privacy/chai-research-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chai-research-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chai-research/eligibility/chai-research-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chai-research-eligibility.yml
coverage:
  checked: '2026-08-09'
  detail: The Chat API documentation host docs.chai-research.com no longer resolves in DNS and the documented POST /v1/chat/completions route now returns a bodyless 404, leaving the Chaiverse developer console as the only live developer surface — and every path on console.chaiverse.com, including /openapi.json, answers HTTP 307 to /login, with the developer key issued only through the Chaiverse Discord bot or a HuggingFace OAuth sign-in.
  evidence:
  - status: 307
    url: https://console.chaiverse.com/openapi.json
  - status: 404
    url: https://api.chai-research.com/v1/chat/completions
  - status: 404
    url: https://www.chaiverse.com/.well-known/agent-card.json
  reason: partner-login
  state: gated
created: '2026-08-09'
description: Chai Research Corp. (CHAI) is a Palo Alto consumer AI company building a character-and-story chat platform, where users create and talk to AI characters on iOS, Android and the web. Founded in 2021 by William Beauchamp, the company trains and serves its own conversational language models on an in-house GPU cluster, and runs Chaiverse — a developer platform where outside model builders submit HuggingFace-hosted language models, have them deployed to real Chai App users, and compete on a public leaderboard. A public Chat API (api.chai-research.com) and a chaiverse pip package were previously documented; both have since been withdrawn — see x-coverage.
image: https://www.chai-research.com/images/chai-logo.svg
layout: provider
modified: '2026-08-09'
name: Chai Research
nav: Providers
network: true
overview: 'Chai Research is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, LLM, Conversational AI, and Chatbots.


  Chai Research''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 17.9
      score: 9.0
      weight: 0.15
    base: 16.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.64
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chai-research/chai-research-2026-09-02T145030.png
security:
- kind: domain-security
  name: Chai Research Domain Security
  slug: chai-research-domain-security
  summary_line: TLSv1.3 · DMARC
slug: chai-research
tags:
- Company
- Artificial Intelligence
- LLM
- Conversational AI
- Chatbots
- Consumer Applications
- Machine Learning
- Model Hosting
website: https://www.chai-research.com/
---
