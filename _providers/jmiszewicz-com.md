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
    agent_skills: partial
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/jmiszewicz-com/security/jmiszewicz-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/jmiszewicz-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/jmiszewicz-com/llms/jmiszewicz-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jmiszewicz-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/jmiszewicz-com/well-known/jmiszewicz-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jmiszewicz-com-security.txt
- group: agent
  href: https://artifacts.apis.io/jmiszewicz-com/well-known/jmiszewicz-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jmiszewicz-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jmiszewicz-com/hosts/jmiszewicz-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jmiszewicz-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jmiszewicz-com/vendors/jmiszewicz-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jmiszewicz-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jmiszewicz
- group: auth
  href: https://artifacts.apis.io/jmiszewicz-com/security/jmiszewicz-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jmiszewicz-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jmiszewicz-com/security/jmiszewicz-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jmiszewicz-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jmiszewicz.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://jmiszewicz.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-13'
  detail: The provider's website offers no machine‑readable API specification despite having a developer‑facing page.
  evidence:
  - status: 200
    url: https://jmiszewicz.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: jmiszewicz provides web design and digital marketing services for businesses in Poznań, Wielkopolska and across Poland. The site offers AI‑assisted brief creation, project estimates, and contact handling without forms. It showcases portfolios, pricing tiers for starter sites, corporate sites, landing pages, and e‑commerce solutions, and includes client testimonials and a blog.
image: https://jmiszewicz.com/og-image.png
layout: provider
modified: '2026-11-12'
name: jmiszewicz
nav: Providers
network: true
overview: jmiszewicz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Web Design, Digital Marketing, Portfolio, Pricing, and Poland.
random_paper: 27
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 9.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.8
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jmiszewicz-com/jmiszewicz-com-2026-12-08T221901.png
security:
- kind: domain-security
  name: jmiszewicz Domain Security
  slug: jmiszewicz-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: jmiszewicz Vulnerability Disclosure
  slug: jmiszewicz-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jmiszewicz-com
tags:
- Web Design
- Digital Marketing
- Portfolio
- Pricing
- Poland
website: https://jmiszewicz.com/
---
