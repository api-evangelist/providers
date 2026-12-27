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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 27
common:
- group: auth
  href: https://artifacts.apis.io/gsk/security/gsk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gsk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gsk/security/gsk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gsk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gsk.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GSK-Biostatistics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gsk
- group: other
  title: ''
  type: X
  url: https://x.com/GSK
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/GSKvision
- group: company
  title: ''
  type: Blog
  url: https://www.gsk.com/en-gb/behind-the-science-magazine/
- group: company
  title: ''
  type: Newsletter
  url: https://feed.podbean.com/behindthescience/feed.xml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.gsk.com/en-gb/media/press-releases/
- group: start
  title: ''
  type: ClinicalTrials
  url: https://www.gsk-studyregister.com/en/
- group: other
  title: ''
  type: DataSharing
  url: https://www.clinicalstudydatarequest.com
- group: other
  title: ''
  type: Transparency
  url: https://www.gsk.com/en-gb/innovation/trials/data-transparency/
- group: company
  title: ''
  type: Partners
  url: https://www.gsk.com/en-gb/innovation/partnerships/
- group: other
  title: ''
  type: Suppliers
  url: https://supplier.gsk.com
- group: other
  title: ''
  type: Customers
  url: https://www.gskpro.com
- group: company
  title: ''
  type: Investors
  url: https://www.gsk.com/en-gb/investors/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.gsk.com/en-gb/responsibility/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gsk.com/en-gb/privacy-notice/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gsk.com/en-gb/terms-of-use/
- group: operate
  title: ''
  type: Contact
  url: https://www.gsk.com/en-gb/contact-us/
- group: operate
  title: ''
  type: Support
  url: https://www.gsk.com/speakup
- group: other
  title: ''
  type: Resources
  url: https://www.gsk.com/en-gb/media/rss-feeds/
- group: auth
  title: ''
  type: Compliance
  url: ''
- group: build
  title: ''
  type: GitHubRepository
  url: ''
- group: commercial
  href: https://artifacts.apis.io/gsk/terms/gsk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gsk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gsk/eligibility/gsk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gsk-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/gsk/data-license/gsk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gsk-data-license.yml
created: '2026-05-23'
description: GSK plc (formerly GlaxoSmithKline, rebranded in May 2022) is a global biopharma headquartered in the United Kingdom and dual-listed on the London Stock Exchange and NYSE under the ticker GSK. Following the July 2022 spin-off of its consumer-health business as Haleon, GSK is now a focused biopharma operating across four therapeutic areas — infectious diseases, HIV, oncology, and respiratory/immunology/inflammation — with flagship vaccine franchises including Shingrix and Arexvy and an HIV joint venture (ViiV Healthcare) held with Pfizer and Shionogi. GSK does not publish a public developer portal or commercial REST APIs. Machine-readable surfaces are limited to press, podcast and investor RSS feeds, the GSK Study Register and the ClinicalStudyDataRequest (CSDR) consortium portal for patient-level clinical trial data, registrations on ClinicalTrials.gov, and R/Python tooling published by the GSK-Biostatistics GitHub organization.
features:
- description: Public web register disclosing protocol summaries and results for GSK-sponsored clinical trials. Over 7,400 protocol summaries and 6,500 results summaries published since the register launched in 2004; search-only, no documented API.
  name: GSK Study Register
- description: GSK is a founding sponsor of ClinicalStudyDataRequest.com (CSDR), a 13-sponsor consortium portal where qualified researchers can request anonymized patient-level clinical study data subject to Independent Review Panel approval and a Data Sharing Agreement.
  name: Patient-Level Clinical Data Sharing
- description: More than 2,700 redacted Clinical Study Reports (CSRs) for approved GSK medicines and vaccines published since 2000, available through the Study Register and CSDR.
  name: Clinical Study Reports
- description: All GSK-sponsored interventional studies are registered and result-reported on ClinicalTrials.gov, the US federal registry, which itself offers a public REST API for third-party integration.
  name: ClinicalTrials.gov Registration
- description: Separate HIV-focused trial register operated by GSK's ViiV Healthcare joint venture at viiv-studyregister.com.
  name: ViiV Healthcare Study Register
- description: Five RSS feeds covering press releases, Behind the Science magazine, Behind the Science podcast, RNS stock-exchange announcements, and SEC filings (CIK 0001131399).
  name: Press & Investor RSS
- description: 29 public repositories of R and Python statistical tooling for clinical reporting (tfrmt, gto, slushy, beastt, cicalc) and CDISC clinical-data handling on Neo4j (neo4cdisc, neointerface, tab2neo).
  name: GSK Biostatistics Open Source
- description: gskpro.com provides authenticated HCPs with prescribing information, medical information requests, and product safety materials by country.
  name: Healthcare Professional Portal
- description: supplier.gsk.com gateway for registered suppliers covering invoice status, bank-detail management, and procurement onboarding.
  name: Supplier Portal
- description: Drug ordering, returns, chargebacks, and shipment notifications are exchanged with US distributors via X12 EDI rather than a public API.
  name: Distributor & Wholesaler EDI
- description: Adverse-event reports follow ICH E2B(R3) and are routed to regulators (FDA FAERS, EudraVigilance) rather than a public ingest API.
  name: Pharmacovigilance Reporting
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gsk.png
integrations:
- description: 13-sponsor consortium portal (Astellas, Bayer, Boehringer Ingelheim, Daiichi Sankyo, Eisai, GSK, Lilly, Novartis, Roche, Sanofi, Takeda, UCB, ViiV) for patient-level clinical trial data sharing.
  name: ClinicalStudyDataRequest.com (CSDR)
- description: US federal clinical trial registry where all GSK-sponsored interventional studies are registered and result-reported.
  name: ClinicalTrials.gov
- description: European registry (EU CTR / CTIS) for GSK trials conducted in EU/EEA.
  name: EU Clinical Trials Register
- description: Industry-wide platform for lay-language clinical trial result summaries.
  name: trialsummaries.com
- description: HIV-focused joint venture owned by GSK (majority), Pfizer, and Shionogi; operates its own trial register and product portfolio.
  name: ViiV Healthcare
- description: Consumer healthcare company spun off from GSK in July 2022; no longer part of GSK plc.
  name: Haleon
layout: provider
modified: '2026-05-23'
name: GSK
nav: Providers
network: true
overview: 'GSK is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pharmaceuticals, Biotechnology, Vaccines, HIV, and Oncology.


  GSK''s developer surface includes YouTube channel, engineering blog, changelog, support, and 22 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 12.1
      score: 21.3
      weight: 0.15
    base: 17.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.98
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 28.6
  previous_composite: 19.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gsk/gsk-2026-06-20T182422.png
security:
- kind: domain-security
  name: GSK Domain Security
  slug: gsk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GSK Vulnerability Disclosure
  slug: gsk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gsk
tags:
- Pharmaceuticals
- Biotechnology
- Vaccines
- HIV
- Oncology
- Healthcare
- Clinical Trials
use_cases:
- description: Find and link GSK-sponsored studies into clinical research and evidence-generation platforms via the GSK Study Register and ClinicalTrials.gov.
  name: Clinical Research Data Discovery
- description: Researchers combine GSK trial data accessed through CSDR with external real-world evidence sources for secondary analyses.
  name: Real-World Evidence Studies
- description: Public health agencies and academic groups track Shingrix, Arexvy RSV, and other GSK vaccine outcomes via published trial results.
  name: Vaccine Surveillance
- description: Researchers integrate ViiV Healthcare HIV trial registrations and publications into HIV evidence platforms.
  name: HIV Research
- description: Pharma and CRO biostatistics teams adopt GSK-Biostatistics R packages (tfrmt, gto, slushy) for CDISC-aligned clinical report tables.
  name: Clinical Reporting Automation
- description: Distributors integrate order, shipment, and chargeback flows with GSK's commercial supply chain via X12 EDI.
  name: Pharma Supply Chain Integration
- description: HCPs and medical-information vendors retrieve dosing, contraindication, and interaction information via gskpro.com.
  name: Medical Affairs Engagement
- description: Investors and rating agencies consume GSK's Annual Report, Nature Report, and Modern Slavery Act statement for ESG due diligence.
  name: ESG & Sustainability Reporting
website: https://www.gsk.com
---
