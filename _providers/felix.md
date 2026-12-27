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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/felix/security/felix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/felix-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/felix/llms/felix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/felix-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.felixpago.com/en
- group: company
  title: ''
  type: Blog
  url: https://www.felixpago.com/en/blog
- group: operate
  title: ''
  type: Support
  url: https://www.felixpago.com/en/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.felixpago.com/en/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.felixpago.com/en/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/felix/terms/felix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/felix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/felix/privacy/felix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/felix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/felix/eligibility/felix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/felix-eligibility.yml
created: '2026-07-17'
description: Félix (Félix Pago) is a US-based fintech building financial services for the Latino community in the United States. Its core product lets users send remittances to Latin America in seconds through a WhatsApp message, with no app download or physical-location visit required, covering 9+ countries including Mexico, Guatemala, Honduras, El Salvador, Nicaragua, Colombia, Dominican Republic, Ecuador and Peru with real-time exchange rates, no hidden fees, over 40,000 cash pickup and deposit locations, and Spanish-language support. Félix is expanding beyond remittances into accounts, credit building, savings and investing for immigrants. Backed by General Catalyst and QED Investors. This profile is maintained in the API Evangelist network; Félix is a consumer-facing service and does not currently publish a public developer API or documentation.
image: https://cdn.prod.website-files.com/663002023d3d42ffa6937084/68769b07ed45699b0bd37fd9_og-fe%CC%81lix.png
layout: provider
modified: '2026-07-19'
name: Felix
nav: Providers
network: true
overview: 'Felix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Remittances, and Money Transfer.


  Felix''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.03
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/felix/felix-2026-07-25T214331.png
security:
- kind: domain-security
  name: Felix Domain Security
  slug: felix-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: felix
tags:
- Company
- Fintech
- Payments
- Remittances
- Money Transfer
- Latin America
- Financial Services
website: https://www.felixpago.com/en
---
