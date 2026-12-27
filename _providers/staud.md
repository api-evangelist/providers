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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/staud/llms/staud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/staud-llms.txt
- group: agent
  href: https://artifacts.apis.io/staud/well-known/staud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/staud-well-known.yml
- group: other
  href: https://artifacts.apis.io/staud/hosts/staud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/staud-hosts.yml
- group: other
  href: https://artifacts.apis.io/staud/vendors/staud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/staud-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.staud.clothing/
- group: auth
  href: https://artifacts.apis.io/staud/security/staud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/staud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://staud.clothing
- group: operate
  title: ''
  type: Support
  url: https://help.staud.clothing/en-US
- group: commercial
  title: ''
  type: TermsOfService
  url: https://staud.clothing/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.staud.clothing/en-US/privacy-policy-218471.md
coverage:
  checked: '2026-12-18'
  detail: The site provides only research reports and no developer API.
  evidence:
  - status: 200
    url: https://staud-research.de
  reason: not-a-software-company
  state: none
created: '2026-12-18'
description: Staud is a luxury fashion brand offering contemporary clothing, handbags, footwear, and swimwear. The brand emphasizes modern design, high-quality materials, and a distinctive aesthetic, catering to style‑forward consumers worldwide. Their online store provides a curated selection of dresses, denim, accessories, and home goods, with free express shipping on orders over $500 and a focus on sustainable practices.
image: http://staud.clothing/cdn/shop/files/STAUD-SOCIAL-PREVIEW.jpg?v=1684326950
layout: provider
modified: '2026-12-18'
name: Staud
nav: Providers
network: true
overview: 'Staud is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Clothing, Handbags, Footwear, and Accessories.


  Staud''s developer surface includes documentation, support, and 8 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.02
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
    mcp: derived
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
  name: Staud Domain Security
  slug: staud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: staud
tags:
- Clothing
- Handbags
- Footwear
- Accessories
website: https://staud.clothing
---
