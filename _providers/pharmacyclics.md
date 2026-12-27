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
- group: other
  href: https://artifacts.apis.io/pharmacyclics/hosts/pharmacyclics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pharmacyclics-hosts.yml
- group: other
  href: https://artifacts.apis.io/pharmacyclics/vendors/pharmacyclics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pharmacyclics-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.pharmacyclics.com
- group: auth
  href: https://artifacts.apis.io/pharmacyclics/security/pharmacyclics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pharmacyclics-domain-security.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pharmacyclics.com/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pharmacyclics.com/privacy-notice.html
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.pharmacyclics.com/privacy-notice.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.pharmacyclics.com/privacy-notice.html
- group: company
  title: ''
  type: Careers
  url: https://careers.abbvie.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pharmacyclics
- group: other
  title: ''
  type: X
  url: https://x.com/Pharmacyclics
coverage:
  checked: '2026-12-23'
  detail: www.pharmacyclics.com is a static corporate site for an AbbVie biopharma subsidiary (areas of study, HCP medical information, patient support redirecting to imbruvica.com) with no API, developer docs or machine-readable contract; contract probes on www and api.pharmacyclics.com found nothing (api host does not resolve).
  evidence:
  - status: 200
    url: https://www.pharmacyclics.com
  - status: 200
    url: https://www.pharmacyclics.com/sitemap.xml
  - status: 403
    url: https://www.pharmacyclics.com/mcp
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Pharmacyclics LLC is an AbbVie company based in the Bay Area, California, that develops treatments for people impacted by cancer and immune-mediated diseases; it developed IMBRUVICA (ibrutinib). Its public site covers areas of study, ethics and compliance, healthcare-professional resources (medical information, post-marketing commitments, investigator-initiated studies, grants) and patient support. It publishes no public API or developer program. Surfaced via the API Evangelist harvest backlog (vc-portfolio; backed by kleiner-perkins).
layout: provider
modified: '2026-12-23'
name: Pharmacyclics
nav: Providers
network: true
overview: Pharmacyclics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharmaceutical, Pharmaceuticals, Oncology, and Healthcare.
random_paper: 19
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 12.1
      score: 13.7
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.1
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pharmacyclics Domain Security
  slug: pharmacyclics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pharmacyclics
tags:
- Company
- Biopharmaceutical
- Pharmaceuticals
- Oncology
- Healthcare
- Life Sciences
website: https://www.pharmacyclics.com
---
