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
  href: https://artifacts.apis.io/generally-intelligent/security/generally-intelligent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/generally-intelligent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://generallyintelligent.com/
- group: company
  title: ''
  type: About
  url: https://imbue.com/about
- group: company
  title: ''
  type: Blog
  url: https://imbue.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/imbue-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imbue.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imbue.com/privacy
- group: company
  title: ''
  type: Careers
  url: https://imbue.com/careers
- group: commercial
  href: https://artifacts.apis.io/generally-intelligent/terms/generally-intelligent-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/generally-intelligent-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/generally-intelligent/privacy/generally-intelligent-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/generally-intelligent-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/generally-intelligent/eligibility/generally-intelligent-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/generally-intelligent-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/generally-intelligent/ai-preferences/generally-intelligent-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/generally-intelligent-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/generally-intelligent/data-license/generally-intelligent-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/generally-intelligent-data-license.yml
coverage:
  checked: '2026-09-17'
  detail: Generally Intelligent no longer exists as a brand — it renamed to Imbue in 2023 and generallyintelligent.com 301s every path to imbue.com, where contract discovery (/openapi.json, /graphql, /mcp, /llms.txt, every /.well-known/* document, agent cards) returns real 404s; the company is profiled under its current name at all/imbue, which also records no public developer API.
  evidence:
  - status: 301
    url: https://generallyintelligent.com/
  - status: 404
    url: https://imbue.com/openapi.json
  - status: 404
    url: https://imbue.com/.well-known/agent-card.json
  - status: 302
    url: https://docs.imbue.com/
  reason: defunct
  state: none
created: '2026-09-17'
description: 'Generally Intelligent is the former name of Imbue, the San Francisco AI research lab founded in 2021 by Kanjun Qiu and Josh Albrecht to build agentic reasoning models and the tooling around them. The company rebranded to Imbue in 2023; its original domain generallyintelligent.com now redirects permanently to imbue.com, and every product, research release and open-source repository that began under the Generally Intelligent name (the Avalon RL benchmark, CARBS hyperparameter tuning, jupyter_ascending) is published today under the Imbue brand and the github.com/imbue-ai organization. Neither name has ever shipped a public, credentialed developer API: there is no OpenAPI, GraphQL, MCP, A2A agent card or llms.txt on any host the company controls, and integration happens through open-source repositories, model artifacts on Hugging Face and research releases. The living profile for this company is all/imbue.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/imbue.png
layout: provider
modified: '2026-09-17'
name: Generally Intelligent
nav: Providers
network: true
overview: 'Generally Intelligent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Research, Foundation Models, and Agents.


  Generally Intelligent''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 17.9
      score: 7.9
      weight: 0.15
    base: 12.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.78
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/generally-intelligent/generally-intelligent-2026-10-11T104747.png
security:
- kind: domain-security
  name: Generally Intelligent Domain Security
  slug: generally-intelligent-domain-security
  summary_line: TLSv1.3 · HSTS
slug: generally-intelligent
tags:
- Company
- Artificial Intelligence
- Research
- Foundation Models
- Agents
- Reasoning
- Reinforcement Learning
- Open Source
website: https://generallyintelligent.com/
---
