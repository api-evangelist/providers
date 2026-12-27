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
- group: other
  href: https://artifacts.apis.io/mocana/vendors/mocana-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mocana-vendors.yml
- group: agent
  href: https://artifacts.apis.io/mocana/llms/mocana-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mocana-llms.txt
- group: other
  href: https://artifacts.apis.io/mocana/hosts/mocana-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mocana-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.digicert.com/content/dam/digicert/pdfs/legal/terms-use-sp.pdf
- group: operate
  title: ''
  type: Support
  url: https://www.digicert.com/support
- group: start
  title: ''
  type: SignUp
  url: https://www.digicert.com/blog/register-domain
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.digicert.com/privacy-center
- group: commercial
  title: ''
  type: Pricing
  url: https://www.digicert.com/support/plans
- group: auth
  href: https://artifacts.apis.io/mocana/security/mocana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mocana-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.digicert.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://api.digicert.com/api/mcp
  - status: 200
    url: https://www.mocana.com
  - status: null
    url: https://forgeglobal.com/mocana_stock/
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Mocana Corporation, founded in 2002 and based in San Jose, California, provides security solutions for the Internet of Things (IoT), public key infrastructure (PKI), and embedded device encryption. The company focuses on protecting devices and data through cryptographic technologies, secure boot, and secure firmware updates. In 2022, Mocana was acquired by DigiCert, a global leader in digital trust, and its offerings are now integrated into DigiCert’s portfolio of security products. Mocana serves worldwide customers across various industries, delivering solutions that enable secure connectivity and data protection for connected devices.
image: https://www.digicert.com/media_1da9a7da749277e9d1541a83b16ab9c1fe6863d89.svg?width=1200&format=pjpg&optimize=medium
layout: provider
modified: '2026-12-16'
name: Mocana
nav: Providers
network: true
overview: 'Mocana is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Mocana''s developer surface includes support, signup flow, pricing, and 7 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 12.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.3
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mocana Domain Security
  slug: mocana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mocana
tags:
- Company
website: https://www.digicert.com/
---
