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
  href: https://artifacts.apis.io/pharmaron/security/pharmaron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pharmaron-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/pharmaron/llms/pharmaron-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pharmaron-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.pharmaron.com/
- group: company
  title: ''
  type: Blog
  url: https://www.pharmaron.com/about-us/latest-news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pharmaron.com/website-privacy-notice/
- group: operate
  title: ''
  type: Support
  url: https://www.pharmaron.com/contact-us/
- group: other
  href: https://artifacts.apis.io/pharmaron/privacy/pharmaron-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pharmaron-privacy-policy.yml
created: '2026-07-17'
description: Pharmaron is a life-science contract research, development, and manufacturing organization (CRO/CDMO) providing R&D services across the full drug-discovery and development pipeline for the pharmaceutical and biotechnology industry. Its services span laboratory research, chemistry, biology, drug metabolism and pharmacokinetics, safety assessment, chemistry-manufacturing-and-controls (CMC), and clinical development for small molecules, biologics, and cell and gene therapies. Pharmaron operates globally with facilities in China, the US, and the UK and is publicly listed. It is a B2B partner to drug developers and does not currently publish a public developer portal or API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pharmaron.png
layout: provider
modified: '2026-07-20'
name: Pharmaron
nav: Providers
network: true
overview: 'Pharmaron is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Pharmaceuticals, Biotechnology, and Contract Research.


  Pharmaron''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.54
  coverage:
    artifact_dirs: 7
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pharmaron/pharmaron-2026-09-02T151134.png
security:
- kind: domain-security
  name: Pharmaron Domain Security
  slug: pharmaron-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pharmaron
tags:
- Company
- Enterprise
- Pharmaceuticals
- Biotechnology
- Contract Research
- CRO
- CDMO
- Drug Development
- Life Sciences
website: https://www.pharmaron.com/
---
