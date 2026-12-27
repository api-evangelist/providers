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
  url: https://www.wonderschool.com
- group: company
  title: ''
  type: Blog
  url: https://www.wonderschool.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.wonderschool.com/corp/provider-support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wonderschool.com/corp/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wonderschool.com/corp/terms
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.wonderschool.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.wonderschool.com/corp/wonderschool-trust-center
- group: auth
  href: https://artifacts.apis.io/wonderschool/security/wonderschool-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wonderschool-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/wonderschool/llms/wonderschool-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wonderschool-llms.txt
- group: commercial
  href: https://artifacts.apis.io/wonderschool/terms/wonderschool-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wonderschool-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wonderschool/privacy/wonderschool-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wonderschool-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wonderschool/compliance/wonderschool-compliance.yml
  title: ''
  type: Attestations
  url: compliance/wonderschool-compliance.yml
- group: other
  href: https://artifacts.apis.io/wonderschool/eligibility/wonderschool-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wonderschool-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wonderschool/ai-preferences/wonderschool-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wonderschool-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wonderschool/data-license/wonderschool-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wonderschool-data-license.yml
created: '2026-07-17'
description: Wonderschool is a child care platform that connects families with licensed care and equips providers with software and services to start, operate, and grow their child care programs. It also serves government agencies with licensing, subsidy management, enrollment coordination, and statewide substitute-teacher pools, and offers employers child care benefit programs. Backed by a16z and Uncork Capital, Wonderschool operates as a B2B/B2G SaaS business; it publishes a Vanta-hosted trust center (SOC 2 Type II, NIST CSF) but no public developer API, SDKs, or webhooks were found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wonderschool.png
layout: provider
modified: '2026-07-21'
name: Wonderschool
nav: Providers
network: true
overview: 'Wonderschool is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Childcare, Early Childhood Education, Daycare, and Preschool.


  Wonderschool''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 18.4
      score: 15.4
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.27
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wonderschool/wonderschool-2026-09-02T170915.png
security:
- kind: domain-security
  name: Wonderschool Domain Security
  slug: wonderschool-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Wonderschool Trust Center
  slug: wonderschool-trust-center
  summary_line: SOC 2 Type II
slug: wonderschool
tags:
- Company
- Childcare
- Early Childhood Education
- Daycare
- Preschool
- Education
- Government
- Employer Benefits
website: https://www.wonderschool.com
---
