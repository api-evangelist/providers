---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/prognomiq/security/prognomiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prognomiq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prognomiq.com/
- group: company
  title: ''
  type: Blog
  url: https://prognomiq.com/news-resources/
- group: operate
  title: ''
  type: Support
  url: https://prognomiq.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prognomiq.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prognomiq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prognomiq-inc/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/PrognomiQ_Inc
- group: company
  title: ''
  type: Careers
  url: https://prognomiq.com/careers/
- group: agent
  href: https://artifacts.apis.io/prognomiq/llms/prognomiq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prognomiq-llms.txt
- group: build
  href: https://artifacts.apis.io/prognomiq/packages/prognomiq-packages.yml
  title: ''
  type: Packages
  url: packages/prognomiq-packages.yml
- group: commercial
  href: https://artifacts.apis.io/prognomiq/plans/prognomiq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prognomiq-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/prognomiq/rate-limits/prognomiq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prognomiq-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/prognomiq/privacy/prognomiq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prognomiq-privacy-policy.yml
coverage:
  checked: '2026-08-26'
  detail: PrognomiQ sells a blood-based laboratory developed test (ProVue Lung) ordered through a healthcare provider, and its entire public web presence is a six-page WordPress marketing site with no developer section — every contract-discovery path probed on prognomiq.com returned 404 and no api./developer./portal./app. subdomain resolves in DNS.
  evidence:
  - status: 404
    url: https://prognomiq.com/openapi.json
  - status: 404
    url: https://prognomiq.com/.well-known/agent-card.json
  - status: 404
    url: https://prognomiq.com/llms.txt
  - status: 404
    url: https://prognomiq.com/developers
  - status: 200
    url: https://github.com/prognomiq
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: 'PrognomiQ Inc. is a Redwood City, California multi-omics diagnostics company, spun out of Seer (NASDAQ: SEER) in 2020, that combines proteomic, genomic, transcriptomic and metabolomic measurement with machine learning to detect cancer and other complex diseases earlier from a blood draw. Its first commercial product, ProVue Lung, is a proteomics-based laboratory developed test (LDT) intended to aid early detection of lung cancer. PrognomiQ is a clinical laboratory and life sciences business rather than a software vendor: as of this profile it publishes a six-page corporate marketing site, a public GitHub organization holding forks of open-source data-engineering tooling, and no public developer portal, API documentation or machine-readable API contract.'
image: https://prognomiq.com/wp-content/uploads/2021/01/Prognomiq_logo_2-pink-white@2x.png
layout: provider
modified: '2026-08-26'
name: PrognomiQ
nav: Providers
network: true
overview: 'PrognomiQ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Life Sciences, Diagnostics, and Proteomics.


  PrognomiQ''s developer surface includes engineering blog, support, and 12 more developer resources.'
plans:
- name: PrognomiQ Plans Pricing
  plan_count: 0
  slug: prognomiq-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: PrognomiQ Rate Limits
  slug: prognomiq-rate-limits
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.31
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prognomiq/prognomiq-2026-09-02T152125.png
security:
- kind: domain-security
  name: PrognomiQ Domain Security
  slug: prognomiq-domain-security
  summary_line: TLSv1.3 · DMARC
slug: prognomiq
tags:
- Company
- Healthcare
- Life Sciences
- Diagnostics
- Proteomics
- Multiomics
- Oncology
- Clinical Laboratory
- Early Detection
- Liquid Biopsy
website: https://prognomiq.com/
---
