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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://valeriehealth.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://valeriehealth.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://valeriehealth.com/terms
- group: auth
  href: https://artifacts.apis.io/valerie-health/security/valerie-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/valerie-health-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.valeriehealth.com/
- group: auth
  href: https://artifacts.apis.io/valerie-health/security/valerie-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valerie-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/valerie-health/llms/valerie-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/valerie-health-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Valerie-Health
- group: operate
  title: ''
  type: Support
  url: mailto:support@valeriehealth.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/valerie-health/
- group: company
  title: ''
  type: Careers
  url: https://valeriehealth.com/company/careers
- group: commercial
  href: https://artifacts.apis.io/valerie-health/terms/valerie-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/valerie-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/valerie-health/privacy/valerie-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/valerie-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/valerie-health/compliance/valerie-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/valerie-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/valerie-health/eligibility/valerie-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/valerie-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/valerie-health/ai-preferences/valerie-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/valerie-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/valerie-health/data-license/valerie-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/valerie-health-data-license.yml
created: '2026-07-17'
description: Valerie Health is an AI-powered front office platform for independent healthcare provider groups, automating referral management, fax and document classification and data extraction, appointment scheduling, and growth analytics on top of existing EMR and practice management systems. Founded by Pete Shalek and Nitin Joshi and backed by General Catalyst and Redpoint Ventures with a $30M Series A, the company operates as a HIPAA Business Associate for its provider customers and publishes a Vanta-hosted trust center, but does not currently publish a developer portal or public API documentation.
image: https://framerusercontent.com/images/iZLx1jvlToZnH1ZDa8fgaiKIEE.png
layout: provider
modified: '2026-07-21'
name: Valerie Health
nav: Providers
network: true
overview: 'Valerie Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Referral Management, and Scheduling.


  Valerie Health''s developer surface includes support and 16 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 15.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.04
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 15.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/valerie-health/valerie-health-2026-09-02T165317.png
security:
- kind: domain-security
  name: Valerie Health Domain Security
  slug: valerie-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Valerie Health Trust Center
  slug: valerie-health-trust-center
  summary_line: trust center published
slug: valerie-health
tags:
- Company
- Healthcare
- Artificial Intelligence
- Referral Management
- Scheduling
- Document Automation
- Analytics
website: https://valeriehealth.com/
---
