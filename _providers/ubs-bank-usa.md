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
artifact_total: 2
common:
- group: start
  title: ''
  type: Signup
  url: https://developer.ubs.com/signup
- group: auth
  href: https://artifacts.apis.io/ubs-bank-usa/security/ubs-bank-usa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ubs-bank-usa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ubs-bank-usa/well-known/ubs-bank-usa-security.txt
  title: ''
  type: Security
  url: well-known/ubs-bank-usa-security.txt
- group: auth
  href: https://artifacts.apis.io/ubs-bank-usa/security/ubs-bank-usa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ubs-bank-usa-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ubs-bank-usa/well-known/ubs-bank-usa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ubs-bank-usa-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ubs-bank-usa/well-known/ubs-bank-usa-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ubs-bank-usa-security.txt
- group: agent
  href: https://artifacts.apis.io/ubs-bank-usa/llms/ubs-bank-usa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ubs-bank-usa-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.ubs.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ubs.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ubs.com/get-started
- group: operate
  title: ''
  type: Support
  url: https://developer.ubs.com/support
- group: company
  title: ''
  type: Blog
  url: https://developer.ubs.com/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ubs
created: '2026-07-23'
description: UBS Bank USA (BUSA) is a Utah state-chartered industrial bank and FDIC-insured depository institution headquartered in Salt Lake City, Utah, established in 2003 and reporting roughly $122 billion in total assets. It is the primary US banking vehicle of UBS Wealth Management Americas, providing FDIC-insured deposit sweep programs, securities-based lending, mortgages, and credit cards almost exclusively to the high-net-worth and ultra-high-net-worth advisory clients of parent UBS Group AG. It is supervised by the FDIC, the Utah Department of Financial Institutions, and the CFPB. Unlike a fintech or a Banking-as-a-Service provider, UBS Bank USA exposes no first-party public developer API surface of its own; its services are delivered through UBS Financial Advisors rather than self-serve APIs. The only live UBS developer portal (developer.ubs.com) belongs to UBS Switzerland and serves Swiss and EU products (key4 mortgages, QR-bill, PSD2, TWINT, bLink, KeyPort/EBICS), not this US
  entity. US consumer-permissioned data access, where available, is mediated by third-party aggregators rather than a documented BUSA API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: UBS Bank USA
nav: Providers
network: true
overview: 'UBS Bank USA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Wealth Management, and Industrial Bank.


  UBS Bank USA''s developer surface includes signup flow, documentation, support, engineering blog, and 9 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 20.4
      score: 11.7
      weight: 0.15
    base: 14.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.71
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ubs-bank-usa/ubs-bank-usa-2026-09-02T164730.png
security:
- kind: domain-security
  name: UBS Bank USA Domain Security
  slug: ubs-bank-usa-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: UBS Bank USA Vulnerability Disclosure
  slug: ubs-bank-usa-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ubs-bank-usa
tags:
- Financial Services
- Banking
- United States
- Wealth Management
- Industrial Bank
- Securities-Based Lending
- Private Banking
website: https://www.ubs.com
---
