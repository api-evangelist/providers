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
  url: https://remesh.ai/
- group: operate
  title: ''
  type: Support
  url: https://help.remesh.ai/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.remesh.ai/
- group: company
  title: ''
  type: Blog
  url: https://remesh.ai/resources
- group: start
  title: ''
  type: Login
  url: https://live.remesh.chat/signin
- group: start
  title: ''
  type: SignUp
  url: https://remesh.ai/request-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://remesh.ai/policies/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://live.remesh.chat/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/remesh/security/remesh-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/remesh-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.remesh.ai/
- group: auth
  href: https://artifacts.apis.io/remesh/security/remesh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remesh-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/remesh/terms/remesh-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/remesh-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/remesh/privacy/remesh-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/remesh-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/remesh/eligibility/remesh-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/remesh-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/remesh/ai-preferences/remesh-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/remesh-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/remesh/data-license/remesh-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/remesh-data-license.yml
created: '2026-07-17'
description: Remesh is an AI-powered market research and audience insights platform that runs live, asynchronous, and video conversations with customers or employees at scale, using machine learning to cluster, rank, and surface representative opinions from large groups in real time. Its products span live AI-moderated focus groups, employee listening, and healthcare research, with an embedded research assistant (Remy). Remesh is delivered as a hosted SaaS workspace at live.remesh.chat; it publishes no public developer API, SDKs, or OpenAPI surface as of this profile. This record was surfaced as a portfolio company of General Catalyst and Techstars and enriched with the provider's real published identity, security, and trust artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/remesh.png
layout: provider
modified: '2026-07-21'
name: Remesh
nav: Providers
network: true
overview: 'Remesh is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Market Research, Insights, Artificial Intelligence, and Employee Listening.


  Remesh''s developer surface includes support, engineering blog, signup flow, and 13 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 15.1
      score: 10.9
      weight: 0.15
    base: 15.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.95
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/remesh/remesh-2026-10-11T192423.png
security:
- kind: domain-security
  name: Remesh Domain Security
  slug: remesh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Remesh Trust Center
  slug: remesh-trust-center
  summary_line: SOC 2
slug: remesh
tags:
- Company
- Market Research
- Insights
- Artificial Intelligence
- Employee Listening
- Focus Groups
- Software-as-a-Service
website: https://remesh.ai/
---
