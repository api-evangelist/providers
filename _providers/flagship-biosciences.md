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
  title: ''
  type: Leadership
  url: https://flagshipbio.com/leadership/
- group: other
  href: https://artifacts.apis.io/flagship-biosciences/hosts/flagship-biosciences-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/flagship-biosciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/flagship-biosciences/vendors/flagship-biosciences-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/flagship-biosciences-vendors.yml
- group: auth
  href: https://artifacts.apis.io/flagship-biosciences/security/flagship-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flagship-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flagshipbio.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flagshipbio.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flagshipbio.com/standard-terms
- group: operate
  title: ''
  type: Support
  url: https://flagshipbio.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://flagshipbio.com/category/news/
- group: docs
  title: ''
  type: Documentation
  url: https://flagshipbio.com/resources/
- group: docs
  title: ''
  type: APIReference
  url: https://flagshipbio.com/resources/
coverage:
  checked: '2026-12-18'
  detail: Flagship Biosciences website provides service descriptions but no public developer documentation or API specifications.
  evidence:
  - status: 200
    url: https://flagshipbio.com/
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Flagship Biosciences is a CLIA‑Certified and CAP‑Accredited technology‑driven spatial biology and biomarker services company. Since 2009, it provides cutting‑edge solutions in spatial biology, image analysis, genomics, and companion diagnostics to accelerate drug development and clinical research. The firm offers AI‑powered analysis, comprehensive pathology services, and regulatory support for pharmaceutical and biotech partners.
layout: provider
modified: '2026-12-02'
name: Flagship Biosciences
nav: Providers
network: true
overview: 'Flagship Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Diagnostics, Spatial Biology, and Artificial Intelligence.


  Flagship Biosciences'' developer surface includes support, engineering blog, documentation, API reference, and 7 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 12.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.94
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 11.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Flagship Biosciences Domain Security
  slug: flagship-biosciences-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flagship-biosciences
tags:
- Company
- Biotechnology
- Diagnostics
- Spatial Biology
- Artificial Intelligence
website: https://flagshipbio.com
---
