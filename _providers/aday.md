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
- group: company
  title: ''
  type: Website
  url: https://www.thisisaday.com/
- group: other
  href: https://artifacts.apis.io/aday/hosts/aday-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aday-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thisisaday
- group: operate
  title: ''
  type: FAQ
  url: https://www.thisisaday.com/pages/faq
- group: operate
  title: ''
  type: Support
  url: https://www.thisisaday.com/pages/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thisisaday.com/pages/terms-and-conditions
- group: auth
  href: https://artifacts.apis.io/aday/security/aday-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aday-domain-security.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://www.thisisaday.com
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Aday is a direct-to-consumer sustainable fashion brand founded in 2015 in New York City by Nina Faulhaber and Meg He. It designs technical, long-lasting capsule wardrobes built for outfit repetition, using custom recycled fabrics (including post-consumer recycled plastic) and plant-based, beechwood-derived materials produced in closed-loop processes. Aday has raised more than $10 million in venture capital, is backed by Cowboy Ventures, and has been named one of Fast Company's Most Innovative Companies, with coverage in Vogue, Refinery29, and Conde Nast Traveler. The company sells globally through its Shopify-powered storefront at thisisaday.com and does not publish a public developer API. This profile was created as an API Evangelist network stub from Cowboy Ventures' portfolio and enriched with company identity and domain-security signals; the storefront returned a Shopify "store is unavailable" lock at the time of the enrichment probe.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aday.png
layout: provider
modified: '2026-07-17'
name: Aday
nav: Providers
network: true
overview: 'Aday is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fashion, Apparel, and E-Commerce.


  Aday''s developer surface includes FAQ, support, and 5 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.78
      facet: regulatory
      mean: 15.1
      score: 3.2
      weight: 0.15
    base: 6.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 5.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Aday Domain Security
  slug: aday-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aday
tags:
- Company
- Consumer
- Fashion
- Apparel
- E-Commerce
- Sustainability
- Direct to Consumer
- Retail
- Shopify
website: https://www.thisisaday.com/
---
