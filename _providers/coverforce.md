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
- description: Unified commercial insurance API connecting to 40+ carriers and MGAs through a single integration. Documented endpoint families include Applications (create and submit in a unified JSON schema), Quote
  name: CoverForce API
  slug: coverforce-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.coverforce.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://coverforce.stoplight.io/
- group: docs
  title: ''
  type: Documentation
  url: https://coverforce.stoplight.io/
- group: docs
  title: ''
  type: APIReference
  url: https://coverforce.stoplight.io/
- group: start
  title: ''
  type: SignUp
  url: https://www.coverforce.com/api-access
- group: start
  title: ''
  type: Login
  url: https://webapp.coverforce.com/login
- group: operate
  title: ''
  type: Support
  url: https://helpcenter.coverforce.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpcenter.coverforce.com/
- group: company
  title: ''
  type: Blog
  url: https://www.coverforce.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coverforce.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coverforce.com/terms-of-service
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coverforceinc
- group: agent
  href: https://artifacts.apis.io/coverforce/llms/coverforce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coverforce-llms.txt
- group: agent
  href: https://artifacts.apis.io/coverforce/well-known/coverforce-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coverforce-well-known.yml
- group: auth
  href: https://artifacts.apis.io/coverforce/security/coverforce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coverforce-domain-security.yml
- group: design
  href: https://artifacts.apis.io/coverforce/conformance/coverforce-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coverforce-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.coverforce.com/security
- group: auth
  href: https://artifacts.apis.io/coverforce/security/coverforce-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/coverforce-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/coverforce/mcp/coverforce-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/coverforce-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/coverforce/terms/coverforce-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coverforce-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coverforce/privacy/coverforce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coverforce-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coverforce/eligibility/coverforce-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coverforce-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coverforce/ai-preferences/coverforce-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coverforce-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coverforce/data-license/coverforce-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coverforce-data-license.yml
created: '2026-07-17'
description: CoverForce is a commercial insurance distribution infrastructure platform headquartered in New York City. It provides a unified RESTful API and white-label software that let insurance agencies, agency networks, wholesalers, carriers, insurtechs, and developers digitally submit, quote, compare, bind, pay, and issue commercial insurance policies across 40+ carriers and MGAs through a single integration. Coverage spans Workers' Compensation, General Liability, Business Owners Policy (BOP), Cyber, Commercial Auto, Inland Marine, Management Liability (D&O, EPLI, Fiduciary), Product Liability, and Miscellaneous Professional Liability across all 50 US states. The API exposes Applications, Quotes, Bind, Document AI, Renewals, Appetite, Status, Analytics, and Documents endpoints, backed by AI capabilities for document reading and carrier-code mapping. Founded in 2021 and backed by Insight Partners, Nyca Partners, and QED Investors; named to the CB Insights Insurtech 50 in 2025.
image: https://cdn.prod.website-files.com/62fb0fee9797e7c02c446c87/63f67f2011a086a2ce4b6077_CoverForce%20Primary%20Icon%20256x256.png
layout: provider
modified: '2026-07-18'
name: Coverforce
nav: Providers
network: true
overview: 'Coverforce is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Commercial Insurance, and Insurance Distribution.


  Coverforce''s developer surface includes documentation, API reference, signup flow, support, engineering blog, and 19 more developer resources.'
random_paper: 30
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.21
      facet: regulatory
      mean: 16.6
      score: 24.7
      weight: 0.15
    base: 26.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.41
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 27.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coverforce/coverforce-2026-07-25T210552.png
security:
- kind: domain-security
  name: Coverforce Domain Security
  slug: coverforce-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Coverforce Trust Center
  slug: coverforce-trust-center
  summary_line: SOC 2
slug: coverforce
tags:
- Company
- Insurance
- Insurtech
- Commercial Insurance
- Insurance Distribution
- Embedded Insurance
- Underwriting
- Document AI
website: https://www.coverforce.com/
---
