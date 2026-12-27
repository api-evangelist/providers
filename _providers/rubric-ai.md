---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/rubric-ai/security/rubric-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rubric-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rubriclabs.com
- group: company
  title: ''
  type: Blog
  url: https://rubriclabs.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RubricLab
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rubriclabs.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/RubricLabs
- group: company
  title: ''
  type: Twitter
  url: https://x.com/RubricLabs
- group: other
  href: https://artifacts.apis.io/rubric-ai/privacy/rubric-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rubric-ai-privacy-policy.yml
created: '2026-07-17'
description: Rubric Labs is an applied AI lab based in Canada that helps companies build and ship intelligent, agent-powered applications. Rather than selling a public API product, Rubric Labs operates as an engineering partner and maintains open-source tooling for AI-first development, including create-rubric-app (a full-stack AI project scaffold inspired by create-next-app), maige (open-source infrastructure for running natural-language workflows on your codebase), and tokenmaxx (a local proxy that aggregates LLM token usage across Codex and Claude Code accounts). The team partners with companies such as Cal.com and Trigger.dev, works with Neon, Vercel, and LangChain, and publishes engineering writing on its blog. As of this profile there is no self-service developer API, hosted API reference, SDK, or pricing surface to score — this is a services and open-source lab, not an API provider.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rubric-ai.png
layout: provider
modified: '2026-07-21'
name: Rubric Labs
nav: Providers
network: true
overview: 'Rubric Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Applied AI, and Developer Tools.


  Rubric Labs'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 15.1
      score: 7.6
      weight: 0.15
    base: 9.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.06
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rubric-ai/rubric-ai-2026-09-02T154156.png
security:
- kind: domain-security
  name: Rubric Labs Domain Security
  slug: rubric-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rubric-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Applied AI
- Developer Tools
- Open Source
- Consulting
- LLM
website: https://rubriclabs.com
---
