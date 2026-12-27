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
- group: agent
  href: https://artifacts.apis.io/novacustom/llms/novacustom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/novacustom-llms.txt
- group: other
  href: https://artifacts.apis.io/novacustom/hosts/novacustom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/novacustom-hosts.yml
- group: auth
  href: https://artifacts.apis.io/novacustom/security/novacustom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novacustom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://novacustom.com/
- group: company
  title: ''
  type: Blog
  url: https://novacustom.com/all-blog-posts/
- group: docs
  title: ''
  type: Documentation
  url: https://novacustom.com/knowledge-base/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://novacustom.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://novacustom.com/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://novacustom.com/contact/
coverage:
  checked: '2026-11-24'
  detail: novacustom.com is a WooCommerce hardware shop whose llms.txt indexes only product and knowledge-base pages, and api.novacustom.com does not answer, so no developer API is offered.
  evidence:
  - status: 200
    url: https://novacustom.com/llms.txt
  - status: 200
    url: https://novacustom.com/
  - status: 0
    url: https://api.novacustom.com/
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: NovaCustom is a Netherlands-based hardware company that supplies custom-configured laptops, mini PCs and smartphones with a focus on privacy, security and durability, including unbranded laptops and open-firmware (Dasharo coreboot) options. It operates a WooCommerce web shop and knowledge base; no public developer API, SDK or machine-readable contract was found.
layout: provider
modified: '2026-11-24'
name: NovaCustom
nav: Providers
network: true
overview: 'NovaCustom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Laptops, Privacy, and Security.


  NovaCustom''s developer surface includes engineering blog, documentation, support, and 6 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.02
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NovaCustom Domain Security
  slug: novacustom-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: novacustom
tags:
- Company
- Hardware
- Laptops
- Privacy
- Security
- E-Commerce
website: https://novacustom.com/
---
