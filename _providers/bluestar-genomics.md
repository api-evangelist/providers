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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/bluestar-genomics/security/bluestar-genomics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluestar-genomics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clearnotehealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.clearnotehealth.com/our-news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.clearnotehealth.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ClearNote-Health
- group: operate
  title: ''
  type: Support
  url: https://www.clearnotehealth.com/get-in-touch/
- group: operate
  title: ''
  type: Contact
  url: https://www.clearnotehealth.com/get-in-touch/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clearnotehealth.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clearnotehealth.com/terms-of-use/
- group: company
  title: ''
  type: Careers
  url: https://www.clearnotehealth.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clearnotehealth/
coverage:
  checked: '2026-08-08'
  detail: 'ClearNote Health is a clinical laboratory diagnostics company whose product is the Avantect blood test ordered by clinicians through a hosted Formstack intake form, not software: clearnotehealth.com is a WordPress marketing site with no developer, docs, or api subdomain (all NXDOMAIN), and both first-party GitHub organizations hold only forks of open-source bioinformatics tooling (nf-core demultiplex/modules, airbyte, a grpcio build).'
  evidence:
  - status: 200
    url: https://www.clearnotehealth.com/
  - status: 404
    url: https://www.clearnotehealth.com/developers
  - status: 404
    url: https://www.clearnotehealth.com/api
  - status: 404
    url: https://www.clearnotehealth.com/openapi.json
  - status: 404
    url: https://www.clearnotehealth.com/llms.txt
  - status: 404
    url: https://www.clearnotehealth.com/.well-known/agent-card.json
  - status: 404
    url: https://www.avantect.com/.well-known/agent-card.json
  - status: 200
    url: https://api.github.com/orgs/clearnote-health
  reason: not-a-software-company
  state: none
created: '2026-08-08'
description: 'ClearNote Health (formerly Bluestar Genomics) is a US cancer detection company with offices in San Diego and San Mateo, California. Its proprietary 5hmC epigenomic platform combines cell-free DNA sequencing from a standard blood draw with machine learning to identify DNA-based alterations as cancer develops. The company commercializes Avantect, a suite of early-detection liquid biopsy tests for pancreatic and ovarian cancer that clinicians order through its laboratory, and Virtuoso, a research-use-only epigenomics platform sold to biopharma for drug discovery, therapy response and resistance research. ClearNote Health publishes no public developer program, API, SDK, or machine-readable specification: the clinician ordering path is a hosted intake form, and its public GitHub organization contains only forks of open-source bioinformatics tooling.'
image: https://www.clearnotehealth.com/wp-content/uploads/2025/10/ClearNote%C2%AEHealthLogo_rgb.png
layout: provider
modified: '2026-08-08'
name: ClearNote Health
nav: Providers
network: true
overview: 'ClearNote Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Biotechnology, Genomics, and Epigenomics.


  ClearNote Health''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 10.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.73
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bluestar-genomics/bluestar-genomics-2026-09-02T144927.png
security:
- kind: domain-security
  name: ClearNote Health Domain Security
  slug: bluestar-genomics-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: bluestar-genomics
tags:
- Company
- Health
- Biotechnology
- Genomics
- Epigenomics
- Cancer Detection
- Diagnostics
- Liquid Biopsy
- Precision Medicine
- Life Sciences
website: https://www.clearnotehealth.com/
---
