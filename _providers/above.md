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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/above/security/above-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/above-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.above.security
- group: company
  title: ''
  type: Blog
  url: https://www.above.security/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.above.security/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://www.above.security/integrations
- group: start
  title: ''
  type: Demo
  url: https://www.above.security/get-a-demo
- group: agent
  href: https://artifacts.apis.io/above/llms/above-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/above-llms.txt
- group: other
  href: https://artifacts.apis.io/above/privacy/above-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/above-privacy-policy.yml
created: '2026-07-17'
description: Above (Above Security) is an AI-native insider risk management platform that detects and investigates risky human and AI-agent activity across SaaS, identity, and endpoints. Rather than flagging statistical anomalies, Above focuses on intent-based insider risk — understanding what a person or AI agent was actually trying to do — and assembles investigation-ready narratives from behavioral signal without invasive screen or keystroke content capture. Its platform pairs real-time user guidance with AI investigative agents to catch data exfiltration, credential leaks, shadow and personal AI use, custom GPT risk, and pre-departure flight-risk data theft. Above is the inaugural sponsor of the Forscie Insider Threat Matrix and publishes the Insider Risk Index. The company is backed by Norwest Venture Partners and was added to the API Evangelist network from that portfolio.
image: https://cdn.prod.website-files.com/699df2b55cbab42f73c59aa8/69c521dd7378408187a5d19d_1200%C3%97630.jpg
layout: provider
modified: '2026-07-17'
name: Above
nav: Providers
network: true
overview: 'Above is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Insider Risk, and Insider Threat.


  Above''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.29
  coverage:
    artifact_dirs: 8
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
    operational_transparency: 0.0
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/above/above-2026-07-25T181410.png
security:
- kind: domain-security
  name: Above Domain Security
  slug: above-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: above
tags:
- Company
- Security
- Cybersecurity
- Insider Risk
- Insider Threat
- Data Loss Prevention
- Artificial Intelligence
- AI Agents
- Identity
- SaaS Security
website: https://www.above.security
---
