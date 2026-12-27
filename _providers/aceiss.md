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
- group: auth
  href: https://artifacts.apis.io/aceiss/security/aceiss-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aceiss-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aceiss.com
- group: start
  title: ''
  type: SignUp
  url: https://github.com/marketplace/aceiss-for-github
- group: commercial
  title: ''
  type: Pricing
  url: https://github.com/marketplace/aceiss-for-github#pricing-and-setup
- group: operate
  title: ''
  type: Support
  url: https://www.aceiss.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aceiss-app-public.s3.us-east-1.amazonaws.com/assets/documents/AFG/Aceiss+-+Privacy+Policy+-+2025.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aceiss-app-public.s3.us-east-1.amazonaws.com/assets/documents/AFG/Aceiss+Platform+-+Master+Terms+of+Use+-+2025.pdf
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aceiss
- group: commercial
  href: https://artifacts.apis.io/aceiss/terms/aceiss-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aceiss-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aceiss/privacy/aceiss-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aceiss-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aceiss/eligibility/aceiss-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aceiss-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aceiss/data-license/aceiss-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aceiss-data-license.yml
created: '2026-07-17'
description: Aceiss is a security monitoring and access-visibility platform that gives CISOs and risk managers continuous insight into who has access to their GitHub organizations and repositories. It monitors user access across repositories, detects unauthorized or anomalous activity in real time, and produces governance and compliance reporting mapped to frameworks such as NIST, CIS, HIPAA, ISO 27001, CSA STAR, HITRUST, and SOC 2. Aceiss installs from the GitHub Marketplace as a read-only app requiring admin privileges and exposes an API for integrating its real-time access data into existing systems, with spreadsheet and PDF export. The company is backed by Canaan Partners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aceiss.png
layout: provider
modified: '2026-07-17'
name: Aceiss
nav: Providers
network: true
overview: 'Aceiss is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Identity and Access Management, Access Control, and Governance.


  Aceiss'' developer surface includes signup flow, pricing, support, and 9 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 16.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.17
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aceiss/aceiss-2026-07-25T181449.png
security:
- kind: domain-security
  name: Aceiss Domain Security
  slug: aceiss-domain-security
  summary_line: TLSv1.3
slug: aceiss
tags:
- Company
- Security
- Identity and Access Management
- Access Control
- Governance
- Compliance
- Monitoring
- GitHub
- Insider Threat
- Zero Trust
website: https://www.aceiss.com
---
