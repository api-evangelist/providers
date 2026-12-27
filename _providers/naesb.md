---
access_model:
  confidence: high
  label: Paid membership or per-document purchase · Registry API requires accredited certificate
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://www.naesb.org/ESPI_Standards.asp
  - https://www.naesb.org//misc/naesb_matl_order_espi_standards.pdf
  - https://www.naesb.org//misc/NAESB_Nonmember_Evaluation.pdf
  - https://www.naesb.org/pdf4/eir_webregistry_technical_guide_v6.1_1018.pdf
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The NAESB REQ.21 ESPI Model Business Practices define the data exchange protocol for transferring retail energy usage information from a utility (Data Custodian) to a Third Party with the Retail Custo
  name: NAESB REQ.21 Energy Services Provider Interface (ESPI)
  slug: naesb-espi-green-button
- description: 'The NAESB Electric Industry Registry is the central repository of registry information used by the North American wholesale electric industry for electronic tagging; it replaced the NERC TSIN in 2012 '
  name: NAESB Electric Industry Registry (EIR) webRegistry Web Services
  slug: naesb-eir-webregistry
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/naesb/mcp/naesb-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/naesb-mcp.yml
- group: auth
  href: https://artifacts.apis.io/naesb/security/naesb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/naesb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.naesb.org/
- group: company
  title: ''
  type: About
  url: https://www.naesb.org/aboutus.asp
- group: operate
  title: ''
  type: ContactUs
  url: https://www.naesb.org/contactus.asp
- group: docs
  title: ''
  type: Documentation
  url: https://www.naesb.org/ESPI_Standards.asp
- group: build
  title: ''
  type: Tools
  url: https://www.naesb.org/naesb_tools.asp
- group: auth
  title: ''
  type: Certification
  url: https://www.naesb.org/materials/certification.asp
- group: other
  title: ''
  type: CertifiedProducts
  url: https://www.naesb.org/pdf2/cert_products.pdf
- group: auth
  title: ''
  type: CertificationAuthorities
  url: https://www.naesb.org/pdf4/ac_authorities_2023.pdf
- group: commercial
  title: ''
  type: Pricing
  url: https://www.naesb.org/pdf/ordrform.pdf
- group: other
  title: ''
  type: Licensing
  url: https://www.naesb.org/copyright.asp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.naesb.org/pdf4/terms&conditions.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.naesb.org/privacy.asp
- group: other
  title: ''
  type: Membership
  url: https://www.naesb.org/membership.asp
- group: company
  title: ''
  type: Newsletter
  url: https://www.naesb.org/bulletin_newsletter.asp
- group: operate
  title: ''
  type: PressReleases
  url: https://www.naesb.org/news.asp
- group: other
  title: ''
  type: WhitePapers
  url: https://www.naesb.org/white_papers.asp
- group: operate
  title: ''
  type: Support
  url: https://www.naesb.org/contactus.asp
- group: auth
  title: ''
  type: Compliance
  url: https://www.naesb.org/materials/certification.asp
- group: auth
  href: https://artifacts.apis.io/naesb/authentication/naesb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/naesb-authentication.yml
- group: design
  href: https://artifacts.apis.io/naesb/conventions/naesb-conventions.yml
  title: ''
  type: Conventions
  url: conventions/naesb-conventions.yml
- group: design
  href: https://artifacts.apis.io/naesb/errors/naesb-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/naesb-error-codes.yml
- group: design
  href: https://artifacts.apis.io/naesb/lifecycle/naesb-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/naesb-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/naesb/changelog/naesb-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/naesb-changelog.yml
- group: design
  href: https://artifacts.apis.io/naesb/conformance/naesb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/naesb-conformance.yml
- group: design
  href: https://artifacts.apis.io/naesb/data-model/naesb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/naesb-data-model.yml
- group: agent
  href: https://artifacts.apis.io/naesb/llms/naesb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/naesb-llms.txt
- group: agent
  href: https://artifacts.apis.io/naesb/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/naesb/terms/naesb-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/naesb-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/naesb/privacy/naesb-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/naesb-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/naesb/eligibility/naesb-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/naesb-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/naesb/data-license/naesb-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/naesb-data-license.yml
created: '2026-07-27'
description: 'The North American Energy Standards Board (NAESB) is the non-profit, industry-consensus standards development organization formed in 1994 that writes the business practice standards for the North American wholesale and retail natural gas and electricity markets, organized into four quadrants — Wholesale Electric (WEQ), Retail Electric (REQ), Wholesale Gas (WGQ) and Retail Gas (RGQ). Headquartered in Houston, Texas, its home market is the United States (with Canadian and Mexican participation). NAESB sits upstream of every utility, ISO/RTO and energy-data platform in the value chain: it authors REQ.21 Energy Services Provider Interface (ESPI), the standard that is the basis of every Green Button implementation in North America, and it operates the NAESB Electric Industry Registry (EIR) that underpins electronic tagging across the wholesale electric market. Its API posture is deliberately split and must not be overstated. NAESB is not a data holder and no consumer-data mandate
  applies to it; the Green Button standard it publishes is adopted by US utilities purely voluntarily, with no federal obligation behind it. The specifications themselves are copyright-protected and paywalled — $8,000/year membership, $2,000 per quadrant version, or $250 per individual standard — with only a free, view-only, three-business-day evaluation waiver for non-members. The single genuinely open artifact is the set of ESPI XML schemas, released under Apache 2.0 as a documented one-time exception to the NAESB Copyright Policy and downloadable anonymously after a one-click terms-of-use acknowledgement. The one real API NAESB operates, the EIR webRegistry SOAP service administered by OATI, is closed: it requires a paid registry subscription and a digitally signed X.509 certificate issued by an NAESB-Authorized Certification Authority, and its endpoint could not even complete a TLS handshake anonymously. Open standard schemas, closed standards text, closed registry API, no consumer data
  and no open market data of its own.'
image: https://www.naesb.org/images/naesb-logo.jpg
layout: provider
modified: '2026-07-27'
name: NAESB
nav: Providers
network: true
overview: 'NAESB is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, United States, Standards, Utilities, and Electricity.


  NAESB''s developer surface includes documentation, tooling, pricing, support, authentication, changelog, and 27 more developer resources.'
random_paper: 1
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 13.2
      score: 19.7
      weight: 0.15
    base: 34.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.87
  coverage:
    artifact_dirs: 21
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 4.5
    contract_quality: 28.6
    developer_ergonomics: 45.9
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 35.9
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/naesb/naesb-2026-08-07T184604.png
security:
- kind: authentication
  name: NAESB Authentication
  slug: naesb-authentication
  summary_line: mutualTLS/oauth2 · 2 schemes
- kind: domain-security
  name: NAESB Domain Security
  slug: naesb-domain-security
  summary_line: TLSv1.2 · DMARC
skill_count: 2
skills:
- name: Download a NAESB EIR registry publication
  slug: naesb-download-eir-registry
  url: https://artifacts.apis.io/naesb/skills/naesb-download-eir-registry.md
- name: Authorize and retrieve Green Button energy usage under NAESB ESPI
  slug: naesb-espi-green-button-authorization
  url: https://artifacts.apis.io/naesb/skills/naesb-espi-green-button-authorization.md
slug: naesb
tags:
- Energy
- United States
- Standards
- Utilities
- Electricity
- Gas
- Green Button
- Smart Metering
- Energy Markets
- Grid
website: https://www.naesb.org/
---
