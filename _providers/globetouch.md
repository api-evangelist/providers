---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/globetouch/security/globetouch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/globetouch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.airlinq.com/
- group: company
  title: ''
  type: About
  url: https://www.airlinq.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://www.airlinq.com/blogs/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.airlinq.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.airlinq.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airlinq.com/privacy-policy/
- group: operate
  title: ''
  type: FAQ
  url: https://www.airlinq.com/faqs/
- group: other
  title: ''
  type: Glossary
  url: https://www.airlinq.com/glossary/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/airlinq
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/airlinq
- group: agent
  href: https://artifacts.apis.io/globetouch/llms/globetouch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/globetouch-llms.txt
- group: commercial
  href: https://artifacts.apis.io/globetouch/plans/globetouch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/globetouch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/globetouch/rate-limits/globetouch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/globetouch-rate-limits.yml
coverage:
  checked: '2026-08-22'
  detail: Globetouch rebranded to Airlinq in 2020 and its 17-page WordPress site markets Mobilinq as integrating with operator BSS/OSS "through a comprehensive API library", but there is no developer path off that claim — no docs, developer or api subdomain resolves in DNS, /developers, /docs, /api and /pricing all 404, and the only route to the API is the contact-sales form.
  evidence:
  - status: 200
    url: https://www.airlinq.com/mobilinq/
  - status: 404
    url: https://www.airlinq.com/developers/
  - status: 404
    url: https://www.airlinq.com/openapi.json
  - status: 404
    url: https://www.airlinq.com/.well-known/agent-card.json
  - status: 200
    url: https://www.airlinq.com/contact-us/
  reason: sales-gate
  state: gated
created: '2026-08-22'
description: Globetouch is a global mobile and IoT connectivity provider founded in 2010 and headquartered in San Ramon, California, which rebranded to Airlinq in February 2020 — globetouch.com now 301-redirects to www.airlinq.com. Its GConnect / CloudSIM heritage (physical SIM, soft SIM and eSIM provisioning with rule-engine-driven subscription-profile management for mobile operators and IoT enterprises) is carried forward in Mobilinq, the company's IoT connectivity and application management platform, alongside Autolinq for the connected-vehicle ecosystem, Utilinq for electric, gas and water utilities, and Marketlinq, an operator-branded private-5G and IoT marketplace and dashboard. Airlinq markets a "comprehensive API library" for BSS/OSS integration and data and voice plans "enabled via API", but as of August 2026 it publishes no public developer portal, API reference, or machine-readable specification of any kind; the only entry point is a contact-sales form.
image: https://www.airlinq.com/wp-content/uploads/2020/09/cropped-Untitled-design-1-192x192.png
layout: provider
modified: '2026-08-22'
name: Globetouch
nav: Providers
network: true
overview: 'Globetouch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IoT, Connectivity, eSIM, and SIM Management.


  Globetouch''s developer surface includes engineering blog, support, FAQ, and 11 more developer resources.'
plans:
- name: Globetouch Plans Pricing
  plan_count: 0
  slug: globetouch-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Globetouch Rate Limits
  slug: globetouch-rate-limits
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.56
      facet: regulatory
      mean: 20.4
      score: 3.3
      weight: 0.15
    base: 8.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.1
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 3.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/globetouch/globetouch-2026-09-02T145612.png
security:
- kind: domain-security
  name: Globetouch Domain Security
  slug: globetouch-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: globetouch
tags:
- Company
- IoT
- Connectivity
- eSIM
- SIM Management
- Telecommunications
- Mobile
- Connected Vehicles
- Utilities
- Roaming
website: https://www.airlinq.com/
---
