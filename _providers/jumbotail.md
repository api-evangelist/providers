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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/jumbotail/hosts/jumbotail-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jumbotail-hosts.yml
- group: auth
  href: https://artifacts.apis.io/jumbotail/security/jumbotail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jumbotail-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jumbotail.com
coverage:
  checked: '2026-12-05'
  detail: The Jumbotail website provides only HTML marketing pages with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://jumbotail.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: Jumbotail Technologies Pvt. Ltd. operates India’s leading B2B marketplace and new retail platform, connecting thousands of small grocery retailers (kirana stores) with brands and producers. The company leverages technology, data science, and design to streamline the food and grocery value chain, offering services such as supply chain logistics, credit and payment solutions, and retail‑as‑a‑service. Through its platform, merchants gain access to a wide selection of high‑quality staples and consumer goods, while customers benefit from convenient, locally sourced products.
image: https://jumbotail.com/wp-content/uploads/2020/09/larger-logo.png
layout: provider
modified: '2026-12-04'
name: Jumbotail
nav: Providers
network: true
overview: Jumbotail is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include B2B Marketplace, Grocery, Retail Platform, India, and Supply Chain.
random_paper: 15
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.56
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jumbotail/jumbotail-2026-12-08T222105.png
security:
- kind: domain-security
  name: Jumbotail Domain Security
  slug: jumbotail-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: jumbotail
tags:
- B2B Marketplace
- Grocery
- Retail Platform
- India
- Supply Chain
website: https://jumbotail.com
---
