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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: YoAuto Agentic Access
  operation_count: 3
  slug: yoauto-md-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: Vehicle marketplace, catalog search, auto dealers, and car rentals in Moldova.
  name: YoAuto API
  slug: yoauto-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/yoauto-md/agentic-access/yoauto-md-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yoauto-md-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/yoauto-md/rules/yoauto-md-rules.yml
  title: ''
  type: Spectral
  url: rules/yoauto-md-rules.yml
- group: auth
  href: https://artifacts.apis.io/yoauto-md/security/yoauto-md-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/yoauto-md-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/yoauto-md/conformance/yoauto-md-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yoauto-md-conformance.yml
- group: agent
  href: https://artifacts.apis.io/yoauto-md/llms/yoauto-md-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yoauto-md-llms.txt
- group: auth
  href: https://artifacts.apis.io/yoauto-md/well-known/yoauto-md-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yoauto-md-security.txt
- group: agent
  href: https://artifacts.apis.io/yoauto-md/well-known/yoauto-md-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yoauto-md-well-known.yml
- group: other
  href: https://artifacts.apis.io/yoauto-md/hosts/yoauto-md-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yoauto-md-hosts.yml
- group: other
  href: https://artifacts.apis.io/yoauto-md/vendors/yoauto-md-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yoauto-md-vendors.yml
- group: auth
  href: https://artifacts.apis.io/yoauto-md/security/yoauto-md-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yoauto-md-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yoauto-md/security/yoauto-md-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yoauto-md-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yoauto.md/
- group: company
  title: ''
  type: Blog
  url: https://yoauto.md/ro/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://yoauto.md/ro/pricing
- group: start
  title: ''
  type: SignUp
  url: https://yoauto.md/ro/dealers/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yoauto.md/ro/legal-notice
created: '2026-11-28'
description: YoAuto is a Moldovan online automotive marketplace offering new and used car listings, dealer services, vehicle verification, and related automotive tools. The platform provides a searchable catalog, pricing information, and dealer registration for partners, serving customers across Moldova with multilingual support and integrated AI assistance.
image: https://yoauto.md/logo-final2.png
layout: provider
modified: '2026-11-28'
name: YoAuto
nav: Providers
network: true
overview: 'YoAuto is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Marketplace, Moldova, and Cars.


  The YoAuto catalog on APIs.io includes 1 Spectral governance ruleset.


  YoAuto''s developer surface includes engineering blog, pricing, signup flow, and 13 more developer resources.'
plans:
- name: YoAuto Plans Pricing
  plan_count: 0
  slug: yoauto-md-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: YoAuto API Rules
  rule_count: 24
  severity_counts:
    error: 22
    hint: 0
    info: 1
    warn: 1
  slug: yoauto-md-rules
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 15.1
      score: 30.6
      weight: 0.15
    base: 17.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.13
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 83.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - moldova
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.1
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: YoAuto Domain Security
  slug: yoauto-md-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: YoAuto Vulnerability Disclosure
  slug: yoauto-md-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: yoauto-md
tags:
- Company
- Automotive
- Marketplace
- Moldova
- Cars
website: https://yoauto.md/
---
