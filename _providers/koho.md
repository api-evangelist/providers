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
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/koho/security/koho-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/koho-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/koho
- group: auth
  href: https://artifacts.apis.io/koho/security/koho-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koho-domain-security.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.koho.ca/security/
- group: auth
  title: ''
  type: Compliance
  url: https://www.koho.ca/security/
- group: agent
  href: https://artifacts.apis.io/koho/well-known/koho-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/koho-well-known.yml
- group: auth
  href: https://artifacts.apis.io/koho/well-known/koho-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/koho-security.txt
- group: company
  title: ''
  type: Website
  url: https://www.koho.ca/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/koho
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.koho.ca/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.koho.ca/legal/
- group: operate
  title: ''
  type: Support
  url: https://www.koho.ca/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.koho.ca/
- group: start
  title: ''
  type: SignUp
  url: https://web.koho.ca/register
- group: other
  href: https://artifacts.apis.io/koho/compliance/koho-compliance.yml
  title: ''
  type: Attestations
  url: compliance/koho-compliance.yml
created: '2026-07-23'
description: KOHO is a Canadian financial-technology company (neobank) founded in 2014 by Daniel Eberhard and headquartered in Vancouver, British Columbia, serving more than 2.5 million Canadians through a mobile-first money app. KOHO is not a chartered bank; it issues a KOHO Mastercard prepaid card through KOHO Financial Inc. and places customer balances in trust with CDIC-member institutions (its longstanding banking partner is Peoples Trust Company), while offering high-interest savings, cash back, credit building, Cover cash advances, and Pay Later. The company is in the final stages of pursuing a federal Schedule I banking licence, which would make it one of Canada's first new federally regulated banks in decades, and in May 2026 it joined the Interac e-Transfer network directly as a Participant under the broadened access for Payment Service Providers. On the open-finance front, KOHO exposes no first-party public developer API or portal; consumer account and transaction data access
  today is available only through third-party aggregators (Plaid and Flinks), consistent with Canada's voluntary, not-yet-operational Consumer-Driven Banking framework.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: KOHO
nav: Providers
network: true
overview: 'KOHO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Canada, Fintech, and Neobank.


  KOHO''s developer surface includes support, signup flow, and 13 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 20.4
      score: 19.7
      weight: 0.15
    base: 14.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.43
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.8
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 19.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: KOHO Domain Security
  slug: koho-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: KOHO Vulnerability Disclosure
  slug: koho-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: KOHO Trust Center
  slug: koho-trust-center
  summary_line: SOC 2 Type 2, PCI DSS
slug: koho
tags:
- Financial Services
- Banking
- Canada
- Fintech
- Neobank
- Payments
- Interac
- Consumer-Driven Banking
website: https://www.koho.ca/
---
