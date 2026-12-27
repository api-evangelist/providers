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
- group: other
  href: https://artifacts.apis.io/jabu/hosts/jabu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jabu-hosts.yml
- group: other
  href: https://artifacts.apis.io/jabu/vendors/jabu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jabu-vendors.yml
- group: auth
  href: https://artifacts.apis.io/jabu/security/jabu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jabu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.gojabu.com
coverage:
  checked: '2026-12-17'
  detail: The homepage renders only a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: http://www.gojabu.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: JABU provides real-time cash digitisation and payment solutions across Africa, offering smart safes, digital wallets, card terminals and mobile money integration for merchants and banks. Their platform enables instant conversion of physical cash into digital funds, supporting businesses in Zambia, Namibia, Zimbabwe, South Africa and beyond. Backed by Y Combinator, JABU aims to streamline B2B payments, cash management, and financial inclusion throughout the continent.
image: https://storage.googleapis.com/gpt-engineer-file-uploads/k5ilGQ1L3aWxbjQsGRcY3Qt5sju1/social-images/social-1775246164681-Screenshot_2026-04-03_at_21.55.33.webp
layout: provider
modified: '2026-12-17'
name: JABU
nav: Providers
network: true
overview: JABU is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Payments, Cash Digitisation, Africa, and B2B.
random_paper: 18
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.36
      facet: regulatory
      mean: 19.5
      score: 3.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.47
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 2.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 3.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: JABU Domain Security
  slug: jabu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jabu
tags:
- Fintech
- Payments
- Cash Digitisation
- Africa
- B2B
- Y Combinator
website: http://www.gojabu.com
---
