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
api_count: 1
apis:
- description: API for TapTax digital tax platform, documented at the guides page.
  name: TapTax API
  slug: taptax-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/taptax-co-uk/security/taptax-co-uk-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/taptax-co-uk-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/taptax-co-uk/llms/taptax-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taptax-co-uk-llms.txt
- group: auth
  href: https://artifacts.apis.io/taptax-co-uk/well-known/taptax-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taptax-co-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/taptax-co-uk/well-known/taptax-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taptax-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/taptax-co-uk/hosts/taptax-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taptax-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/taptax-co-uk/vendors/taptax-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taptax-co-uk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taptax.co.uk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taptax.co.uk/privacy
- group: start
  title: ''
  type: Login
  url: https://taptax.co.uk/auth/login
- group: docs
  title: ''
  type: Documentation
  url: https://taptax.co.uk/blog/category/guides
- group: company
  title: ''
  type: Blog
  url: https://taptax.co.uk/blog
- group: auth
  href: https://artifacts.apis.io/taptax-co-uk/security/taptax-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/taptax-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/taptax-co-uk/security/taptax-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taptax-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taptax.co.uk/
coverage:
  checked: '2026-11-26'
  detail: Provider docs are rendered via JavaScript, preventing automated discovery of machine‑readable specs.
  evidence:
  - status: 200
    url: https://taptax.co.uk/blog/category/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: TapTax provides a digital platform for sole traders to manage Making Tax Digital (MTD) compliance, invoicing, bookkeeping, and tax calculations. The service offers tools for receipt capture, automated HMRC filing, tax calculators, and financial reporting, aiming to simplify tax obligations without needing an accountant. It targets self‑employed professionals in the UK, delivering a web‑based interface and integrations with popular accounting workflows.
image: https://taptax.co.uk/opengraph-image
layout: provider
modified: '2026-11-26'
name: TapTax
nav: Providers
network: true
overview: 'TapTax is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tax, MTD, Accounting, and United Kingdom.


  TapTax''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.01
      facet: regulatory
      mean: 15.1
      score: 28.5
      weight: 0.15
    base: 16.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.6
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 18.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TapTax Domain Security
  slug: taptax-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: TapTax Vulnerability Disclosure
  slug: taptax-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: taptax-co-uk
tags:
- Company
- Tax
- MTD
- Accounting
- United Kingdom
- Software-as-a-Service
website: https://taptax.co.uk/
---
