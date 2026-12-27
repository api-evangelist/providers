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
  url: http://ablativesolutions.com/us/
- group: company
  title: ''
  type: About
  url: http://ablativesolutions.com/us/about/
- group: operate
  title: ''
  type: Contact
  url: http://ablativesolutions.com/us/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: http://ablativesolutions.com/us/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: http://ablativesolutions.com/us/wp-content/uploads/2016/08/Online-Terms-Conditions-10712019_1.pdf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ablative-solutions
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/ablative-solutions_stock/
- group: auth
  href: https://artifacts.apis.io/ablative-solutions/security/ablative-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ablative-solutions-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ablative-solutions/llms/ablative-solutions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ablative-solutions-llms.txt
coverage:
  checked: '2026-08-06'
  detail: Ablative Solutions is a 16-person clinical-stage medical device manufacturer whose product is the Peregrine System renal denervation catheter; its entire web presence is a five-page WordPress brochure split into /us/ and /in/ locales, with no developer, API, or documentation section anywhere in the navigation.
  evidence:
  - status: 200
    url: http://ablativesolutions.com/us/
  - status: 404
    url: http://ablativesolutions.com/us/wp-json/
  - status: 404
    url: http://ablativesolutions.com/us/openapi.json
  - status: 404
    url: http://ablativesolutions.com/llms.txt
  - status: 404
    url: http://ablativesolutions.com/.well-known/security.txt
  - status: 404
    url: http://ablativesolutions.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/ablativesolutions
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: Ablative Solutions, Inc. is a privately held, clinical-stage medical device company founded in 2011 and headquartered in Kalamazoo, Michigan, with offices in San Jose, California. It develops the Peregrine System, a percutaneous catheter platform that performs chemical renal denervation by infusing dehydrated alcohol into the perivascular space around the renal arteries to deactivate surrounding sympathetic nerves, as a treatment for systemic and uncontrolled hypertension. The Peregrine System Infusion Catheter holds FDA 510(k) clearance for infusion of diagnostic and therapeutic agents into the perivascular area of the peripheral vasculature; the Peregrine System Kit remains an investigational product under clinical study in the United States and has received FDA Breakthrough Device Designation for drug-resistant hypertension. The company is certified to ISO 13485. Ablative Solutions publishes a small corporate and clinical-information website only; it operates no developer
  program, public API, documentation portal, or machine-readable specifications.
layout: provider
modified: '2026-08-06'
name: Ablative Solutions
nav: Providers
network: true
overview: Ablative Solutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Health, Hypertension, and Renal Denervation.
random_paper: 13
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.5
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ablative-solutions/ablative-solutions-2026-08-07T160739.png
security:
- kind: domain-security
  name: Ablative Solutions Domain Security
  slug: ablative-solutions-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ablative-solutions
tags:
- Company
- Medical Devices
- Health
- Hypertension
- Renal Denervation
- Cardiovascular
- Clinical Research
- Life Sciences
website: http://ablativesolutions.com/us/
---
