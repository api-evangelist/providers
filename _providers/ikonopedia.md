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
- group: auth
  title: ''
  type: Compliance
  url: https://ikonopedia.com/solutions/security/
- group: other
  href: https://artifacts.apis.io/ikonopedia/hosts/ikonopedia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ikonopedia-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.ikonopedia.com/portal/en/home
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ikonopedia.com/
- group: auth
  title: ''
  type: Security
  url: https://ikonopedia.com/solutions/security/
- group: auth
  href: https://artifacts.apis.io/ikonopedia/security/ikonopedia-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ikonopedia-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ikonopedia/security/ikonopedia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ikonopedia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ikonopedia.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://ikonopedia.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: Ikonopedia provides a comprehensive closed-loop breast lesion tracking platform, empowering radiologists and patients with advanced imaging analytics, risk assessment tools, and integrated workflow solutions. Their technology aims to ensure no breast lesion goes unnoticed, offering tools like the Tyrer‑Cuzick risk evaluation and multi‑modality reporting to improve early detection and patient outcomes.
image: https://ikonopedia.com/wp-content/uploads/2023/04/bg1.jpeg
layout: provider
modified: '2026-12-03'
name: Ikonopedia
nav: Providers
network: true
overview: 'Ikonopedia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Imaging, Breast Cancer, and Risk Assessment.


  Ikonopedia''s developer surface includes support and 7 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 12.1
      score: 10.9
      weight: 0.15
    base: 11.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.23
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ikonopedia/ikonopedia-2026-12-08T220011.png
security:
- kind: domain-security
  name: Ikonopedia Domain Security
  slug: ikonopedia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ikonopedia Trust Center
  slug: ikonopedia-trust-center
  summary_line: SOC 2, HIPAA
slug: ikonopedia
tags:
- Company
- Healthcare
- Imaging
- Breast Cancer
- Risk Assessment
website: https://ikonopedia.com/
---
