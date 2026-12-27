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
api_count: 1
apis:
- description: Cofactor AI does not publish a public developer program or API documentation.
  name: Cofactor AI API
  slug: cofactor-ai-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.cofactorai.com/security-compliance
- group: other
  href: https://artifacts.apis.io/cofactor-ai/hosts/cofactor-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cofactor-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/cofactor-ai/vendors/cofactor-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cofactor-ai-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cofactorai
- group: auth
  href: https://artifacts.apis.io/cofactor-ai/security/cofactor-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cofactor-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cofactor-ai/security/cofactor-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cofactor-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cofactorai.com/
- group: company
  title: ''
  type: Blog
  url: https://www.cofactorai.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cofactorai.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cofactorai.com/legal/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/cofactor-ai/terms/cofactor-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cofactor-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cofactor-ai/privacy/cofactor-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cofactor-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cofactor-ai/compliance/cofactor-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cofactor-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/cofactor-ai/eligibility/cofactor-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cofactor-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cofactor-ai/ai-preferences/cofactor-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cofactor-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cofactor-ai/data-license/cofactor-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cofactor-ai-data-license.yml
coverage:
  checked: '2026-10-09'
  detail: Documentation page https://www.cofactorai.com/docs returns 404, indicating no public API docs.
  evidence:
  - status: 404
    url: https://www.cofactorai.com/docs
  reason: no-developer-program
  state: none
created: '2026-10-09'
description: Cofactor AI provides AI‑driven solutions for healthcare providers, enabling smarter clinical workflows, predictive analytics, and automated documentation. Their platform integrates with electronic health record systems to improve patient outcomes and operational efficiency across hospitals and clinics.
layout: provider
modified: '2026-10-09'
name: Cofactor AI
nav: Providers
network: true
overview: 'Cofactor AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Platform, and Analytics.


  Cofactor AI''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 12.1
      score: 12.5
      weight: 0.15
    base: 16.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.28
  coverage:
    artifact_dirs: 14
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 4.8
  previous_composite: 16.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cofactor-ai/cofactor-ai-2026-11-03T124740.png
security:
- kind: domain-security
  name: Cofactor AI Domain Security
  slug: cofactor-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Cofactor AI Trust Center
  slug: cofactor-ai-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: cofactor-ai
tags:
- Company
- Healthcare
- Artificial Intelligence
- Platform
- Analytics
website: https://www.cofactorai.com/
---
