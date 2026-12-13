---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:Partner Gated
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/intact-financial/security/intact-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intact-financial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.intactfc.com/
- group: company
  title: ''
  type: Website
  url: https://www.intact.ca/
- group: company
  title: ''
  type: Website
  url: https://www.intactspecialty.com/
- group: start
  title: ''
  type: Portal
  url: https://portal.intactinsurance.com/
- group: company
  title: ''
  type: Blog
  url: https://www.intact.ca/en/blog
- group: company
  title: ''
  type: News
  url: https://www.intactfc.com/news
- group: company
  title: ''
  type: About
  url: https://www.intactfc.com/about-us/who-we-are
- group: other
  title: ''
  type: Company
  url: https://www.intactfc.com/investors/company-overview
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intactfc.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.intactfc.com/terms-and-conditions-of-use
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/intact
- group: operate
  title: ''
  type: Support
  url: https://www.intact.ca/en/contact-us
- group: company
  title: ''
  type: Careers
  url: https://careers.intactfc.com/
- group: company
  title: ''
  type: Website
  url: https://www.belairdirect.com/
- group: company
  title: ''
  type: Website
  url: https://www.123.ie/
- group: agent
  href: https://artifacts.apis.io/intact-financial/llms/intact-financial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intact-financial-llms.txt
- group: agent
  href: https://artifacts.apis.io/intact-financial/llms/intact-financial-belairdirect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intact-financial-belairdirect-llms.txt
- group: agent
  href: https://artifacts.apis.io/intact-financial/llms/intact-financial-123ie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intact-financial-123ie-llms.txt
- group: design
  href: https://artifacts.apis.io/intact-financial/conformance/intact-financial-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intact-financial-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/intact-financial/terms/intact-financial-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/intact-financial-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/intact-financial/privacy/intact-financial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/intact-financial-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/intact-financial/eligibility/intact-financial-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/intact-financial-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/intact-financial/data-license/intact-financial-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/intact-financial-data-license.yml
created: '2026-07-25'
description: Intact Financial Corporation is the largest provider of property and casualty insurance in Canada, headquartered in Toronto and trading on the TSX as IFC. It underwrites personal auto, personal property, and commercial P&C lines through the Intact Insurance, belairdirect, BrokerLink, Intact Prestige, Intact Public Entities, and On Side Restoration brands in Canada, through Intact Insurance Specialty Solutions in the United States, and through Intact Insurance UK, EU, IE and 123.ie internationally following the 2021 acquisition of RSA. Distribution runs through a network of more than 6,000 independent broker offices plus direct-to-consumer channels. Its API posture is partner-gated and closed. There is no public, self-serve developer portal, no published API reference, and no downloadable OpenAPI, Swagger, GraphQL, or AsyncAPI artifact on any Intact domain probed. developer/developers/docs/api subdomains on intactfc.com and intact.ca do not resolve; /developers, /api, /developer
  and /partners return 404. The only integration surfaces are login walls — the Intact Portal for brokers at portal.intactinsurance.com (brokers.intact.ca redirects there) and the customer Client Centre behind IBM Security WebSEAL at apps.intactinsurance.com. Broker connectivity in Canada is mediated by CSIO, the industry standards body whose EDI, XML, eDocs and JSON API standards are the Canadian analogue of ACORD. Intact Insurance is listed in the CSIO member directory but appears on none of CSIO's certified-member lists (eDocs, CL Data, Compliance/Z-code, API Security Standards, JSON API Standards) and is recorded as "Not Yet Rated" on both the personal and commercial tracks of CSIO's 2026 Standards Certification Ratings. No ACORD reference was found anywhere on the company's public web properties.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Intact Financial
nav: Providers
network: true
overview: 'Intact Financial is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Canada, Property and Casualty, Carrier, and Underwriting.


  Intact Financial''s developer surface includes developer portal, engineering blog, product news, support, and 20 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 16.6
      score: 7.9
      weight: 0.15
    base: 14.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.41
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 12.8
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intact-financial/intact-financial-2026-10-11T190820.png
security:
- kind: domain-security
  name: Intact Financial Domain Security
  slug: intact-financial-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: intact-financial
tags:
- Insurance
- Canada
- Property and Casualty
- Carrier
- Underwriting
- Claims
- CSIO
website: https://www.intactfc.com/
---
