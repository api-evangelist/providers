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
  type: BlogRSS
  url: https://www.cleardata.com/feed/
- group: auth
  href: https://artifacts.apis.io/cleardata/security/cleardata-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cleardata-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.cleardata.com/security/
- group: auth
  href: https://artifacts.apis.io/cleardata/security/cleardata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleardata-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cleardata/llms/cleardata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cleardata-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.cleardata.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.cleardata.com/cleardata-contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cleardata.com/legal/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cleardata.com/legal/acceptable-use-policy/
- group: company
  title: ''
  type: Website
  url: https://cleardata.com
- group: commercial
  href: https://artifacts.apis.io/cleardata/terms/cleardata-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cleardata-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cleardata/privacy/cleardata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cleardata-privacy-policy.yml
created: '2026-07-17'
description: ClearDATA is healthcare's dedicated cloud security, compliance, and operations partner, helping providers, payers, health-tech software companies, medical device makers, and life sciences organizations build and run on AWS, Microsoft Azure, and Google Cloud in a HIPAA- and HITRUST-aligned way. Its offering spans Cloud Security Posture Management (CSPM) with 300+ healthcare-specific safeguards, Managed Detection & Response (MDR), automated Cloud Compliance, and Cloud Operations, delivered through the CyberHealth platform and managed/professional services. ClearDATA is an AWS Level 1 MSSP and Microsoft Gold Partner, and maps controls to HIPAA, HITRUST, SOC 2, NIST, ISO, PCI, and GDPR. ClearDATA is backed by Norwest Venture Partners. This profile is maintained in the API Evangelist network; ClearDATA does not publish a public developer API or portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cleardata.png
layout: provider
modified: '2026-10-06'
name: Cleardata
nav: Providers
network: true
overview: 'Cleardata is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Cloud Security, Compliance, and HIPAA.


  Cleardata''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.65
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cleardata/cleardata-2026-07-25T205539.png
security:
- kind: domain-security
  name: Cleardata Domain Security
  slug: cleardata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cleardata Trust Center
  slug: cleardata-trust-center
  summary_line: HIPAA, HITRUST, SOC 2, GDPR, NIST, ISO, PCI, ITIL
slug: cleardata
tags:
- Company
- Healthcare
- Cloud Security
- Compliance
- HIPAA
- HITRUST
- Managed Service
- Cybersecurity
- Cloud
website: https://cleardata.com
---
