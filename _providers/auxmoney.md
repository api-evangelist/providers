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
  url: https://www.auxmoney.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/auxmoney
- group: operate
  title: ''
  type: Support
  url: https://www.auxmoney.com/kontakt
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.auxmoney.com/faq/kreditnehmer-faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.auxmoney.com/infos/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.auxmoney.com/infos/datenschutz
- group: auth
  href: https://artifacts.apis.io/auxmoney/security/auxmoney-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auxmoney-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/auxmoney/well-known/auxmoney-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/auxmoney-well-known.yml
- group: other
  href: https://artifacts.apis.io/auxmoney/privacy/auxmoney-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/auxmoney-privacy-policy.yml
created: '2026-07-17'
description: Auxmoney (auxmoney GmbH) is a Düsseldorf-based German fintech operating one of Europe's largest online lending marketplaces, connecting consumer and small-business borrowers with private and institutional investors. Its fully digital platform handles personal-loan applications end to end — identity and credit checks, risk scoring, approval within seconds, and disbursement typically within 24 hours — funded by retail investors and institutional capital via its investment arm. Surfaced as a portfolio company of Index Ventures. auxmoney publishes no public developer API or portal; its integration surface is a partner/affiliate program plus internal open-source tooling on GitHub. This profile is maintained by the API Evangelist enrichment pipeline.
image: https://www.auxmoney.com/wp-content/uploads/auxmoney-signet-696-696.png
layout: provider
modified: '2026-07-18'
name: Auxmoney
nav: Providers
network: true
overview: 'Auxmoney is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Loans, and P2P Lending.


  Auxmoney''s developer surface includes support and 8 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.98
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/auxmoney/auxmoney-2026-10-11T181445.png
security:
- kind: domain-security
  name: Auxmoney Domain Security
  slug: auxmoney-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: auxmoney
tags:
- Company
- Fintech
- Lending
- Loans
- P2P Lending
- Marketplace
- Investing
- Germany
website: https://www.auxmoney.com
---
