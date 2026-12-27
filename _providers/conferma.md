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
    mcp_server: documented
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
  score: 3.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/conferma/llms/conferma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/conferma-llms.txt
- group: other
  href: https://artifacts.apis.io/conferma/hosts/conferma-hosts.yml
  title: ''
  type: Hosts
  url: hosts/conferma-hosts.yml
- group: other
  href: https://artifacts.apis.io/conferma/vendors/conferma-vendors.yml
  title: ''
  type: Vendors
  url: vendors/conferma-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.conferma.com/Terms.aspx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.conferma.com/Privacy.aspx
- group: auth
  href: https://artifacts.apis.io/conferma/security/conferma-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/conferma-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/conferma/security/conferma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conferma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.conferma.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.conferma.com/platform/api/
- group: operate
  title: ''
  type: Support
  url: https://help.conferma.com/hc/en-us
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.conferma.com/solutions/developer-integration/
- group: commercial
  href: https://artifacts.apis.io/conferma/terms/conferma-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/conferma-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/conferma/privacy/conferma-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conferma-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/conferma/compliance/conferma-compliance.yml
  title: ''
  type: Attestations
  url: compliance/conferma-compliance.yml
- group: other
  href: https://artifacts.apis.io/conferma/eligibility/conferma-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/conferma-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/conferma/data-license/conferma-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/conferma-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: API documentation page renders via JavaScript with no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://www.conferma.com/platform/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-26'
description: Conferma provides virtual payment solutions for businesses, enabling streamlined, secure, and automated corporate payments across travel, hotels, and supplier ecosystems. Their platform offers APIs for payment processing, virtual card issuance, expense data reporting, and integration tools that help companies simplify global business spend and improve financial visibility.
layout: provider
modified: '2026-10-26'
name: Conferma
nav: Providers
network: true
overview: 'Conferma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Virtual Card, Fintech, and B2B.


  Conferma''s developer surface includes documentation, support, and 14 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 19.5
      score: 14.1
      weight: 0.15
    base: 16.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.17
  coverage:
    artifact_dirs: 14
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 16.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/conferma/conferma-2026-11-03T125050.png
security:
- kind: domain-security
  name: Conferma Domain Security
  slug: conferma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Conferma Trust Center
  slug: conferma-trust-center
  summary_line: trust center published
slug: conferma
tags:
- Company
- Payments
- Virtual Card
- Fintech
- B2B
website: https://www.conferma.com/
---
