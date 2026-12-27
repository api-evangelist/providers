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
  type: Blog
  url: https://www.jago.com/en/blog
- group: company
  title: ''
  type: Website
  url: https://www.jago.com/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jago.com/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jago.com/en/terms-and-conditions
- group: design
  href: https://artifacts.apis.io/bank-jago/conformance/bank-jago-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bank-jago-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bank-jago/security/bank-jago-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bank-jago-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bank-jago/well-known/bank-jago-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bank-jago-well-known.yml
- group: agent
  href: https://artifacts.apis.io/bank-jago/llms/bank-jago-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bank-jago-llms.txt
- group: commercial
  href: https://artifacts.apis.io/bank-jago/terms/bank-jago-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bank-jago-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bank-jago/privacy/bank-jago-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bank-jago-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bank-jago/eligibility/bank-jago-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bank-jago-eligibility.yml
created: '2026-07-17'
description: 'PT Bank Jago Tbk is a technology-based digital bank in Indonesia, listed on the Indonesia Stock Exchange (IDX: ARTO) and backed by investors including Ribbit Capital and GoTo. Rather than a branch network, Bank Jago is delivered through the life-centric Jago mobile application and is deeply embedded into partner ecosystems — Gojek/GoPay for payments, and Bibit/Stockbit for investing — via API-based integrations. Its Open API payment surface is exposed through Indonesia''s national SNAP (Standar Nasional Open API Pembayaran) programme, administered through the ASPI developer directory, rather than a self-hosted public developer portal. Bank Jago is regulated by the Indonesian Financial Services Authority (OJK) and Bank Indonesia. This API Evangelist profile is compiled from public sources as a fintech company lead; the bank publishes no self-hosted OpenAPI, SDK, or developer documentation at this time.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bank-jago.png
layout: provider
modified: '2026-10-06'
name: Bank Jago
nav: Providers
network: true
overview: 'Bank Jago is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Digital Bank, and Indonesia.


  Bank Jago''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.4
      score: 11.6
      weight: 0.15
    base: 13.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.4
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 12.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bank-jago/bank-jago-2026-07-25T202329.png
security:
- kind: domain-security
  name: Bank Jago Domain Security
  slug: bank-jago-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
slug: bank-jago
tags:
- Company
- Fintech
- Banking
- Digital Bank
- Indonesia
- Open Banking
- Payments
- SNAP
website: https://www.jago.com/en
---
