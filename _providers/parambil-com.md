---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Parambil's API provides programmatic access to its AI-powered medical record review platform.
  name: Parambil API
  slug: parambil-api
artifact_total: 5
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.parambil.com/security
- group: agent
  href: https://artifacts.apis.io/parambil-com/well-known/parambil-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parambil-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/parambil-com/hosts/parambil-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parambil-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/parambil-com/vendors/parambil-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parambil-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.parambil.com/legal/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://www.parambil.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.parambil.com/legal/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.parambil.com/
- group: auth
  href: https://artifacts.apis.io/parambil-com/security/parambil-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/parambil-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/parambil-com/security/parambil-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parambil-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parambil.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.parambil.com/resources
- group: commercial
  href: https://artifacts.apis.io/parambil-com/terms/parambil-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/parambil-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/parambil-com/privacy/parambil-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/parambil-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/parambil-com/compliance/parambil-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/parambil-com-compliance.yml
- group: other
  href: https://artifacts.apis.io/parambil-com/eligibility/parambil-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/parambil-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/parambil-com/ai-preferences/parambil-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/parambil-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/parambil-com/data-license/parambil-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/parambil-com-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: Developer portal at https://dev.parambil.com/ redirects to a login page, preventing access to API reference without a customer account.
  evidence:
  - status: 200
    url: https://dev.parambil.com/
  reason: customer-only-docs
  state: gated
created: '2026-10-29'
description: Parambil provides AI-powered medical record review software that accelerates and improves accuracy in mass tort and complex litigation workflows. The platform generates comprehensive chronologies, case validations, and analytic insights, reviewing over 5 million records with 44% higher data correctness and 95% faster processing than traditional methods. Trusted by plaintiff and defense firms, Parambil’s solution helps legal teams streamline evidence analysis and reduce costs.
image: https://cdn.prod.website-files.com/6866833531fb0fe0a1a34dd7/688556b580fdbf02fafb2143_Parambil%20-%20Opengaph.jpg
layout: provider
modified: '2026-10-29'
name: Parambil
nav: Providers
network: true
overview: 'Parambil is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Healthcare, Litigation, Medical Records, and Software-as-a-Service.


  Parambil''s developer surface includes documentation and 17 more developer resources.'
random_paper: 4
rate_limits:
- limit_count: 0
  name: Parambil Rate Limits
  slug: parambil-com-rate-limits
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 12.1
      score: 20.1
      weight: 0.15
    base: 20.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.65
  coverage:
    artifact_dirs: 25
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/parambil-com/parambil-com-2026-11-03T140934.png
security:
- kind: authentication
  name: Parambil Authentication
  slug: parambil-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Parambil Domain Security
  slug: parambil-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Parambil Trust Center
  slug: parambil-com-trust-center
  summary_line: SOC 2, HIPAA
slug: parambil-com
tags:
- Artificial Intelligence
- Healthcare
- Litigation
- Medical Records
- Software-as-a-Service
website: https://parambil.com/
---
