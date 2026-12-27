---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/archy/plans/archy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/archy-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/archy/security/archy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/archy-domain-security.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.archy.com/
- group: auth
  href: https://artifacts.apis.io/archy/security/archy-trust-center.yml
  title: ''
  type: Trust
  url: security/archy-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.archy.com/cloud-benefits
- group: company
  title: ''
  type: Website
  url: https://www.archy.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.archy.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.archy.com/resources/blog
- group: start
  title: ''
  type: Login
  url: https://portal.archy.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.archy.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.archy.com/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.archy.com/resources/contact
- group: company
  title: ''
  type: About
  url: https://www.archy.com/company/about
- group: agent
  href: https://artifacts.apis.io/archy/llms/archy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/archy-llms.txt
- group: commercial
  href: https://artifacts.apis.io/archy/terms/archy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/archy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/archy/privacy/archy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/archy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/archy/compliance/archy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/archy-compliance.yml
- group: other
  href: https://artifacts.apis.io/archy/eligibility/archy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/archy-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/archy/data-license/archy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/archy-data-license.yml
created: '2026-07-17'
description: Archy is an all-in-one, cloud-based dental practice management platform that consolidates scheduling, clinical charting, imaging, insurance verification, billing, patient communication, online payments, and reporting into a single system, layered with AI agents (Scribe for clinical notes, Revenue for insurance claim posting, Intelligence for analytics, and Verify for real-time insurance verification) that automate routine practice workflows. Founded in 2021 by Jonathan Rat and Benjamin Kolin and backed by TCV, Bessemer Venture Partners, CRV, and Entree Capital, Archy has raised roughly $47M through a 2025 Series B and serves tens of thousands of active users across dental practices. As a handler of protected health information it is HIPAA-compliant, publishes a Vanta-hosted trust center, and ships native iOS and Android apps. Archy exposes no public developer API; this profile is maintained by the API Evangelist network for identity, security, and discoverability coverage.
image: https://cdn.prod.website-files.com/651122b54162cd123e42c9cf/68f97043ef9b5a7b1027cb91_og-graph-25.avif
layout: provider
modified: '2026-07-18'
name: Archy
nav: Providers
network: true
overview: 'Archy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dental, Healthcare, Practice Management, and Dental Software.


  Archy''s developer surface includes pricing, engineering blog, support, and 16 more developer resources.'
plans:
- name: Archy Plans Pricing
  plan_count: 5
  slug: archy-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.41
      facet: regulatory
      mean: 16.6
      score: 13.9
      weight: 0.15
    base: 25.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.84
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 24.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/archy/archy-2026-07-25T201132.png
security:
- kind: domain-security
  name: Archy Domain Security
  slug: archy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Archy Trust Center
  slug: archy-trust-center
  summary_line: HIPAA, ISO 9001, SSAE 18
slug: archy
tags:
- Company
- Dental
- Healthcare
- Practice Management
- Dental Software
- Software-as-a-Service
- Artificial Intelligence
- Payments
- Insurance
website: https://www.archy.com/
---
