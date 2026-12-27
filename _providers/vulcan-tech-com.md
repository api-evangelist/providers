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
- description: API for accessing the Justinian legal corpus and reference data.
  name: Justinian Corpus API
  slug: justinian-corpus-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://vulcan.ai/security
- group: agent
  href: https://artifacts.apis.io/vulcan-tech-com/llms/vulcan-tech-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vulcan-tech-com-llms.txt
- group: other
  href: https://artifacts.apis.io/vulcan-tech-com/hosts/vulcan-tech-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vulcan-tech-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vulcan-tech-com/vendors/vulcan-tech-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vulcan-tech-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vulcan.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://vulcan.ai/support
- group: start
  title: ''
  type: SignUp
  url: https://vulcan.ai/justinian/corpus/legal/registers
- group: auth
  title: ''
  type: Security
  url: https://vulcan.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vulcan.ai/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://vulcan.ai/justinian/corpus/reference/fema-records
- group: docs
  title: ''
  type: Documentation
  url: https://dev.vulcan-tech.com/
- group: auth
  href: https://artifacts.apis.io/vulcan-tech-com/security/vulcan-tech-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vulcan-tech-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vulcan-tech-com/security/vulcan-tech-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vulcan-tech-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vulcan-tech.com/
- group: commercial
  href: https://artifacts.apis.io/vulcan-tech-com/terms/vulcan-tech-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vulcan-tech-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vulcan-tech-com/privacy/vulcan-tech-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vulcan-tech-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vulcan-tech-com/compliance/vulcan-tech-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/vulcan-tech-com-compliance.yml
- group: other
  href: https://artifacts.apis.io/vulcan-tech-com/eligibility/vulcan-tech-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vulcan-tech-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/vulcan-tech-com/data-license/vulcan-tech-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vulcan-tech-com-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: Documentation pages are HTML rendered without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://vulcan.ai/justinian/corpus/reference/fema-records
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-29'
description: Vulcan Technologies provides AI agents for government and legal professionals. Its Justinian platform offers an AI knowledge worker tool backed by a large database of U.S. laws, regulations, court cases, fiscal data, and health information, accessible via email, Slack, and Teams. The Trajan AI concierge is a public‑facing service that automates permits, licenses, applications, and regulatory queries for businesses and citizens on government websites.
image: https://vulcan.ai/images/og/default-v3.jpg
layout: provider
modified: '2026-10-29'
name: Vulcan Technologies
nav: Providers
network: true
overview: 'Vulcan Technologies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence and Government.


  Vulcan Technologies'' developer surface includes support, signup flow, API reference, documentation, and 15 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 13.3
      score: 19.5
      weight: 0.15
    base: 20.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.51
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vulcan-tech-com/vulcan-tech-com-2026-11-03T145936.png
security:
- kind: domain-security
  name: Vulcan Technologies Domain Security
  slug: vulcan-tech-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Vulcan Technologies Trust Center
  slug: vulcan-tech-com-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP, FIPS 140
slug: vulcan-tech-com
tags:
- Artificial Intelligence
- Government
website: https://vulcan-tech.com/
---
