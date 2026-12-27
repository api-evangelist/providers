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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://terra.security
- group: company
  title: ''
  type: Blog
  url: https://terra.security/blog
- group: operate
  title: ''
  type: Support
  url: https://terra.security/contact
- group: start
  title: ''
  type: Login
  url: https://app.terra.security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://terra.security/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://terra.security/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/terra-security
- group: auth
  href: https://artifacts.apis.io/terra/security/terra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terra-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/terra/llms/terra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/terra-llms.txt
- group: commercial
  href: https://artifacts.apis.io/terra/terms/terra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/terra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/terra/privacy/terra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/terra-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/terra/eligibility/terra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/terra-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/terra/ai-preferences/terra-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/terra-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/terra/data-license/terra-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/terra-data-license.yml
created: '2026-07-17'
description: Terra Security operates an agentic-AI-powered continuous offensive security (penetration testing) platform. Founded in 2024 and based in Tel Aviv, Terra runs a swarm of AI agents with a human-on-the-loop workflow that continuously validates every attack surface — web and internal applications, external and internal networks, and AI systems such as LLMs, copilots, MCP servers, and autonomous agents (AI red teaming). The platform compresses multi-week legacy pentests into hours, produces verified (low-noise) findings, and generates audit-ready evidence for SOC 2, ISO 27001, and HIPAA programs. Terra raised a $30M Series A led by Felicis in 2025. Terra publishes no public developer API; this profile captures the company's public web surface and security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/terra.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.terra.security over HTTP.
  name: Terra MCP Server
  slug: terra
modified: '2026-07-21'
name: Terra
nav: Providers
network: true
overview: 'Terra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Penetration Testing, and Offensive Security.


  Terra''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 16.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.61
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 15.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/terra/terra-2026-09-02T163140.png
security:
- kind: domain-security
  name: Terra Domain Security
  slug: terra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: terra
tags:
- Company
- Security
- Cybersecurity
- Penetration Testing
- Offensive Security
- Red Teaming
- Artificial Intelligence
- AI Agents
website: https://terra.security
---
