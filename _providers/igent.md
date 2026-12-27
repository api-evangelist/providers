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
  href: https://artifacts.apis.io/igent/security/igent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/igent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://igent.ai
- group: start
  title: ''
  type: Portal
  url: https://docs.igent.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.igent.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.igent.ai/getting-started/quick-start
- group: company
  title: ''
  type: Blog
  url: https://igent.ai/insights
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.igent.ai/reference/billing
- group: start
  title: ''
  type: SignUp
  url: https://igent.ai/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://igent.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://igent.ai/privacy
- group: agent
  href: https://artifacts.apis.io/igent/llms/igent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/igent-llms.txt
- group: commercial
  href: https://artifacts.apis.io/igent/terms/igent-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/igent-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/igent/privacy/igent-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/igent-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/igent/eligibility/igent-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/igent-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/igent/ai-preferences/igent-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/igent-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/igent/data-license/igent-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/igent-data-license.yml
created: '2026-07-17'
description: iGent AI is a UK-based artificial intelligence company (Altrincham, Cheshire) building Maestro, an autonomous AI software-engineering agent. Maestro pairs adaptive autonomy with an ensemble of frontier AI models to plan, generate, test, and refine code across large multi-file codebases inside secure cloud sandboxes, letting developers start from scratch, upload existing code, or clone a repository. Founded by Sean Ward (CEO) and Martin Szummer (CTO), iGent AI is backed by HV Capital, XTX Markets Ventures, Twinpath VC, 10x Founders, and Dhyan VC. The product publishes developer documentation, a quick-start guide, integrations, skills, and a credits-based billing model. iGent was surfaced as a portfolio company of HV Capital and enriched into the API Evangelist network; it does not currently publish a first-party public REST API.
image: https://igent.ai/favicon.svg
layout: provider
modified: '2026-07-19'
name: iGent
nav: Providers
network: true
overview: 'iGent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Enterprise Software, Artificial Intelligence, Software Development, and Coding Agents.


  iGent''s developer surface includes developer portal, documentation, getting-started guide, engineering blog, pricing, signup flow, and 10 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 22.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.2
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 21.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/igent/igent-2026-07-25T222048.png
security:
- kind: domain-security
  name: iGent Domain Security
  slug: igent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: igent
tags:
- Company
- Ai Enterprise Software
- Artificial Intelligence
- Software Development
- Coding Agents
- Developer Tools
- AI Agents
- Automation
- LLM
- Cloud Sandbox
website: https://igent.ai
---
