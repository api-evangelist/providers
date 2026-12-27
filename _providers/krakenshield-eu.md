---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/krakenshield-eu/plans/krakenshield-eu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/krakenshield-eu-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/krakenshield-eu/security/krakenshield-eu-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/krakenshield-eu-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/krakenshield-eu/llms/krakenshield-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/krakenshield-eu-llms.txt
- group: auth
  href: https://artifacts.apis.io/krakenshield-eu/well-known/krakenshield-eu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/krakenshield-eu-security.txt
- group: auth
  href: https://artifacts.apis.io/krakenshield-eu/well-known/krakenshield-eu-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/krakenshield-eu-api-security.txt
- group: agent
  href: https://artifacts.apis.io/krakenshield-eu/well-known/krakenshield-eu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/krakenshield-eu-well-known.yml
- group: other
  href: https://artifacts.apis.io/krakenshield-eu/hosts/krakenshield-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/krakenshield-eu-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://krakenshield.eu/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://krakenshield.eu/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://krakenshield.eu/pricing/
- group: company
  title: ''
  type: Blog
  url: https://krakenshield.eu/knowledge/blog/
- group: auth
  href: https://artifacts.apis.io/krakenshield-eu/security/krakenshield-eu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/krakenshield-eu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/krakenshield-eu/security/krakenshield-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/krakenshield-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://krakenshield.eu/
coverage:
  checked: '2026-11-14'
  detail: No public API documentation or machine‑readable contract was found; the only endpoint discovered (MCP) rejects GET requests.
  evidence:
  - status: 405
    url: https://api.krakenshield.eu/mcp
  reason: no-developer-program
  state: none
created: '2026-11-14'
description: Kraken Shield is a European online cybersecurity platform offering audits of websites and code, non‑destructive penetration testing, post‑quantum readiness checks, and security awareness training. Operated by KRAKEN HOLDING (French SAS), it serves companies, public bodies, NGOs and freelancers, hosting all data within the EU and complying with GDPR.
image: https://krakenshield.eu/brand/og.png
layout: provider
modified: '2026-11-14'
name: Kraken Shield
nav: Providers
network: true
overview: 'Kraken Shield is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cybersecurity, Audit, Penetration Testing, GDPR, and European.


  Kraken Shield''s developer surface includes pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Kraken Shield Plans Pricing
  plan_count: 5
  slug: krakenshield-eu-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 18.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.54
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/krakenshield-eu/krakenshield-eu-2026-12-08T223439.png
security:
- kind: domain-security
  name: Kraken Shield Domain Security
  slug: krakenshield-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kraken Shield Vulnerability Disclosure
  slug: krakenshield-eu-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: krakenshield-eu
tags:
- Cybersecurity
- Audit
- Penetration Testing
- GDPR
- European
website: https://krakenshield.eu/
---
