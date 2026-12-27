---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/signifyapp/plans/signifyapp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signifyapp-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://signifyapp.com/en/security
- group: agent
  href: https://artifacts.apis.io/signifyapp/llms/signifyapp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signifyapp-llms.txt
- group: other
  href: https://artifacts.apis.io/signifyapp/hosts/signifyapp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signifyapp-hosts.yml
- group: other
  href: https://artifacts.apis.io/signifyapp/vendors/signifyapp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signifyapp-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://signifyapp.com/en/security
- group: auth
  href: https://artifacts.apis.io/signifyapp/security/signifyapp-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/signifyapp-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/signifyapp/security/signifyapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signifyapp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signifyapp.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.signifyapp.com/api-documentation
- group: docs
  title: ''
  type: Documentation
  url: https://portal.signifyapp.com/api-documentation/docs/overview
- group: company
  title: ''
  type: Blog
  url: https://signifyapp.com/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://signifyapp.com/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signifyapp.com/en/policies/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signifyapp.com/en/policies/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://support.signifyapp.com/hc/en
- group: commercial
  href: https://artifacts.apis.io/signifyapp/terms/signifyapp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/signifyapp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/signifyapp/privacy/signifyapp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/signifyapp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/signifyapp/compliance/signifyapp-compliance.yml
  title: ''
  type: Attestations
  url: compliance/signifyapp-compliance.yml
- group: other
  href: https://artifacts.apis.io/signifyapp/eligibility/signifyapp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/signifyapp-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/signifyapp/data-license/signifyapp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/signifyapp-data-license.yml
created: '2026-10-21'
description: Signify provides a comprehensive contract management platform that digitizes the entire workflow for sales, procurement, HR, finance, and front office operations. Users can create, manage, and store legally binding electronic contracts, automate approvals, and integrate with existing enterprise systems. The solution emphasizes security, compliance, and a seamless user experience across web and mobile, supporting digital signatures, document storage, and analytics to streamline business processes.
image: https://cdn.signifyapp.com/all_your_agreements_managed_in_one_place_9eef9c50ac.png
layout: provider
modified: '2026-10-21'
name: Signify
nav: Providers
network: true
overview: 'Signify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Contract Management, Digital Signature, Enterprise Software, and Software-as-a-Service.


  Signify''s developer surface includes documentation, engineering blog, pricing, support, and 17 more developer resources.'
plans:
- name: Signify Plans Pricing
  plan_count: 4
  slug: signifyapp-plans-pricing
random_paper: 2
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 28.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.95
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 28.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/signifyapp/signifyapp-2026-11-03T143204.png
security:
- kind: domain-security
  name: Signify Domain Security
  slug: signifyapp-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Signify Trust Center
  slug: signifyapp-trust-center
  summary_line: ISO 27001, ISO 27018, GDPR
slug: signifyapp
tags:
- Company
- Contract Management
- Digital Signature
- Enterprise Software
- Software-as-a-Service
website: https://signifyapp.com/
---
