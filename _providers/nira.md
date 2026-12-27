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
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://nira.com/security/
- group: other
  href: https://artifacts.apis.io/nira/hosts/nira-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nira-hosts.yml
- group: other
  href: https://artifacts.apis.io/nira/vendors/nira-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nira-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nira.com/terms-of-service/
- group: auth
  title: ''
  type: Security
  url: https://nira.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nira.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://nira.com/blog/
- group: auth
  href: https://artifacts.apis.io/nira/security/nira-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nira-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nira/security/nira-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nira-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nira/security/nira-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nira-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nira.com
- group: commercial
  href: https://artifacts.apis.io/nira/terms/nira-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nira-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nira/privacy/nira-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nira-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nira/compliance/nira-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nira-compliance.yml
- group: other
  href: https://artifacts.apis.io/nira/eligibility/nira-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nira-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nira/ai-preferences/nira-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nira-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nira/data-license/nira-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nira-data-license.yml
coverage:
  checked: '2026-10-24'
  detail: Developer portal pages are rendered via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://developer.nira.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-24'
description: Nira provides data access governance for Google Drive and Microsoft 365, monitoring file sharing activity and managing permissions to protect sensitive cloud data. The platform offers real‑time alerts, admin controls, and compliance reporting for enterprises.
image: https://nira.com/wp-content/uploads/2023/03/nira-blog-image.png
layout: provider
modified: '2026-10-24'
name: Nira
nav: Providers
network: true
overview: 'Nira is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Management, Security, Cloud, and File Sharing.


  Nira''s developer surface includes engineering blog and 16 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 16.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.01
  coverage:
    artifact_dirs: 17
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nira/nira-2026-11-03T140230.png
security:
- kind: domain-security
  name: Nira Domain Security
  slug: nira-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nira Vulnerability Disclosure
  slug: nira-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Nira Trust Center
  slug: nira-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: nira
tags:
- Company
- Data Management
- Security
- Cloud
- File Sharing
- Access Control
website: https://nira.com
---
