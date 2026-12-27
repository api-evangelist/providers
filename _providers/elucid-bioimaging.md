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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/elucid-bioimaging/plans/elucid-bioimaging-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elucid-bioimaging-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://elucid.com/
- group: other
  title: ''
  type: Company
  url: https://elucid.com/about-elucid/
- group: operate
  title: ''
  type: Contact
  url: https://elucid.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://elucid.com/careers-at-elucid/
- group: company
  title: ''
  type: Blog
  url: https://elucid.com/about-elucid/#news
- group: company
  title: ''
  type: BlogRSS
  url: https://elucid.com/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elucid.com/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://elucid.com/cookie-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/elucid-inc/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@elucidbioimaging
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ElucidBio
- group: agent
  href: https://artifacts.apis.io/elucid-bioimaging/llms/elucid-bioimaging-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elucid-bioimaging-llms.txt
- group: auth
  href: https://artifacts.apis.io/elucid-bioimaging/security/elucid-bioimaging-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elucid-bioimaging-domain-security.yml
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/elucid-bioimaging_stock/
- group: other
  href: https://artifacts.apis.io/elucid-bioimaging/privacy/elucid-bioimaging-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/elucid-bioimaging-privacy-policy.yml
coverage:
  checked: '2026-08-12'
  detail: Elucid ships Plaque-IQ as an FDA-cleared end-user clinical imaging application sold to health systems, and publishes no developer surface at all — elucid.com/api/, /developers/, /docs and /openapi.json all 404, and no api./docs./developer./app. subdomain even resolves in DNS.
  evidence:
  - status: 404
    url: https://elucid.com/developers/
  - status: 404
    url: https://elucid.com/api/
  - status: 404
    url: https://elucid.com/openapi.json
  - status: 404
    url: https://elucid.com/.well-known/agent-card.json
  - status: 200
    url: https://elucid.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-12'
description: 'Elucid Bioimaging, Inc. (operating as Elucid) is a Boston, Massachusetts medical technology company building AI-based image analysis software for cardiovascular disease. Its flagship product, Plaque-IQ, is an FDA-cleared CT-based plaque analysis platform indicated for both coronary and carotid anatomies: it applies image-restoration and segmentation algorithms to coronary CT angiography (CCTA) studies to quantify and classify lesion-level plaque morphology — including lipid-rich necrotic core — producing CAD-RADS classifications, straightened multi-planar reconstructions and a physician-validated PDF report. Elucid also offers an FFR-CT capability. The company sells to health systems, cardiologists, radiologists and vascular specialists through a clinical sales motion, and its go-to-market runs on reimbursement (Medicare Administrative Contractor, United Healthcare and EviCore coverage) rather than self-service signup. Elucid publishes no public developer program, API reference,
  SDK or machine-readable specification; the product is delivered as an end-user clinical platform.'
image: https://elucid.com/wp-content/uploads/2025/10/elucid-logo.svg
layout: provider
modified: '2026-08-12'
name: Elucid Bioimaging
nav: Providers
network: true
overview: 'Elucid Bioimaging is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Medical Imaging, Artificial Intelligence, and Cardiovascular.


  Elucid Bioimaging''s developer surface includes engineering blog, YouTube channel, and 14 more developer resources.'
plans:
- name: Elucid Bioimaging Plans Pricing
  plan_count: 0
  slug: elucid-bioimaging-plans-pricing
random_paper: 1
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.56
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elucid-bioimaging/elucid-bioimaging-2026-09-02T145348.png
security:
- kind: domain-security
  name: Elucid Bioimaging Domain Security
  slug: elucid-bioimaging-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elucid-bioimaging
tags:
- Company
- Health
- Medical Imaging
- Artificial Intelligence
- Cardiovascular
- Radiology
- Diagnostics
- Medical Devices
website: https://elucid.com/
---
