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
  url: https://www.brainhq.com/en-us/security
- group: design
  href: https://artifacts.apis.io/brainhq/conformance/brainhq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brainhq-conformance.yml
- group: other
  href: https://artifacts.apis.io/brainhq/hosts/brainhq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brainhq-hosts.yml
- group: other
  href: https://artifacts.apis.io/brainhq/vendors/brainhq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brainhq-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.brainhq.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.brainhq.com/news
- group: auth
  href: https://artifacts.apis.io/brainhq/security/brainhq-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/brainhq-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/brainhq/security/brainhq-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/brainhq-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/brainhq/security/brainhq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brainhq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.brainhq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.brainhq.com/why-brainhq/
- group: operate
  title: ''
  type: Support
  url: https://support.brainhq.com/
- group: company
  title: ''
  type: Blog
  url: https://www.brainhq.com/better-brain-health/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brainhq.com/en-us/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brainhq.com/en-us/privacy
- group: commercial
  href: https://artifacts.apis.io/brainhq/terms/brainhq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brainhq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brainhq/privacy/brainhq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brainhq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brainhq/compliance/brainhq-compliance.yml
  title: ''
  type: Attestations
  url: compliance/brainhq-compliance.yml
- group: other
  href: https://artifacts.apis.io/brainhq/eligibility/brainhq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brainhq-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brainhq/ai-preferences/brainhq-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brainhq-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brainhq/data-license/brainhq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brainhq-data-license.yml
coverage:
  checked: '2026-10-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 404
    url: https://api.brainhq.com/openapi.json
  - status: 404
    url: https://api.brainhq.com/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-03'
description: BrainHQ, from Posit Science, offers a cloud‑based brain‑training platform with scientifically validated exercises to improve cognition, memory, attention, and overall brain health. Users can access personalized training programs, track progress, and benefit from research‑backed content across multiple devices.
image: https://www.brainhq.com/wp-content/uploads/images/card-bhq-fb.png
layout: provider
modified: '2026-10-03'
name: BrainHQ
nav: Providers
network: true
overview: 'BrainHQ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Brain Training, Cognitive Health, Software-as-a-Service, and Posit-Science.


  BrainHQ''s developer surface includes documentation, support, engineering blog, and 18 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 12.1
      score: 24.2
      weight: 0.15
    base: 21.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.27
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 9.5
  previous_composite: 23.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brainhq/brainhq-2026-11-03T122437.png
security:
- kind: domain-security
  name: BrainHQ Domain Security
  slug: brainhq-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: BrainHQ Vulnerability Disclosure
  slug: brainhq-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: BrainHQ Trust Center
  slug: brainhq-trust-center
  summary_line: HIPAA, GDPR
slug: brainhq
tags:
- Company
- Brain Training
- Cognitive Health
- Software-as-a-Service
- Posit-Science
website: https://www.brainhq.com/
---
