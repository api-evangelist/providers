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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/ohalo/security/ohalo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ohalo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ohalo.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ohalo.co/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ohalo-ltd
- group: operate
  title: ''
  type: Support
  url: https://www.ohalo.co/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ohalo.co/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ohalo.co/end-user-license-agreement-eula
- group: commercial
  href: https://artifacts.apis.io/ohalo/terms/ohalo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ohalo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ohalo/privacy/ohalo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ohalo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ohalo/eligibility/ohalo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ohalo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ohalo/data-license/ohalo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ohalo-data-license.yml
created: '2026-07-17'
description: Ohalo is a data governance company whose Data X-Ray platform discovers, classifies, redacts, and governs unstructured data across enterprise file systems, databases, and cloud stores at petabyte scale. Using generative AI for content categorization and extraction, it helps organizations inventory sensitive data, audit access entitlements, automate redaction, and prepare their data estates for AI adoption while meeting regulatory frameworks such as GDPR, HIPAA, and PCI DSS. Ohalo is backed by 500 Global, Anthemis, and Craft Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ohalo.png
layout: provider
modified: '2026-07-20'
name: Ohalo
nav: Providers
network: true
overview: 'Ohalo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Governance, Unstructured Data, Data Discovery, and Data Classification.


  Ohalo''s developer surface includes documentation, support, and 9 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 15.1
      score: 4.1
      weight: 0.15
    base: 9.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.01
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ohalo/ohalo-2026-08-07T190032.png
security:
- kind: domain-security
  name: Ohalo Domain Security
  slug: ohalo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ohalo
tags:
- Company
- Data Governance
- Unstructured Data
- Data Discovery
- Data Classification
- Privacy
- Compliance
- Security
- Artificial Intelligence
website: https://ohalo.co
---
