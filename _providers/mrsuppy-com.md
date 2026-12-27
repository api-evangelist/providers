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
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/mrsuppy-com/security/mrsuppy-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mrsuppy-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/mrsuppy-com/llms/mrsuppy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mrsuppy-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/mrsuppy-com/well-known/mrsuppy-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mrsuppy-com-security.txt
- group: agent
  href: https://artifacts.apis.io/mrsuppy-com/well-known/mrsuppy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mrsuppy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mrsuppy-com/hosts/mrsuppy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mrsuppy-com-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://mrsuppy.com/blog/
- group: auth
  href: https://artifacts.apis.io/mrsuppy-com/security/mrsuppy-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mrsuppy-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mrsuppy-com/security/mrsuppy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mrsuppy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mrsuppy.com/
- group: operate
  title: ''
  type: Support
  url: https://mrsuppy.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mrsuppy.com/privacy
coverage:
  checked: '2026-11-18'
  detail: No public API documentation or machine‑readable contract was found on the provider's site.
  evidence:
  - status: 200
    url: https://mrsuppy.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Mr Suppy is an international price‑comparison site for sports supplements, operated by Gosocialfit BV. It aggregates deals, discount codes and product information from major brands across the UK, NL, DE and other markets, offering users a mobile app to track price alerts and savings.
layout: provider
modified: '2026-11-18'
name: Mr Suppy
nav: Providers
network: true
overview: 'Mr Suppy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Supplements, Price Comparison, E-Commerce, Health, and United Kingdom.


  Mr Suppy''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 12.1
      score: 14.6
      weight: 0.15
    base: 10.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 62.5
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mr Suppy Domain Security
  slug: mrsuppy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Mr Suppy Vulnerability Disclosure
  slug: mrsuppy-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mrsuppy-com
tags:
- Supplements
- Price Comparison
- E-Commerce
- Health
- United Kingdom
website: https://mrsuppy.com/
---
