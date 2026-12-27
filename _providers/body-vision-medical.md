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
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/body-vision-medical/llms/body-vision-medical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/body-vision-medical-llms.txt
- group: other
  href: https://artifacts.apis.io/body-vision-medical/hosts/body-vision-medical-hosts.yml
  title: ''
  type: Hosts
  url: hosts/body-vision-medical-hosts.yml
- group: other
  href: https://artifacts.apis.io/body-vision-medical/vendors/body-vision-medical-vendors.yml
  title: ''
  type: Vendors
  url: vendors/body-vision-medical-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bodyvisionmedical.com/privacy-and-cookies
- group: company
  title: ''
  type: Newsroom
  url: https://www.bodyvisionmedical.com/news
- group: auth
  href: https://artifacts.apis.io/body-vision-medical/security/body-vision-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/body-vision-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bodyvisionmedical.com
- group: other
  href: https://artifacts.apis.io/body-vision-medical/privacy/body-vision-medical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/body-vision-medical-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.bodyvisionmedical.com/mcp
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-10-02'
description: Body Vision Medical is a medical technology company developing AI‑powered intraoperative imaging solutions. In August 2026 the company announced a new funding round to accelerate global expansion of its platform, aiming to improve surgical outcomes through real‑time visualisation. The firm focuses on integrating advanced computer‑vision algorithms with imaging hardware to provide surgeons with enhanced decision‑making tools during procedures.
layout: provider
modified: '2026-10-02'
name: Body Vision Medical
nav: Providers
network: true
overview: Body Vision Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Technology, Artificial Intelligence, Imaging, Surgery, and Company.
random_paper: 23
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 12.1
      score: 4.5
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.78
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 6.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/body-vision-medical/body-vision-medical-2026-11-03T122116.png
security:
- kind: domain-security
  name: Body Vision Medical Domain Security
  slug: body-vision-medical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: body-vision-medical
tags:
- Medical Technology
- Artificial Intelligence
- Imaging
- Surgery
- Company
website: https://www.bodyvisionmedical.com
---
