---
access_model:
  confidence: low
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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/iffco-tokio/llms/iffco-tokio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iffco-tokio-llms.txt
- group: other
  href: https://artifacts.apis.io/iffco-tokio/hosts/iffco-tokio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iffco-tokio-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iffcotokio.co.in/about-us/terms-use
- group: start
  title: ''
  type: SignUp
  url: https://www.iffcotokio.co.in/claims/register-a-claim
- group: auth
  href: https://artifacts.apis.io/iffco-tokio/security/iffco-tokio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iffco-tokio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iffcotokio.co.in/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iffcotokio.co.in/about-us/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.iffcotokio.co.in/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.iffcotokio.co.in/blog
- group: commercial
  href: https://artifacts.apis.io/iffco-tokio/terms/iffco-tokio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/iffco-tokio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/iffco-tokio/privacy/iffco-tokio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/iffco-tokio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/iffco-tokio/eligibility/iffco-tokio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/iffco-tokio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/iffco-tokio/data-license/iffco-tokio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/iffco-tokio-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: The provider's website returns HTML error pages for typical OpenAPI spec URLs and provides no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.iffcotokio.co.in/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: IFFCO‑TOKIO General Insurance Company Limited, incorporated in 2000 as a joint venture between Indian Farmers Fertiliser Co‑operative Limited (IFFCO) and Tokio Marine Group, offers a comprehensive portfolio of general insurance products in India, including motor, health, travel, home, and corporate policies such as property and liability insurance. The company also provides niche solutions like cyber, credit, fine arts, and errors & omissions insurance, and runs rural‑centric initiatives such as Sankat Haran Bima Yojana and Mahila Suraksha Bima Yojana to increase insurance penetration.
image: https://www.iffcotokio.co.in/content/dam/iffcotokio/iffco-images/logo.jpg
layout: provider
modified: '2026-10-28'
name: IFFCO-Tokio General Insurance
nav: Providers
network: true
overview: 'IFFCO-Tokio General Insurance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, General Insurance, India, Joint Venture, and Financial Services.


  IFFCO-Tokio General Insurance''s developer surface includes signup flow, support, engineering blog, and 10 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.99
  coverage:
    artifact_dirs: 26
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iffco-tokio/iffco-tokio-2026-11-03T133643.png
security:
- kind: authentication
  name: IFFCO-Tokio General Insurance Authentication
  slug: iffco-tokio-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: IFFCO-Tokio General Insurance Domain Security
  slug: iffco-tokio-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: iffco-tokio
tags:
- Insurance
- General Insurance
- India
- Joint Venture
- Financial Services
website: https://iffcotokio.co.in/
---
