---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/condor/plans/condor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/condor-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.condorsoftware.com/
- group: company
  title: ''
  type: Blog
  url: https://www.condorsoftware.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.condorsoftware.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.condorsoftware.com/
- group: operate
  title: ''
  type: Support
  url: https://www.condorsoftware.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.condorsoftware.com/agreements-and-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.condorsoftware.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.condorsoftware.com/company/trust
- group: auth
  title: ''
  type: Compliance
  url: https://www.condorsoftware.com/company/trust
- group: agent
  href: https://artifacts.apis.io/condor/llms/condor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/condor-llms.txt
- group: design
  href: https://artifacts.apis.io/condor/conformance/condor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/condor-conformance.yml
- group: auth
  href: https://artifacts.apis.io/condor/security/condor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/condor-domain-security.yml
- group: other
  href: https://artifacts.apis.io/condor/privacy/condor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/condor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/condor/compliance/condor-compliance.yml
  title: ''
  type: Attestations
  url: compliance/condor-compliance.yml
- group: other
  href: https://artifacts.apis.io/condor/eligibility/condor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/condor-eligibility.yml
created: '2026-07-17'
description: Condor is the Financial Intelligence Layer purpose-built for Life Sciences R&D. Its AI-powered platform automatically unifies clinical, operational, and financial data from disparate systems and vendors (CTMS, EDC, ERP, and CRO data), replacing manual spreadsheet reconciliation with automated clinical trial accruals, real-time forecasting, and board-ready insights. Condor serves emerging and enterprise biopharma, MedTech companies, and CROs through its Connect, Copilot, and Compass products spanning accounting, FP&A, and analytics, built on a clinical trial finance ontology co-developed with EY, KPMG, and PwC. The company is SOC 1 Type 2 and SOC 2 Type 2 compliant, manages over $19B in R&D spend, was founded by Jen Kyle, is headquartered in San Diego, and is backed by Insight Partners, Felicis, and 645 Ventures.
image: https://cdn.prod.website-files.com/68b2225425cc00f6ec21916d/6a42f525d87027b436ab808f_Home%20page.jpg
layout: provider
modified: '2026-07-18'
name: Condor
nav: Providers
network: true
overview: 'Condor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Life Sciences, Clinical Trials, and Biopharma.


  Condor''s developer surface includes engineering blog, pricing, support, and 13 more developer resources.'
plans:
- name: Condor Plans Pricing
  plan_count: 0
  slug: condor-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 21.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.51
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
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
  previous_composite: 21.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/condor/condor-2026-07-25T210229.png
security:
- kind: domain-security
  name: Condor Domain Security
  slug: condor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Condor Trust Center
  slug: condor-trust-center
  summary_line: SOC 1 Type 2, SOC 2 Type 2
slug: condor
tags:
- Company
- Healthcare
- Life Sciences
- Clinical Trials
- Biopharma
- R&D Finance
- FP&A
- Accounting
- Artificial Intelligence
- Financial Intelligence
website: https://www.condorsoftware.com/
---
