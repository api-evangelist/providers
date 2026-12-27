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
  type: Website
  url: https://www.veratrak.com
- group: other
  title: ''
  type: Platform
  url: https://www.veratrak.com/platform-/
- group: other
  title: ''
  type: Solutions
  url: https://www.veratrak.com/solutions/
- group: operate
  title: ''
  type: Support
  url: https://www.veratrak.com/contact
- group: start
  title: ''
  type: Login
  url: https://www.veratrak.com/client-login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.veratrak.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.veratrak.com/terms
- group: auth
  title: ''
  type: Compliance
  url: https://www.veratrak.com/data-security-privacy
- group: company
  title: ''
  type: Careers
  url: https://www.veratrak.com/who-we-are/careers-at-veratrak
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/veratrak/
- group: design
  href: https://artifacts.apis.io/veratrak/conformance/veratrak-conformance.yml
  title: ''
  type: Conformance
  url: conformance/veratrak-conformance.yml
- group: auth
  href: https://artifacts.apis.io/veratrak/security/veratrak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veratrak-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/veratrak/well-known/veratrak-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/veratrak-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/veratrak/terms/veratrak-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/veratrak-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/veratrak/privacy/veratrak-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/veratrak-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/veratrak/compliance/veratrak-compliance.yml
  title: ''
  type: Attestations
  url: compliance/veratrak-compliance.yml
- group: other
  href: https://artifacts.apis.io/veratrak/eligibility/veratrak-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/veratrak-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/veratrak/data-license/veratrak-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/veratrak-data-license.yml
created: '2026-07-17'
description: Veratrak is a supply-chain collaboration and visibility platform for the life-sciences and pharmaceutical industry. Its product, The Hub, aggregates external operations data from contract manufacturers (CMOs/CDMOs), third-party logistics providers (3PLs) and suppliers into a single, secure, compliant view covering batch status, inventory positions, production schedules, quality events and shipment tracking across a partner network. The Hub is format- and protocol-agnostic, exchanging data as CSV, XML, EDI or JSON over SFTP, AS2 or API, and offers API extensions that let pharma organisations connect internal systems to external suppliers with minimal IT effort. The platform is ISO 27001:2022 and ISO 9001:2015 certified and GDPR compliant. Veratrak is a Seedcamp portfolio company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/veratrak.png
layout: provider
modified: '2026-07-21'
name: Veratrak
nav: Providers
network: true
overview: 'Veratrak is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceuticals, Life Sciences, Supply Chain, and Supply Chain Visibility.


  Veratrak''s developer surface includes support and 17 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 12.1
      score: 14.3
      weight: 0.15
    base: 18.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.49
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 18.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/veratrak/veratrak-2026-09-02T165705.png
security:
- kind: domain-security
  name: Veratrak Domain Security
  slug: veratrak-domain-security
  summary_line: TLSv1.3 · DMARC
slug: veratrak
tags:
- Company
- Pharmaceuticals
- Life Sciences
- Supply Chain
- Supply Chain Visibility
- Logistics
- Data Integration
- EDI
- Compliance
website: https://www.veratrak.com
---
