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
  type: BlogRSS
  url: https://carecloud.com/continuum/feed/
- group: company
  title: ''
  type: Website
  url: https://carecloud.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.carecloud.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.carecloud.com/
- group: company
  title: ''
  type: Blog
  url: https://carecloud.com/continuum/
- group: operate
  title: ''
  type: Support
  url: https://carecloud.com/contact-us/
- group: start
  title: ''
  type: SignUp
  url: https://carecloud.com/schedule-demo/
- group: start
  title: ''
  type: Login
  url: https://secure2.talkehr.com/StagingAccount/SecureLogin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carecloud.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://carecloud.com/hipaa-compliant-cloud-storage/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/carecloud/
- group: design
  href: https://artifacts.apis.io/carecloud/conformance/carecloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carecloud-conformance.yml
- group: auth
  href: https://artifacts.apis.io/carecloud/security/carecloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carecloud-domain-security.yml
- group: other
  href: https://artifacts.apis.io/carecloud/privacy/carecloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carecloud-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carecloud/compliance/carecloud-compliance.yml
  title: ''
  type: Attestations
  url: compliance/carecloud-compliance.yml
created: '2026-07-17'
description: 'CareCloud (NASDAQ: CCLD, formerly MTBC) is a cloud-based healthcare technology company serving 45,000+ providers with an integrated platform spanning electronic health records (EHR), practice management, revenue cycle management (RCM), patient experience tools, and AI-driven clinical documentation (cirrusAI). Its Connector product delivers healthcare interoperability with FHIR and C-CDA data exchange across labs, EHRs, immunization registries, and diagnostics. CareCloud is Drummond-certified ONC Health IT and Surescripts-certified, publishes HIPAA compliance content, and operates a developer portal (AWS API Gateway) at developer.carecloud.com. Surfaced as a portfolio company of Norwest Venture Partners and enriched in the API Evangelist network.'
image: https://carecloud.com/wp-content/uploads/2025/03/carecloudlogoBlue-01.svg
layout: provider
modified: '2026-10-06'
name: Carecloud
nav: Providers
network: true
overview: 'Carecloud is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health IT, Electronic Health Records, and Revenue Cycle Management.


  Carecloud''s developer surface includes documentation, engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 12.1
      score: 19.1
      weight: 0.15
    base: 15.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.97
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 17.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carecloud/carecloud-2026-07-25T204530.png
security:
- kind: domain-security
  name: Carecloud Domain Security
  slug: carecloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: carecloud
tags:
- Company
- Healthcare
- Health IT
- Electronic Health Records
- Revenue Cycle Management
- Practice Management
- Interoperability
- FHIR
- Medical Billing
- Telehealth
website: https://carecloud.com
---
