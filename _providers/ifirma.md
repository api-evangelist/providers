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
- group: auth
  href: https://artifacts.apis.io/ifirma/security/ifirma-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ifirma-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/ifirma/llms/ifirma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ifirma-llms.txt
- group: auth
  href: https://artifacts.apis.io/ifirma/well-known/ifirma-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ifirma-security.txt
- group: agent
  href: https://artifacts.apis.io/ifirma/well-known/ifirma-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ifirma-well-known.yml
- group: other
  href: https://artifacts.apis.io/ifirma/hosts/ifirma-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ifirma-hosts.yml
- group: build
  href: https://artifacts.apis.io/ifirma/packages/ifirma-packages.yml
  title: ''
  type: SDKs
  url: packages/ifirma-packages.yml
- group: build
  href: https://artifacts.apis.io/ifirma/packages/ifirma-packages.yml
  title: ''
  type: Packages
  url: packages/ifirma-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.ifirma.pl/app/wa/register
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ifirma
- group: auth
  href: https://artifacts.apis.io/ifirma/security/ifirma-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ifirma-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ifirma/security/ifirma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ifirma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ifirma.pl
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.ifirma.pl/
- group: docs
  title: ''
  type: Documentation
  url: https://api.ifirma.pl/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ifirma.pl/cennik/
- group: company
  title: ''
  type: Blog
  url: https://www.ifirma.pl/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.ifirma.pl/kontakt/
created: '2026-11-12'
description: iFirma is a Polish provider of modern accounting and bookkeeping software, offering cloud‑based invoicing, tax reporting, and integration with the national KSeF (Electronic Invoicing System). The platform serves small and medium enterprises, delivering automated ledger management, payroll processing, and compliance tools for Polish tax regulations.
image: https://www.ifirma.pl/wp-content/uploads/2023/12/og-1200x630ifirma.pl_.png
layout: provider
modified: '2026-11-12'
name: iFirma
nav: Providers
network: true
overview: 'iFirma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Bookkeeping, Invoicing, Polish, and Software-as-a-Service.


  iFirma''s developer surface includes signup flow, documentation, pricing, engineering blog, support, and 12 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    base: 18.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.21
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ifirma/ifirma-2026-12-08T215908.png
security:
- kind: domain-security
  name: iFirma Domain Security
  slug: ifirma-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: iFirma Vulnerability Disclosure
  slug: ifirma-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ifirma
tags:
- Accounting
- Bookkeeping
- Invoicing
- Polish
- Software-as-a-Service
- Company
website: https://www.ifirma.pl
---
