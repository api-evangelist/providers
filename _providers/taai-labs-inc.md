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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/taai-labs-inc/security/taai-labs-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taai-labs-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sparkle.security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sparkle.security/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sparkle.security/privacy
- group: start
  title: Book a demo / early access
  type: SignUp
  url: https://sparkle.security/book-meet
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sparkle-security
- group: commercial
  href: https://artifacts.apis.io/taai-labs-inc/terms/taai-labs-inc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/taai-labs-inc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/taai-labs-inc/privacy/taai-labs-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/taai-labs-inc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/taai-labs-inc/eligibility/taai-labs-inc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/taai-labs-inc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/taai-labs-inc/ai-preferences/taai-labs-inc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/taai-labs-inc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/taai-labs-inc/data-license/taai-labs-inc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/taai-labs-inc-data-license.yml
created: '2026-07-17'
description: TAAI Labs, Inc operates Sparkle (sparkle.security), an AI-first secure software development lifecycle (SDLC) platform, currently in beta, that aims to prevent vulnerabilities across the entire SDLC by embedding AI-powered security analysis into existing engineering workflows. Sparkle works across five phases — contextualize, design, build, validate, and govern — and deploys "Secure Agents" that surface risks, gather evidence, and track security decisions to give product security, AppSec, platform engineering, and engineering leadership teams audit-ready visibility across the secure SDLC. The company markets outcomes such as increased security-team productivity, reduced AI-generated risk, and full visibility, and is backed by 500 Global. The product is pre-general-availability and publishes no public developer API, SDKs, or documentation as of this profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/taai-labs-inc.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sparkle.security over HTTP.
  name: Sparkle MCP Server
  slug: taai-labs-inc
modified: '2026-07-21'
name: Sparkle
nav: Providers
network: true
overview: 'Sparkle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Application Security, Artificial Intelligence, and Secure SDLC.


  Sparkle''s developer surface includes signup flow and 10 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 13.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.93
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 12.9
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
screenshot: https://apis.io/screenshots/taai-labs-inc/taai-labs-inc-2026-10-11T193123.png
security:
- kind: domain-security
  name: Sparkle Domain Security
  slug: taai-labs-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: taai-labs-inc
tags:
- Company
- Security
- Application Security
- Artificial Intelligence
- Secure SDLC
- DevSecOps
- Agents
- Vulnerability Management
website: https://sparkle.security
---
