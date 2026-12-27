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
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/carta-healthcare/security/carta-healthcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carta-healthcare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.carta.healthcare/
- group: company
  title: ''
  type: Blog
  url: https://www.carta.healthcare/resource-library/#blogs
- group: company
  title: ''
  type: BlogRSS
  url: https://www.carta.healthcare/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.carta.healthcare/gdpr-policy/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.carta.healthcare/contact-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cartahealthcare
- group: company
  title: ''
  type: Careers
  url: https://www.carta.healthcare/careers/
- group: operate
  title: ''
  type: PressReleases
  url: https://www.carta.healthcare/news-and-pr/
- group: design
  href: https://artifacts.apis.io/carta-healthcare/conformance/carta-healthcare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carta-healthcare-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.carta.healthcare/news-and-pr/carta-healthcare-successfully-completes-type-2-soc-2-examination-with-an-unqualified-opinion/
- group: agent
  href: https://artifacts.apis.io/carta-healthcare/llms/carta-healthcare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carta-healthcare-llms.txt
- group: other
  href: https://artifacts.apis.io/carta-healthcare/privacy/carta-healthcare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carta-healthcare-privacy-policy.yml
coverage:
  checked: '2026-08-09'
  detail: Carta Healthcare sells AI-assisted clinical registry abstraction directly into hospital EMR environments under enterprise agreements, and its entire public surface is a WordPress marketing site whose 154-URL Yoast sitemap contains no developer, docs, or API page; no api/docs/developer/app/portal subdomain resolves, and the only machine-readable endpoint on the domain is WordPress core's own /wp-json/.
  evidence:
  - status: 404
    url: https://www.carta.healthcare/openapi.json
  - status: 404
    url: https://www.carta.healthcare/llms.txt
  - status: 404
    url: https://www.carta.healthcare/.well-known/agent-card.json
  - status: 200
    url: https://www.carta.healthcare/sitemap_index.xml
  - status: 200
    url: https://www.carta.healthcare/wp-json/
  reason: no-developer-program
  state: none
created: '2026-08-09'
description: Carta Healthcare, Inc. is a San Francisco based clinical data management company that applies a "Hybrid Intelligence" model — proprietary AI paired with certified human clinical abstractors — to extract, validate and submit structured clinical data on behalf of hospitals and health systems. Its product family covers Voyager (the underlying AI data platform trained on electronic medical record content), Lighthouse and Atlas (AI-assisted clinical registry abstraction and submission, including the ACC NCDR, STS/ACC TVT and Vascular Quality Initiative registries), Navigator (clinical data intelligence and analytics), Harbor (cohort selection and clinical trial matching) and outsourced expert abstraction services. Carta Healthcare is an NCDR certified software vendor and has completed a Type 2 SOC 2 examination with an unqualified opinion covering security, availability and confidentiality. The company sells and integrates directly with hospital EMR environments under enterprise
  agreements; it publishes no public developer program, API documentation, or machine-readable API contract on its public web surface.
image: https://www.carta.healthcare/wp-content/uploads/2025/06/Carta-logo.png
layout: provider
modified: '2026-08-09'
name: Carta Healthcare
nav: Providers
network: true
overview: 'Carta Healthcare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Health IT, Clinical Data, Artificial Intelligence, and Data Abstraction.


  Carta Healthcare''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 12.1
      score: 13.2
      weight: 0.15
    base: 12.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.34
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 12.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carta-healthcare/carta-healthcare-2026-09-02T145019.png
security:
- kind: domain-security
  name: Carta Healthcare Domain Security
  slug: carta-healthcare-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: carta-healthcare
tags:
- Healthcare
- Health IT
- Clinical Data
- Artificial Intelligence
- Data Abstraction
- Clinical Registries
- Electronic Health Records
- Analytics
- HIPAA
- Company
website: https://www.carta.healthcare/
---
