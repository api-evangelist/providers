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
- group: auth
  href: https://artifacts.apis.io/binx-health/security/binx-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/binx-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/binx-health/llms/binx-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/binx-health-llms.txt
- group: company
  title: ''
  type: Website
  url: https://mybinxhealth.com/
- group: company
  title: ''
  type: About
  url: https://mybinxhealth.com/about/
- group: company
  title: ''
  type: Blog
  url: https://mybinxhealth.com/binxblog-2/
- group: company
  title: ''
  type: News
  url: https://mybinxhealth.com/news/
- group: operate
  title: ''
  type: Support
  url: https://help.mybinxhealth.com/s/
- group: operate
  title: ''
  type: Contact
  url: https://mybinxhealth.com/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://mybinxhealth.com/careers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mybinxhealth.com/toc/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mybinxhealth.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/binxhealth
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/binx-health_stock/
- group: commercial
  href: https://artifacts.apis.io/binx-health/terms/binx-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/binx-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/binx-health/privacy/binx-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/binx-health-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/binx-health/data-license/binx-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/binx-health-data-license.yml
coverage:
  checked: '2026-08-07'
  detail: binx health sells a physical point-of-care instrument through medical distributors and runs no developer program at all — /api, /developers, /docs and /integrations are honest 404s on mybinxhealth.com, no api.* or developer.* host resolves, and the only machine-readable endpoints on the host are its WordPress CMS REST API and an auth-gated WordPress MCP adapter plugin (401), neither of which is a product API.
  evidence:
  - status: 404
    url: https://mybinxhealth.com/developers
  - status: 404
    url: https://mybinxhealth.com/api-docs
  - status: 404
    url: https://mybinxhealth.com/openapi.json
  - status: 404
    url: https://mybinxhealth.com/.well-known/agent-card.json
  - status: 401
    url: https://mybinxhealth.com/wp-json/mcp/mcp-adapter-default-server
  reason: no-developer-program
  state: none
created: '2026-08-07'
description: binx health, inc. is a Boston, Massachusetts point-of-care diagnostics company whose binx io platform is the first FDA-cleared, CLIA-waived molecular point-of-care test for chlamydia (Chlamydia trachomatis) and gonorrhea (Neisseria gonorrhoeae), returning central-lab-equivalent results in roughly thirty minutes from female vaginal swabs or male urine so a patient can be tested, diagnosed and treated in a single visit. The instrument pairs ultra-rapid PCR amplification with the company's proprietary electrochemical detection and needs no calibration, preventative maintenance or result interpretation, so it can be run by staff with no laboratory training. binx sells into urgent care, OB/GYN, pediatrics, student health, government health and other specialty settings through distributors including Cardinal Health, McKesson, Medline and Fisher Healthcare. The company divested its at-home consumer testing business to imaware in December 2023 and retained the point-of-care molecular
  diagnostics business. binx health publishes no public developer program, API reference or machine-readable specification.
image: https://mybinxhealth.com/wp-content/uploads/2025/04/cropped-binx_logo-1.webp
layout: provider
modified: '2026-08-07'
name: Binx Health
nav: Providers
network: true
overview: 'Binx Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Diagnostics, and Molecular Diagnostics.


  Binx Health''s developer surface includes engineering blog, product news, support, and 13 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 11.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.97
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 11.0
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
screenshot: https://apis.io/screenshots/binx-health/binx-health-2026-08-07T162443.png
security:
- kind: domain-security
  name: Binx Health Domain Security
  slug: binx-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: binx-health
tags:
- Company
- Health
- Healthcare
- Diagnostics
- Molecular Diagnostics
- Point of Care Testing
- Medical Devices
- Sexual Health
- Laboratory
website: https://mybinxhealth.com/
---
