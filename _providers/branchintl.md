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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/branchintl/well-known/branchintl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/branchintl-well-known.yml
- group: other
  href: https://artifacts.apis.io/branchintl/hosts/branchintl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/branchintl-hosts.yml
- group: other
  href: https://artifacts.apis.io/branchintl/vendors/branchintl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/branchintl-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://branch.co/security
- group: company
  title: ''
  type: Newsroom
  url: https://branch.co/news
- group: auth
  href: https://artifacts.apis.io/branchintl/security/branchintl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/branchintl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/branchintl/security/branchintl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/branchintl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://branch.co
- group: docs
  title: ''
  type: Documentation
  url: https://branch.co/about
- group: start
  title: ''
  type: DeveloperPortal
  url: https://branch.co/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://branch.co/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://branch.co/legal/privacy-policies
- group: commercial
  href: https://artifacts.apis.io/branchintl/terms/branchintl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/branchintl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/branchintl/privacy/branchintl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/branchintl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/branchintl/eligibility/branchintl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/branchintl-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/branchintl/ai-preferences/branchintl-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/branchintl-ai-preferences.yml
coverage:
  checked: '2026-10-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the API host.
  evidence:
  - status: 404
    url: https://api.branch.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-03'
description: Branch International (Branchintl) is a fintech company providing mobile‑first financial services and credit to consumers in emerging markets across Africa and India. Leveraging data science and machine learning, Branch assesses creditworthiness via smartphones, offering loans, savings, and other financial products to the mobile generation, aiming to increase financial inclusion and empower users to build capital and improve their economic wellbeing.
layout: provider
modified: '2026-10-03'
name: Branchintl
nav: Providers
network: true
overview: 'Branchintl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Mobile, Credit, Emerging Markets, and Africa.


  Branchintl''s developer surface includes documentation and 15 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 15.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.4
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 46.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - india-south-asia
  previous_composite: 17.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/branchintl/branchintl-2026-11-03T122500.png
security:
- kind: domain-security
  name: Branchintl Domain Security
  slug: branchintl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Branchintl Vulnerability Disclosure
  slug: branchintl-vulnerability-disclosure
  summary_line: no policy recorded
slug: branchintl
tags:
- Fintech
- Mobile
- Credit
- Emerging Markets
- Africa
- India
website: https://branch.co
---
