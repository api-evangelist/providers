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
api_count: 1
apis:
- description: Provides access to plan pricing and comparison data as described on the Data Intelligence page.
  name: Wireless Choices Data API
  slug: wireless-choices-data-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/wirelesschoices-com-au/well-known/wirelesschoices-com-au-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wirelesschoices-com-au-www-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.wirelesschoices.com.au/privacy-policy
- group: agent
  href: https://artifacts.apis.io/wirelesschoices-com-au/llms/wirelesschoices-com-au-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wirelesschoices-com-au-llms.txt
- group: auth
  href: https://artifacts.apis.io/wirelesschoices-com-au/well-known/wirelesschoices-com-au-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wirelesschoices-com-au-security.txt
- group: agent
  href: https://artifacts.apis.io/wirelesschoices-com-au/well-known/wirelesschoices-com-au-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wirelesschoices-com-au-well-known.yml
- group: other
  href: https://artifacts.apis.io/wirelesschoices-com-au/hosts/wirelesschoices-com-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wirelesschoices-com-au-hosts.yml
- group: other
  href: https://artifacts.apis.io/wirelesschoices-com-au/vendors/wirelesschoices-com-au-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wirelesschoices-com-au-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://wirelesschoices.com.au/blog
- group: auth
  href: https://artifacts.apis.io/wirelesschoices-com-au/security/wirelesschoices-com-au-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wirelesschoices-com-au-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wirelesschoices-com-au/security/wirelesschoices-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wirelesschoices-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wirelesschoices.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://wirelesschoices.com.au/data-intelligence
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wirelesschoices.com.au/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wirelesschoices.com.au/terms-of-service
coverage:
  checked: '2026-11-28'
  detail: The provider's website offers API data but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec is publicly accessible.
  evidence:
  - status: 200
    url: https://wirelesschoices.com.au/openapi.json
  - status: 200
    url: https://wirelesschoices.com.au/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Wireless Choices is an Australian comparison platform that helps consumers make smarter household‑spend choices by providing transparent side‑by‑side comparisons of mobile, internet, energy, fuel and streaming plans. It offers tools such as speed tests, outage radar, network scans and data‑usage calculators, and publishes research snapshots and methodology for its pricing data.
layout: provider
modified: '2026-11-28'
name: Wireless Choices
nav: Providers
network: true
overview: 'Wireless Choices is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Comparison, Australian, Consumer Tools, and Telecommunications.


  Wireless Choices'' developer surface includes engineering blog, documentation, and 12 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 20.4
      score: 20.6
      weight: 0.15
    base: 13.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.06
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 60.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wireless Choices Domain Security
  slug: wirelesschoices-com-au-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Wireless Choices Vulnerability Disclosure
  slug: wirelesschoices-com-au-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wirelesschoices-com-au
tags:
- Company
- Comparison
- Australian
- Consumer Tools
- Telecommunications
website: https://wirelesschoices.com.au/
---
