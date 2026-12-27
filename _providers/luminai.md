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
- group: auth
  href: https://artifacts.apis.io/luminai/security/luminai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/luminai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/luminai/security/luminai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luminai-domain-security.yml
- group: company
  title: Luminai Website
  type: Website
  url: https://luminai.com
- group: company
  title: Luminai Blog
  type: Blog
  url: https://luminai.com/blog
- group: auth
  title: Security & Compliance (SOC 2, HIPAA, GDPR)
  type: Compliance
  url: https://luminai.com/security
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://luminai.com/terms
- group: commercial
  href: https://artifacts.apis.io/luminai/terms/luminai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/luminai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/luminai/compliance/luminai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/luminai-compliance.yml
- group: other
  href: https://artifacts.apis.io/luminai/eligibility/luminai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/luminai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/luminai/ai-preferences/luminai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/luminai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/luminai/data-license/luminai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/luminai-data-license.yml
created: '2026-07-17'
description: Luminai is an AI-powered automation platform for health system operations, marketed as "The AI Platform for Health System Operations." It automates complex, high-volume healthcare back-office workflows including referral intake and processing, provider inbox automation, patient registration, orders and referrals, pharmacy renewals, payor contract management, denial appeals, and underpayment recovery. The company reports over 12 million automations driven, an average 5.3x ROI, and a 48-day average time to value, with enterprise-grade security and flexible deployment options (on-premises, VPC, or fully managed). Luminai is SOC 2, HIPAA, and GDPR compliant. It is a venture-backed company in the General Catalyst portfolio. Luminai does not publish a public developer API, API documentation, or developer portal at this time; this profile captures its public identity and security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/luminai.png
layout: provider
modified: '2026-07-20'
name: Luminai
nav: Providers
network: true
overview: 'Luminai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health System Operations, Automation, and Artificial Intelligence.


  Luminai''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 12.1
      score: 10.6
      weight: 0.15
    base: 12.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.3
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/luminai/luminai-2026-07-25T225712.png
security:
- kind: domain-security
  name: Luminai Domain Security
  slug: luminai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Luminai Trust Center
  slug: luminai-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: luminai
tags:
- Company
- Healthcare
- Health System Operations
- Automation
- Artificial Intelligence
- AI Agents
- Workflow Automation
- Revenue Cycle Management
- Business Process Automation
website: https://luminai.com
---
