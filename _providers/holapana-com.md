---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/holapana-com/plans/holapana-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/holapana-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/holapana-com/llms/holapana-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/holapana-com-llms.txt
- group: other
  href: https://artifacts.apis.io/holapana-com/hosts/holapana-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/holapana-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/holapana-com/vendors/holapana-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/holapana-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/holapana-com/security/holapana-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/holapana-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joinpana.com/
- group: docs
  title: ''
  type: Documentation
  url: https://joinpana.com/guides/get-paid/
- group: operate
  title: ''
  type: Support
  url: https://joinpana.com/help/en/
- group: operate
  title: ''
  type: Contact
  url: https://joinpana.com/contact
- group: company
  title: ''
  type: Blog
  url: https://joinpana.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://joinpana.com/fees/
- group: operate
  title: ''
  type: StatusPage
  url: https://panafinance.statuspage.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.joinpana.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joinpana.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joinpana.com/legal/privacy-policy/v1
- group: agent
  title: ''
  type: LLMsTxt
  url: https://joinpana.com/llms.txt
created: '2026-12-16'
description: 'Pana (Pana Finance, Inc., Y Combinator S22) is a fintech that gives freelancers and remote workers in Latin America a global US-dollar account: they get paid by US clients and platforms such as Upwork, Deel, Airbnb and Patreon via ACH, FedNow or a shareable PayLink, receive local payments through SPEI (Mexico), Bre-B (Colombia), Pix (Brazil) and iPay (Dominican Republic), spend with the Pana card, top up with stablecoins, send digital dollars and withdraw to local banks. Pana publishes payment guides, a help center, a fee schedule, a status page and a trust center; no public developer API is documented. The original holapana.com domain now redirects to joinpana.com.'
image: https://joinpana.com/assets/share-en.jpg
layout: provider
modified: '2026-12-16'
name: Pana
nav: Providers
network: true
overview: 'Pana is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Cross-Border Payments, and Remittances.


  Pana''s developer surface includes documentation, support, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Pana Plans Pricing
  plan_count: 1
  slug: holapana-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Pana Rate Limits
  slug: holapana-com-rate-limits
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.42
      facet: regulatory
      mean: 20.4
      score: 10.9
      weight: 0.15
    base: 20.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.01
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pana Domain Security
  slug: holapana-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: holapana-com
tags:
- Company
- Fintech
- Payments
- Cross-Border Payments
- Remittances
- Banking
- Latin America
- Stablecoins
website: https://joinpana.com/
---
