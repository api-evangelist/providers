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
api_count: 1
apis:
- description: The RTP network is The Clearing House's real-time payments scheme for the United States, moving credit-push payments instantly, 24/7/365, with final settlement up to $10 million per transaction. It is
  name: RTP Network (ISO 20022 Messaging)
  slug: rtp-network
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.theclearinghouse.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.theclearinghouse.org/payment-systems/rtp/technical-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://www.theclearinghouse.org/payment-systems/rtp/document-library
- group: company
  title: ''
  type: Blog
  url: https://www.theclearinghouse.org/newsroom
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.theclearinghouse.org/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theclearinghouse.org/privacy-policy
- group: auth
  href: https://artifacts.apis.io/the-clearing-house/security/the-clearing-house-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-clearing-house-domain-security.yml
- group: design
  href: https://artifacts.apis.io/the-clearing-house/conformance/the-clearing-house-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-clearing-house-conformance.yml
- group: agent
  href: https://artifacts.apis.io/the-clearing-house/llms/the-clearing-house-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-clearing-house-llms.txt
- group: other
  href: https://artifacts.apis.io/the-clearing-house/privacy/the-clearing-house-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/the-clearing-house-privacy-policy.yml
created: '2026-07-24'
description: 'The Clearing House (TCH) is a U.S. banking association and payments company owned by many of the largest commercial banks. It operates three core payment systems: CHIPS (large-value wire clearing), the EPN automated clearing house (ACH), and the RTP network, the private-sector real-time payments rail it launched in 2017 as the first new U.S. payments infrastructure in decades. RTP is a 24/7/365 instant-payments scheme built on the ISO 20022 messaging standard, supporting immediate credit-push transfers up to $10 million with final settlement, plus Request for Payment (RfP), remittance data, and a UID addressing/directory lookup. TCH is the scheme operator for the U.S. market and competes with the Federal Reserve''s FedNow service. Its API posture is documentation- and rulebook-first: TCH does not publish an open, self-serve public REST API or downloadable OpenAPI/Swagger specification. Instead it publishes ISO 20022 message specifications (pacs, pain, camt, remt) as PDFs, the
  RTP network operating rules, playbooks, and a technology-provider program. Real-time HTTP/JSON RTP APIs are surfaced to businesses by participating financial institutions (for example U.S. Bank) and registered technology providers that connect to the RTP network on their behalf.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: The Clearing House (RTP)
nav: Providers
network: true
overview: 'The Clearing House (RTP) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, United States, Real-Time Payments, Instant Payments, and ISO 20022.


  The Clearing House (RTP)''s developer surface includes documentation, API reference, engineering blog, and 7 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 19.5
      score: 10.7
      weight: 0.15
    base: 14.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.11
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/the-clearing-house/the-clearing-house-2026-09-02T163332.png
security:
- kind: domain-security
  name: The Clearing House (RTP) Domain Security
  slug: the-clearing-house-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: the-clearing-house
tags:
- Payments
- United States
- Real-Time Payments
- Instant Payments
- ISO 20022
- Account-to-Account
- Payment Rails
- Scheme Operator
- Request for Payment
website: https://www.theclearinghouse.org/
---
