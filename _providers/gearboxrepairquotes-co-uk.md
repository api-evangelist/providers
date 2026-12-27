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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Industrial gearbox repair API providing enquiry tools for free UK quotes.
  name: Gearbox Repair Quotes API
  slug: gearbox-repair-quotes-api
- baseURL: https://gearboxrepairquotes.co.uk
  baseurl_source: declared
  description: 'Gearbox Repair Quotes (https://gearboxrepairquotes.co.uk/): the site''s own MCP server, served from its domain. Industrial gearbox repair: strip and diagnosis, repair against recondition against exchan'
  name: Gearbox Repair Quotes API API
  slug: gearbox-repair-quotes-api-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/gearboxrepairquotes-co-uk/rules/gearboxrepairquotes-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/gearboxrepairquotes-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/gearboxrepairquotes-co-uk/vocabulary/gearboxrepairquotes-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gearboxrepairquotes-co-uk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gearboxrepairquotes-co-uk/conformance/gearboxrepairquotes-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gearboxrepairquotes-co-uk-conformance.yml
- group: auth
  title: ''
  type: Security
  url: https://gearboxrepairquotes.co.uk/terms
- group: design
  href: https://artifacts.apis.io/gearboxrepairquotes-co-uk/errors/gearboxrepairquotes-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gearboxrepairquotes-co-uk-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/gearboxrepairquotes-co-uk/llms/gearboxrepairquotes-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gearboxrepairquotes-co-uk-llms.txt
- group: auth
  href: https://artifacts.apis.io/gearboxrepairquotes-co-uk/well-known/gearboxrepairquotes-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gearboxrepairquotes-co-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/gearboxrepairquotes-co-uk/well-known/gearboxrepairquotes-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gearboxrepairquotes-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/gearboxrepairquotes-co-uk/hosts/gearboxrepairquotes-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gearboxrepairquotes-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/gearboxrepairquotes-co-uk/vendors/gearboxrepairquotes-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gearboxrepairquotes-co-uk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gearboxrepairquotes.co.uk/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gearboxrepairquotes.co.uk/privacy/
- group: auth
  href: https://artifacts.apis.io/gearboxrepairquotes-co-uk/security/gearboxrepairquotes-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gearboxrepairquotes-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gearboxrepairquotes-co-uk/security/gearboxrepairquotes-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gearboxrepairquotes-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gearboxrepairquotes.co.uk/
created: '2026-11-09'
description: Gearbox Repair Quotes provides industrial gearbox repair services in the UK, offering free quotes for strip and diagnosis, repair, reconditioning, exchange units, parts availability and machining. The site supplies detailed information on industrial and vehicle gearbox costs, helping customers understand options and obtain accurate pricing.
image: https://gearboxrepairquotes.co.uk/og.png
layout: provider
modified: '2026-11-09'
name: Gearbox Repair Quotes
nav: Providers
network: true
overview: 'Gearbox Repair Quotes publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Company, Industrial, Repair, Gearbox, and United Kingdom.


  The Gearbox Repair Quotes catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Gearbox Repair Quotes API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 1
  slug: gearboxrepairquotes-co-uk-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.34
  coverage:
    artifact_dirs: 14
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 54.7
    developer_ergonomics: 0.0
    discoverability: 83.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 30.3
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gearboxrepairquotes-co-uk/gearboxrepairquotes-co-uk-2026-12-08T211510.png
security:
- kind: domain-security
  name: Gearbox Repair Quotes Domain Security
  slug: gearboxrepairquotes-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gearbox Repair Quotes Vulnerability Disclosure
  slug: gearboxrepairquotes-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gearboxrepairquotes-co-uk
tags:
- Company
- Industrial
- Repair
- Gearbox
- United Kingdom
- Quotes
website: https://gearboxrepairquotes.co.uk/
---
