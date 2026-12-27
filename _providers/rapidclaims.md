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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.rapidclaims.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.rapidclaims.ai/blogs
- group: start
  title: ''
  type: SignUp
  url: https://www.rapidclaims.ai/request-demo
- group: start
  title: ''
  type: Login
  url: https://coding.rapidclaims.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rapidclaims.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rapidclaims.ai/legal/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.rapidclaims.ai/
- group: auth
  href: https://artifacts.apis.io/rapidclaims/security/rapidclaims-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rapidclaims-domain-security.yml
- group: design
  href: https://artifacts.apis.io/rapidclaims/conformance/rapidclaims-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rapidclaims-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rapidclaims/well-known/rapidclaims-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rapidclaims-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/rapidclaims/terms/rapidclaims-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rapidclaims-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rapidclaims/privacy/rapidclaims-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rapidclaims-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rapidclaims/compliance/rapidclaims-compliance.yml
  title: ''
  type: Attestations
  url: compliance/rapidclaims-compliance.yml
- group: other
  href: https://artifacts.apis.io/rapidclaims/eligibility/rapidclaims-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rapidclaims-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rapidclaims/ai-preferences/rapidclaims-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rapidclaims-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rapidclaims/data-license/rapidclaims-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rapidclaims-data-license.yml
created: '2026-07-17'
description: RapidClaims is a healthcare revenue-cycle-management (RCM) company building autonomous AI agents for medical coding and claims. Its platform automates medical coding (RapidCode), value-based-care coding and risk adjustment (RapidVBC), denial management and revenue recovery (RapidRecovery), and a unified revenue cycle platform (RapidRCM) for FQHCs, community health centers, ACOs, physician groups, ambulatory surgery centers, hospitals, and management services organizations. The company emphasizes a healthcare-grade security and compliance posture (HIPAA, HITRUST, SOC 2 Type II, 256-bit encryption). RapidClaims is backed by Accel and was added to the API Evangelist network as a company profile; it publishes no public developer API, SDK, or developer portal at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rapidclaims.png
layout: provider
modified: '2026-07-20'
name: RapidClaims
nav: Providers
network: true
overview: 'RapidClaims is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automation, Healthcare, Revenue Cycle Management, and Medical Coding.


  RapidClaims'' developer surface includes engineering blog, signup flow, and 14 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 18.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.7
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 18.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rapidclaims/rapidclaims-2026-09-02T152852.png
security:
- kind: domain-security
  name: RapidClaims Domain Security
  slug: rapidclaims-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rapidclaims
tags:
- Company
- Automation
- Healthcare
- Revenue Cycle Management
- Medical Coding
- Artificial Intelligence
- Claims
- Compliance
website: https://www.rapidclaims.ai/
---
