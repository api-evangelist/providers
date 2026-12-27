---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.admerahealth.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.admerahealth.com/news?format=rss
- group: auth
  href: https://artifacts.apis.io/admera-health/security/admera-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/admera-health-domain-security.yml
- group: company
  title: Admera Health
  type: Website
  url: https://www.admerahealth.com/
- group: company
  title: Admera Health Blog
  type: Blog
  url: https://www.admerahealth.com/blog
- group: operate
  title: Admera Health Help Center
  type: Support
  url: https://admerahealth.zendesk.com/hc/en-us
- group: operate
  title: Contact Admera Health
  type: ContactUs
  url: https://www.admerahealth.com/contact
- group: operate
  title: Frequently Asked Questions
  type: FAQ
  url: https://www.admerahealth.com/faqs
- group: start
  title: EraTrack Customer Portal Login
  type: Login
  url: https://www.admerahealth.com/eratrack-customer-portal
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.admerahealth.com/terms-of-service
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.admerahealth.com/privacy-policy
- group: auth
  title: Certifications and Accreditations
  type: Certification
  url: https://www.admerahealth.com/certifications
- group: auth
  title: CLIA certification, CAP accreditation and state licensure
  type: Compliance
  url: https://www.admerahealth.com/certifications
- group: company
  title: Careers at Admera Health
  type: Careers
  url: https://www.admerahealth.com/careers
- group: company
  title: Admera Health on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/admera-health/
- group: company
  title: Admera Health on X
  type: Twitter
  url: https://x.com/AdmeraHealth
- group: agent
  href: https://artifacts.apis.io/admera-health/llms/admera-health-llms.txt
  title: Admera Health llms.txt
  type: LLMsTxt
  url: llms/admera-health-llms.txt
- group: design
  href: https://artifacts.apis.io/admera-health/conformance/admera-health-conformance.yml
  title: Standards and accreditation conformance
  type: Conformance
  url: conformance/admera-health-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/admera-health/plans/admera-health-plans-pricing.yml
  title: Plans and pricing posture
  type: Plans
  url: plans/admera-health-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/admera-health/terms/admera-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/admera-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/admera-health/privacy/admera-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/admera-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/admera-health/compliance/admera-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/admera-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/admera-health/eligibility/admera-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/admera-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/admera-health/ai-preferences/admera-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/admera-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/admera-health/data-license/admera-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/admera-health-data-license.yml
coverage:
  checked: '2026-09-07'
  detail: Admera Health is a genomics sequencing and bioinformatics CRO whose only software product is EraTrack, a login-only customer project-tracking portal; the ASP.NET backend behind it at api.admerahealth.com answers 404 to every spec, swagger, docs and .well-known path, and the marketing site has no /developer, /developers, /docs or /api-docs page at all.
  evidence:
  - status: 404
    url: https://www.admerahealth.com/developers
  - status: 404
    url: https://api.admerahealth.com/swagger/v1/swagger.json
  - status: 404
    url: https://api.admerahealth.com/openapi.json
  - status: 200
    url: https://www.admerahealth.com/eratrack-customer-portal
  - status: 200
    url: https://www.admerahealth.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-09-07'
description: Admera Health is a CLIA-certified and CAP-accredited genomics service provider and contract research organization headquartered in South Plainfield, New Jersey, established in 2014 as a spinout of GENEWIZ. It runs 100% US-based next-generation sequencing, library preparation and bioinformatics operations for academic, biotech and biopharma customers, spanning whole genome and whole exome sequencing, metagenomics and amplicon sequencing, bulk and small RNA-seq, single-cell sequencing on 10x Genomics, Parse Biosciences and Takara Bio platforms, spatial transcriptomics on Visium HD and STOmics Stereo-seq, epigenomics, proteomics and metabolomics, plus BioEcho nucleic acid purification products. Customers submit and track projects through EraTrack, a login-only web portal. Admera Health publishes no public developer program, API reference, SDK or machine-readable specification of any kind.
image: https://static1.squarespace.com/static/62fd3ea4903b393b1c2b91c4/t/6a9202d1ee934c04baae347f/1787953873973/admera_health_final_logo_final_transparent_500px.png?format=1500w
layout: provider
modified: '2026-10-06'
name: Admera Health
nav: Providers
network: true
overview: 'Admera Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Genomics, Sequencing, Bioinformatics, and Life Sciences.


  Admera Health''s developer surface includes engineering blog, support, FAQ, and 22 more developer resources.'
plans:
- name: Admera Health Plans Pricing
  plan_count: 0
  slug: admera-health-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 12.1
      score: 17.9
      weight: 0.15
    base: 19.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.63
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/admera-health/admera-health-2026-10-11T092828.png
security:
- kind: domain-security
  name: Admera Health Domain Security
  slug: admera-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: admera-health
tags:
- Company
- Genomics
- Sequencing
- Bioinformatics
- Life Sciences
- Healthcare
- Laboratory Services
- Biotechnology
- Multiomics
- Contract Research
website: https://www.admerahealth.com/
---
