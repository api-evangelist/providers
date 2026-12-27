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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.norm.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.norm.ai/resources
- group: auth
  href: https://artifacts.apis.io/norm-ai/security/norm-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/norm-ai-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.norm.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.norm.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.norm.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/norm-ai/security/norm-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/norm-ai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/norm-ai/terms/norm-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/norm-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/norm-ai/privacy/norm-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/norm-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/norm-ai/compliance/norm-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/norm-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/norm-ai/eligibility/norm-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/norm-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/norm-ai/ai-preferences/norm-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/norm-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/norm-ai/data-license/norm-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/norm-ai-data-license.yml
created: '2026-07-17'
description: Norm Ai (legal name Nomos AI, Inc.) is a legal and compliance AI company that embeds law and regulation directly into autonomous AI agents. Its platform spans Norm Law (an AI-native law firm), Norm Technology (domain-expert-built compliance agents), and Supervisory AI (systems that verify agent compliance), automating legal and regulatory workflows for financial institutions and enterprises. Backed by a $120M Series C round, it serves clients managing over $30 trillion in combined assets. No public developer API, documentation, or SDK is currently published; this profile captures the company's security, compliance, and identity surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/norm-ai.png
layout: provider
modified: '2026-07-20'
name: Norm Ai
nav: Providers
network: true
overview: 'Norm Ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Apps, Legal, Compliance, and AI Agents.


  Norm Ai''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 15.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.11
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/norm-ai/norm-ai-2026-08-07T185517.png
security:
- kind: domain-security
  name: Norm Ai Domain Security
  slug: norm-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Norm Ai Trust Center
  slug: norm-ai-trust-center
  summary_line: SOC 2
slug: norm-ai
tags:
- Company
- Ai Apps
- Legal
- Compliance
- AI Agents
- RegTech
- Governance
website: https://www.norm.ai/
---
