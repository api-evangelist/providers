---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/outset/plans/outset-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/outset-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://outset.ai
- group: company
  title: ''
  type: Blog
  url: https://outset.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://outset.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://outset.ai/login
- group: operate
  title: ''
  type: Support
  url: https://outset.ai/resources/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://outset.ai/resources/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://outset.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://outset.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/outset/security/outset-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/outset-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://outset.ai/platform/security
- group: auth
  href: https://artifacts.apis.io/outset/security/outset-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outset-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/outset/terms/outset-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/outset-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/outset/privacy/outset-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/outset-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/outset/compliance/outset-compliance.yml
  title: ''
  type: Attestations
  url: compliance/outset-compliance.yml
- group: other
  href: https://artifacts.apis.io/outset/eligibility/outset-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/outset-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/outset/ai-preferences/outset-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/outset-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/outset/data-license/outset-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/outset-data-license.yml
created: '2026-07-17'
description: Outset is an AI-powered qualitative research platform, operated by Parnassus Labs, Inc., that lets enterprise research and product teams run large-scale AI-moderated interviews across video, voice, and text in 85+ countries and many languages. Its AI moderators conduct conversational interviews, an AI-driven synthesis layer produces summaries, themes, quotes, and highlight reels, and a Visual Intelligence suite analyzes visual cues during sessions. The platform includes participant recruitment against a large panel plus an AI fraud-detection agent. Customers include Microsoft, HubSpot, Nestle, Glassdoor, Coinbase, and Indeed. Outset publishes SOC 2 Type II, ISO 42001, HIPAA, and GDPR compliance posture but exposes no public developer API, documentation, or developer portal at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/outset.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.outset.ai over HTTP.
  name: Outset MCP Server
  slug: outset
modified: '2026-07-20'
name: Outset
nav: Providers
network: true
overview: 'Outset is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Research, User Research, Qualitative Research, and Artificial Intelligence.


  Outset''s developer surface includes engineering blog, pricing, support, and 15 more developer resources.'
plans:
- name: Outset Plans Pricing
  plan_count: 1
  slug: outset-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 22.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.43
  coverage:
    artifact_dirs: 14
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 22.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/outset/outset-2026-08-07T191110.png
security:
- kind: domain-security
  name: Outset Domain Security
  slug: outset-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Outset Trust Center
  slug: outset-trust-center
  summary_line: SOC 2 Type II, ISO 42001, HIPAA, GDPR
slug: outset
tags:
- Company
- Research
- User Research
- Qualitative Research
- Artificial Intelligence
- Interviews
- Market Research
- Product Research
- Software-as-a-Service
website: https://outset.ai
---
